#!/usr/bin/env python3
"""Exact author controls for CI/WH; not independent review or a JC2 proof.

Run with Python 3 and SymPy. Writes a deterministic checks.json next to
this script unless --output selects another path. All failures are fatal.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import platform

import sympy as sp

c, u, z, t, T, V, x, y, w = sp.symbols('c u z t T V x y w')
COUNTS: Counter[str] = Counter()
MUTATIONS: list[str] = []


def zero(expr: sp.Expr) -> bool:
    return sp.cancel(sp.expand(expr)) == 0


def require(category: str, condition: bool, detail: str) -> None:
    if not condition:
        raise AssertionError(f'{category}: {detail}')
    COUNTS[category] += 1


def equal(category: str, left: sp.Expr, right: sp.Expr, detail: str) -> None:
    require(category, zero(left - right), detail)


def mutation(name: str, detected: bool) -> None:
    require('mutation_controls', detected, name)
    MUTATIONS.append(name)


def jac(A: sp.Expr, B: sp.Expr, a=c, b=u) -> sp.Expr:
    return sp.expand(sp.diff(A, a) * sp.diff(B, b)
                     - sp.diff(A, b) * sp.diff(B, a))


def affine_data(A: sp.Expr) -> tuple[sp.Expr, ...]:
    """Derive AD coefficients from the leading terms, not a supplied frame."""
    f = sp.Poly(A, c)
    d = f.degree()
    if d < 2:
        raise ValueError('affine_data requires c-degree at least two')
    ad = f.nth(d)
    center = -f.nth(d - 1) / (d * ad)
    alpha = sp.diff(ad, u) / (d * ad)
    beta = -sp.diff(center, u) - alpha * center
    g = sp.cancel(A.subs(c, center))
    gamma = sp.diff(g, u)
    residual = sp.cancel(sp.diff(A, u) - (alpha*c + beta)*sp.diff(A, c) - gamma)
    return alpha, beta, gamma, center, g, residual


def phi(F: sp.Expr, L: sp.Expr) -> sp.Expr:
    """F and L use z. Return Phi(T,z), with exact zero integration constant."""
    integrand = sp.expand(L.subs(z, T - F.subs(z, t)))
    antiderivative = sp.integrate(integrand, t)
    return sp.expand(antiderivative.subs(t, z) - antiderivative.subs(t, 0))


def normal_form_controls() -> None:
    for d in range(2, 6):
        for k in range(3):
            r = (d + k) % 2
            v = 1 + (d + 2*k) % 3
            F = z**d + 2*z + 1
            L = 3*(z - 3)**k
            h, f, g = 2*u**r, u + 1, 2*u**v + 3
            Z = h*c + f
            A = sp.expand(F.subs(z, Z) + g)
            Ph = phi(F, L)
            H = T**2 + 2*T
            B = sp.expand(H.subs(T, A) + Ph.subs({T: A, z: Z}, simultaneous=True))
            rho = -h*sp.diff(g, u)*L.subs(z, g)
            label = f'd={d},k={k},r={r},v={v}'
            equal('normal_form_jacobian', jac(A, B), rho, label)
            equal('affine_deformation', affine_data(A)[-1], 0, label)
            equal('normal_form_jacobian', jac(A, B - H.subs(T, A)), rho, label+' target shear')
            top = sp.Poly(Ph, z).LC()
            equal('monic_certificates', top, 3*(-1)**k/sp.Integer(d*k+1), label+' leading coefficient')
            rel = (Ph - (V - H))/top
            equal('monic_certificates', sp.Poly(rel, z).LC(), 1, label+' monic')
            equal('monic_certificates', rel.subs({T:A,V:B,z:Z}, simultaneous=True), 0, label+' substitution')
            equal('monic_certificates', (g - (T-F)).subs({T:A,z:Z}, simultaneous=True), 0, label+' u relation')
            expected = -2*v*3*2**(k+1)*u**(r+v*(k+1)-1)
            equal('monomial_classification', rho, expected, label)
            contracted = zero(A.subs(u, 0) - A.subs({u:0,c:0})) and zero(B.subs(u, 0)-B.subs({u:0,c:0}))
            require('monomial_classification', contracted == (r>0), label+' contracted boundary')

    # Non-monomial rho: roots of h or g' away from zero must not be dropped.
    F, L = z**3+z, z**2+z+2
    h, f, g = u+1, u**2, u**2+u+1
    Z = h*c+f
    A = sp.expand(F.subs(z,Z)+g)
    B = sp.expand(phi(F,L).subs({T:A,z:Z}, simultaneous=True))
    equal('general_rho', jac(A,B), -h*sp.diff(g,u)*L.subs(z,g), 'non-monomial rho')
    equal('general_rho', affine_data(A)[-1], 0, 'non-monomial AD')
    mutation('do not replace a general rho by a monomial', len(sp.Poly(jac(A,B),u).terms())>1)


def coefficient_recursion_controls() -> None:
    # Reconstruct every coefficient equation of the proof in an independent frame.
    for d, k in [(2,1),(3,1),(4,2)]:
        F, L, g = z**d+z+2, (z-1)**k+1, u**2+u
        B = sp.expand((T**2 + phi(F,L)).subs(T,F+g))
        poly = sp.Poly(B,z)
        N = poly.degree()
        Fp = sp.Poly(sp.diff(F,z),z)
        coeff = lambda i: poly.nth(i) if 0<=i<=N else sp.S.Zero
        for j in range(N,-1,-1):
            row = Fp.nth(d-1)*sp.diff(coeff(j),u)
            row += sum(Fp.nth(i)*sp.diff(coeff(j+d-1-i),u) for i in range(d-1))
            row -= (j+d)*sp.diff(g,u)*coeff(j+d)
            equal('coefficient_recursion', row, 0, f'd={d},k={k},row={j}')
        equal('coefficient_recursion', jac(F+g,B,z,u), -sp.diff(g,u)*L.subs(z,g), 'constant row')


def affine_boundary_controls() -> None:
    A = (u*c+u**2)**3+u
    alpha, beta, gamma, center, g, residual = affine_data(A)
    equal('affine_deformation', residual, 0, 'moving frame')
    equal('affine_deformation', beta, 2, 'correct f prime / h')
    old_beta = (sp.diff(u**2,u)-(sp.diff(u,u)/u)*u**2)/u
    mutation('earlier beta formula has an extra term', not zero(sp.diff(A,u)-(alpha*c+old_beta)*sp.diff(A,c)-1))
    equal('affine_deformation', sp.diff(center,u), -alpha*center-beta, 'center ODE')
    equal('affine_deformation', sp.diff(g,u), gamma, 'constant term ODE')
    for d in range(2,9):
        A = (u+1)*(c-u**2)**d+u**3+2
        equal('single_critical', affine_data(A)[-1], 0, f'd={d}, algebraic root initially allowed')
        der = sp.Poly(sp.diff(A,c),c)
        require('single_critical', sp.degree(sp.gcd(der,der.diff()),c)==d-2, f'd={d}')
    for M in range(1,13):
        A = c**3+u**M*c+u
        require('finite_prefix_guard', not zero(affine_data(A)[-1]), f'M={M}, AD fails')
        equal('finite_prefix_guard', jac(A,-c), 1+M*u**(M-1)*c, f'M={M}, non-Keller defect')
        equal('finite_prefix_guard', sp.expand(A-(c**3+u)), u**M*c, f'M={M}, exact unseen tail')
    mutation('single critical point at u=0 is insufficient', not zero(affine_data(c**3+u*c+u)[-1]))
    A = u**2*c**2+2*c
    equal('rational_frame_guard', affine_data(A)[-1], 0, 'AD with polar g')
    equal('rational_frame_guard', affine_data(A)[4], -1/u**2, 'g has a genuine finite pole')


def solve_mate(A: sp.Expr, rho: sp.Expr, degree: int) -> sp.Expr | None:
    """Exact bounded linear solve directly from the original Jacobian equations."""
    basis=[c**i*u**j for i in range(degree+1) for j in range(degree+1-i)]
    coeffs=sp.symbols(f'b0:{len(basis)}')
    B=sum(b*m for b,m in zip(coeffs,basis))
    rows=sp.Poly(jac(A,B)-rho,c,u).coeffs()
    mat,rhs=sp.linear_eq_to_matrix(rows,coeffs)
    sol=sp.linsolve((mat,rhs),coeffs)
    if sol is sp.S.EmptySet:
        return None
    tup=next(iter(sol))
    values=[v.subs(dict.fromkeys(coeffs,0)) for v in tup]
    return sp.expand(sum(v*m for v,m in zip(values,basis)))


def bounded_solver_controls() -> None:
    cases=[(c**2+u**2,u,5,True),
           (c**2+u**2,u**2,5,False),
           (c**3+2*c+u,1,6,True),
           (u*c**2+u,u**2,5,False),
           (u**2*c**2+2*c,u,5,False),
           (c**3+u*c,sp.Rational(2,3)*u,5,True)]
    for A,rho,degree,expected in cases:
        B=solve_mate(A,rho,degree)
        require('bounded_linear_solver', (B is not None)==expected, f'A={A},rho={rho}')
        if B is not None:
            equal('bounded_linear_solver', jac(A,B), rho, 'replayed solution')
    # These bounded nonexistence controls do not prove the all-degree theorem.


def weighted_controls() -> None:
    samples=[]
    for v in range(1,6):
        A=c**3+3*c*u**(2*v)
        B=c**4+4*c**2*u**(2*v)+2*u**(4*v)
        samples.append((A,B,v,1,3*v,4*v,24*v*u**(6*v-1)))
        require('beyond_AD', not zero(affine_data(A)[-1]) and not zero(affine_data(B)[-1]), f'v={v}')
        R=T**4+4*T**2*u**(6*v)-V**3+3*V*u**(8*v)+2*u**(12*v)
        equal('weighted_monic_certificate', R.subs({T:A,V:B}, simultaneous=True), 0, f'v={v}')
        equal('weighted_monic_certificate', sp.Poly(R/2,u).LC(), 1, f'v={v}')
        n=6*v+1
        P=sp.expand(A.subs({c:x**n*y,u:1/x},simultaneous=True))
        Q=sp.expand(B.subs({c:x**n*y,u:1/x},simultaneous=True))
        require('retained_extension', P.is_polynomial(x,y), f'v={v} P polynomial')
        require('retained_extension', not Q.is_polynomial(x,y), f'v={v} Q not polynomial')
        equal('retained_extension', jac(P,Q,x,y), 24*v, f'v={v} rational Jacobian')
        equal('retained_extension', sp.expand(Q).coeff(x,-4*v), 2, f'v={v} exact lost term')
    for p in [-3,-1,0,1,2]:
        # Covers positive, zero and negative degree of A, keeping B polynomial.
        A,B=c,u**3
        samples.append((A,B,p,1,p,3,3*u**2))
    samples += [(u*c,u**2*(c**2+1),0,1,1,2,2*u**2),
                (c*u**2,u**3,-2,1,0,3,3*u**4),
                (c**2+u,c**3+sp.Rational(3,2)*c*u,1,2,2,3,-sp.Rational(3,2)*u)]
    for A,B,p,q,D,E,rho in samples:
        equal('weighted_Euler', p*c*sp.diff(A,c)+q*u*sp.diff(A,u),D*A,'first Euler')
        equal('weighted_Euler', p*c*sp.diff(B,c)+q*u*sp.diff(B,u),E*B,'second Euler')
        equal('weighted_Euler', jac(A,B),rho,'original Jacobian')
        aa,bb=A.subs({c:z,u:1}),B.subs({c:z,u:1})
        equal('weighted_Wronskian', E*sp.diff(aa,z)*bb-D*aa*sp.diff(bb,z),q*rho.subs(u,1),'Wronskian')
        require('weighted_Wronskian', sp.degree(sp.gcd(aa,bb),z)==0, 'coprime transverse values')
    A=c**3+3*c*u**2; B=c**4+4*c**2*u**2+2*u**4
    expected=T**4+4*T**2*u**6-V**3+3*V*u**8+2*u**12
    equal('independent_resultant',sp.resultant(A-T,B-V,c),expected,'cubic/quartic elimination')
    mutation('weighted Wronskian sign',not zero(4*sp.diff(A.subs(u,1),c)*B.subs(u,1)-3*A.subs(u,1)*sp.diff(B.subs(u,1),c)+24))
    mutation('omit resultant constant factor',not zero((expected-u**12).subs({T:A,V:B},simultaneous=True)))


def crosslane_and_transport_controls() -> None:
    for v in range(1,9):
        A=c**2+u**v; B=c**3+sp.Rational(3,2)*c*u**v
        equal('R1_rank_zero',jac(A,B),-sp.Rational(3,2)*v*u**(2*v-1),f'v={v}')
        equal('R1_rank_zero',B,phi(z**2,sp.Rational(3,2)*z).subs({T:A,z:c},simultaneous=True),f'v={v} NF')
        # Degree-three monic relation for c from the target shear formula.
        equal('R1_rank_zero',c**3-3*A*c+2*B,0,f'v={v} c integral')
        equal('R1_rank_zero',u**v-(A-c**2),0,f'v={v} u integral')
    for q0 in [1,2,3]:
        for n in [q0+1,q0+3]:
            beta=2/u+1/u**2
            X,Y=u**(-q0),u**n*(c-beta)
            for P,Q in [(x+y**2,y),(x**2+y**3,x*y+1)]:
                A=P.subs({x:X,y:Y},simultaneous=True)
                B=Q.subs({x:X,y:Y},simultaneous=True)
                rhs=q0*u**(n-q0-1)*jac(P,Q,x,y).subs({x:X,y:Y},simultaneous=True)
                equal('chart_transport',jac(A,B),rhs,f'q0={q0},n={n}')
            # A true source automorphism does NOT have both chart functions polynomial.
            A=(x+y**2).subs({x:X,y:Y},simultaneous=True)
            require('chart_transport',not sp.cancel(A).is_polynomial(c,u),'automorphism not wrongly excluded')
            equal('chart_transport',X*u**q0,1,'power belongs to original subfield')
    A=(c+u)**2-u**2; B=c+u
    P=sp.cancel(sp.expand(A.subs({c:x**3*y,u:1/x},simultaneous=True)))
    Q=sp.cancel(sp.expand(B.subs({c:x**3*y,u:1/x},simultaneous=True)))
    equal('retained_extension',jac(A,B),2*u,'simple separated chart')
    equal('retained_extension',jac(P,Q,x,y),2,'source rational constant Jacobian')
    mutation('dropping polynomiality of one source component',P.is_polynomial(x,y) and not Q.is_polynomial(x,y))
    mutation('dropping nonzero Jacobian',jac(c**3+u*c,(c**3+u*c)**2)==0)
    mutation('replace exact homogeneity by its leading form',not zero(jac(c**3+3*c*u**2+c,c**4+4*c**2*u**2+2*u**4)-24*u**5))


def automorphism_inverse_controls() -> None:
    for d in range(2,7):
        A=(c+u**2)**d+u
        B=c+u**2+A**2
        invu=T-(V-T**2)**d
        invc=V-T**2-invu**2
        equal('four_inverse_identities',A.subs({c:invc,u:invu},simultaneous=True),T,f'd={d}, target A')
        equal('four_inverse_identities',B.subs({c:invc,u:invu},simultaneous=True),V,f'd={d}, target B')
        equal('four_inverse_identities',invc.subs({T:A,V:B},simultaneous=True),c,f'd={d}, source c')
        equal('four_inverse_identities',invu.subs({T:A,V:B},simultaneous=True),u,f'd={d}, source u')



def legal_descent_controls() -> None:
    def reduce(A: sp.Expr, B: sp.Expr) -> tuple[sp.Expr, sp.Expr]:
        rho = jac(A, B)
        while True:
            d, N = sp.degree(A, c), sp.degree(B, c)
            if d <= 0 or N <= 0:
                return A, B
            old = d + N
            if N % d == 0:
                m = int(N/d)
                lam = sp.cancel(sp.Poly(B,c).LC()/sp.Poly(A,c).LC()**m)
                require('legal_descent', not lam.free_symbols, 'constant target coefficient')
                B = sp.expand(B-lam*A**m)
            elif d % N == 0:
                m = int(d/N)
                lam = sp.cancel(sp.Poly(A,c).LC()/sp.Poly(B,c).LC()**m)
                require('legal_descent', not lam.free_symbols, 'constant symmetric coefficient')
                A = sp.expand(A-lam*B**m)
            else:
                return A, B
            require('legal_descent', sp.degree(A,c)+sp.degree(B,c)<old, 'strict c-degree decrease')
            equal('legal_descent',jac(A,B),rho,'unchanged original Jacobian')

    for v in range(1,5):
        A=c**3+3*c*u**(2*v)
        B0=c**4+4*c**2*u**(2*v)+2*u**(4*v)
        AA,BB=reduce(A,B0+A**2)
        equal('legal_descent',AA,A,'WH first component')
        equal('legal_descent',BB,B0,'WH recovered')
        # A further known lower target shear is legal, but the leading-degree
        # algorithm does not purport to discover its coefficient.
        equal('legal_descent',jac(A,B0+2*A),jac(A,B0),'known lower target shear')
    A=c**3+u*c
    B0=c**2+sp.Rational(2,3)*u
    AA,BB=reduce(A,B0+A**3+A)
    equal('legal_descent',AA,A,'quadratic-recovery A')
    equal('legal_descent',BB,B0,'quadratic recovered')
    equal('legal_descent',affine_data(BB)[-1],0,'terminal quadratic AD')
    # An exact leading common power does not make the full component separated.
    mutation('leading coefficient is not an exact polynomial root',
             not zero(affine_data(c**3+u*c+u)[-1]))


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args=parser.parse_args()
    for block in [normal_form_controls,coefficient_recursion_controls,affine_boundary_controls,
                  bounded_solver_controls,weighted_controls,crosslane_and_transport_controls,
                  automorphism_inverse_controls,legal_descent_controls]:
        block()
    result={'status':'PASS_FINITE_AUTHOR_CONTROLS_ONLY','python':platform.python_version(),
            'sympy':sp.__version__,'assertions':sum(COUNTS.values()),
            'categories':dict(sorted(COUNTS.items())),'mutations':MUTATIONS,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'independent_review':'NOT_RUN','repository_gate':'NOT_RUN_PARTIAL_CHECKOUT',
            'unrestricted_JC2':'NOT_PROVED'}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
