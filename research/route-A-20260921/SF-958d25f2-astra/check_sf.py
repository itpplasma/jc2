#!/usr/bin/env python3
"""Exact AUTHOR regressions for SF. Not a proof of a Keller source or JC2.

Specification: compare source-coordinate differentiation with collar formulas;
compare differential residues with multiplication-matrix field traces; test
codifferent bounds against every basis weight; and test the explicit finite
non-Keller averaging control. The cohomology/source adapters require proof
review and are NOT certified by these finite tests.
"""
from __future__ import annotations
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import platform
import sympy as sp

x, y, t, z, u, v, w = sp.symbols('x y t z u v w')
r, s, U, V = sp.symbols('r s U V')
COUNTS: Counter[str] = Counter()

def equal(cat: str, lhs: sp.Expr, rhs: sp.Expr) -> None:
    if sp.cancel(sp.together(lhs-rhs)) != 0:
        raise AssertionError(f'{cat}: {lhs} != {rhs}')
    COUNTS[cat] += 1

def check(cat: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(cat)
    COUNTS[cat] += 1

def lcoeff(expr: sp.Expr, var: sp.Symbol, power: int) -> sp.Expr:
    """Coefficient for a finite Laurent polynomial, not a general series."""
    return sp.expand(expr).coeff(var, power)

def order(expr: sp.Expr, var: sp.Symbol) -> int:
    numerator, denominator = sp.fraction(sp.cancel(expr))
    if numerator == 0:
        raise ValueError('order of zero is not finite')
    pn, pd = sp.Poly(numerator, var), sp.Poly(denominator, var)
    return min(k[0] for k, _ in pn.terms())-min(k[0] for k, _ in pd.terms())

def power_matrix(n: int, parameter: sp.Symbol) -> sp.Matrix:
    """Multiplication by T in basis 1,...,T^(n-1), T^n=parameter."""
    m = sp.zeros(n)
    for j in range(n-1):
        m[j+1,j] = 1
    m[0,n-1] = parameter
    return m

def collar_checks() -> None:
    for a in range(2,9):
        for m in range(2,a+1):
            cs={j: sp.Rational((-1)**j*(j-m+1),j+1) if j>=m else sp.Integer(0)
                for j in range(2,a+1)}
            C=sum(cs[j]*t**j for j in cs)
            Y=C+t**(a+1)*z
            Z=x**(a+1)*y-sum(cs[j]*x**(a+1-j) for j in cs)
            equal('exact_collar', Z.subs({x:1/t,y:Y}, simultaneous=True), z)
            dZ=sp.diff(Z,x).subs({x:1/t,y:Y}, simultaneous=True)
            proposed=sum(j*cs[j]*t**(j-a) for j in cs)+(a+1)*t*z
            equal('translation_identity', dZ, proposed)
            check('translation_order', order(dZ,t)==m-a)
            equal('other_translation', sp.diff(Z,y).subs(x,1/t), t**(-a-1))
            equal('volume_order', sp.diff(1/t,t)*sp.diff(Y,z), -t**(a-1))
            for kappa in (sp.Integer(1),sp.Rational(-3,2)):
                for j in range(a):
                    lam=-kappa*x**j*y
                    equal('source_primitive', -sp.diff(lam,y), kappa*x**j)
                    collar=lam.subs({x:1/t,y:Y}, simultaneous=True)*sp.diff(1/t,t)
                    expected=kappa*cs.get(j+1,sp.Integer(0))
                    equal('collar_residue', lcoeff(collar,t,-1), expected)
                    check('regular_top_form', a-1-j>=0)
                    if j==m-1:
                        check('first_nonzero_residue', expected!=0)
            for h in (sp.Integer(0), 1+y, y**3-2*y+5):
                g=x+h
                equal('slice_on_plane', sp.diff(g,x), 1)
                check('slice_pole', order(g.subs({x:1/t,y:Y},simultaneous=True),t)==-1)
            if m==a:
                dz=a*cs[a]+(a+1)*t*z
                for n in range(3):
                    for h in (t**n*(z+1), t**n/(z+1), t**n*z/(1+t*z)):
                        dh=-t**2*sp.diff(h,t)+dz*sp.diff(h,z)
                        check('gauss_ring_samples', dh==0 or order(dh,t)>=0)
    # A nonzero c1 is invisible to the top-form order but not to residues.
    for a in range(2,7):
        Y=t+t**(a+1)*z
        equal('premise_mutation', sp.diff(1/t,t)*sp.diff(Y,z), -t**(a-1))
        equal('premise_mutation', lcoeff(Y/t**2,t,-1), 1)

def trace_checks() -> None:
    for a in range(1,7):
        T=power_matrix(a,u)
        powers={n:(T**n).trace() for n in range(-a-7,a+8)}
        for f in range(1,5):
            A=power_matrix(f,v)
            rp={j:(A**j).trace() for j in range(f+1)}
            for n in range(-5,6):
                for j in (0,f):
                    # beta=t^n*w^j dt; dt=du/(a*t^(a-1)).
                    traced=powers[n-a+1]*rp[j]/a
                    expected=rp[j] if n==-1 else 0
                    equal('differential_trace_residue', lcoeff(traced,u,-1),expected)
                    if n>=0:
                        check('regular_form_trace', traced==0 or order(traced,u)>=0)
            equal('log_trace_factor', powers[-a]*rp[0]/a, f/u)
            if a>1:
                check('wrong_normal_length_mutation', f/u != a*f/u)
        for pole in range(a+2):
            weighted=[sp.cancel(powers[k-pole]) for k in range(a)]
            all_regular=all(h==0 or order(h,u)>=0 for h in weighted)
            check('codifferent_weighted_basis', all_regular==(pole<=a-1))
        # Residue-field cancellation is genuine over C(v).
        for f in range(2,6):
            A=power_matrix(f,v)
            for j in range(1,f):
                equal('residue_extension', (A**j).trace(),0)
            equal('residue_extension', (A**f).trace(), f*v)

def coframe_checks() -> None:
    P=x+y**2; Q=y; kappa=sp.Integer(1)
    for j in range(6):
        A=-kappa*x**j*y
        # A dx = A dP -2y A dQ; D_U=partial_x,
        # D_V=partial_y-2y partial_x.
        coP=A; coQ=-2*y*A
        d=sp.diff(coQ,x)-(sp.diff(coP,y)-2*y*sp.diff(coP,x))
        equal('keller_coframe_sign',d,x**j)
        # Degree-one trace makes b_r=0; choose H_U=(U-V^2)^j.
        H=sp.integrate((U-V**2)**j,U)
        gammaQ=H.subs({U:P,V:Q})
        d_beta=d-sp.diff(gammaQ,x)
        equal('positive_automorphism_control',d_beta,0)

def nonkeller_controls() -> None:
    c=sp.Rational(3,2)
    for a in range(2,10):
        P=y; Q=x**(a+1)*y-c*x
        jac=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
        equal('finite_control', jac, c-(a+1)*x**a*y)
        check('nonkeller_guard', sp.diff(jac,y)!=0)
        equal('target_descent_identity', (sp.diff(Q,x)-a*c)*x, (a+1)*Q)
        Y=c*t**a+t**(a+1)*z
        equal('finite_control', Q.subs({x:1/t,y:Y},simultaneous=True),z)
        equal('finite_control', sp.diff(Q,x).subs({x:1/t,y:Y},simultaneous=True),
              a*c+(a+1)*t*z)
    h=r+s**2; k=s+h**2
    def delta(g: sp.Expr) -> sp.Expr:
        return sp.expand((1+4*h*s)*sp.diff(g,r)-2*h*sp.diff(g,s))
    def avg(g: sp.Expr) -> sp.Expr:
        return sp.expand((g+g.subs(r,-r))/2)
    equal('lnd_source_coordinates',delta(h),1)
    equal('lnd_source_coordinates',delta(k),0)
    g=r
    for _ in range(5):
        g=delta(g)
    equal('lnd_source_coordinates',g,0)
    g=s
    for _ in range(3):
        g=delta(g)
    equal('lnd_source_coordinates',g,0)
    equal('averaged_derivation',avg(delta(r**2)),8*r**2*s)
    equal('averaged_derivation',avg(delta(s)),-2*s**2)
    g=V
    for n in range(1,10):
        g=sp.expand(8*U*V*sp.diff(g,U)-2*V**2*sp.diff(g,V))
        equal('not_locally_nilpotent',g,(-2)**n*sp.factorial(n)*V**(n+1))
        check('not_locally_nilpotent_nonzero',g!=0)
    # This finite quotient is NOT a Keller map.
    equal('nonkeller_guard',sp.det(sp.Matrix([[2*r,0],[0,1]])),2*r)


def chart_strategy_checks() -> None:
    for q in range(1,9):
        jac=sp.det(sp.Matrix([[sp.diff(w**q,w),0],[0,1]]))
        equal('cyclic_source_chart',jac,q*w**(q-1))
        check('cyclic_etale_boundary',bool(jac.subs(w,0)!=0)==(q==1))
        check('cyclic_etale_open',jac.subs(w,1)!=0)
        if q>1:
            disc=sp.discriminant(w**q-U,w)
            check('cyclic_discriminant',order(disc,U)==q-1)
    for q in range(1,6):
        for a in range(1,8):
            bs={j:sp.Rational(j+2,j+1) for j in range(1,q+a+3)}
            beta=sum(bs[j]*t**(-j) for j in bs)
            X=t**(-q); Y=t**(q+a)*(z-beta)
            det=sp.diff(X,t)*sp.diff(Y,z)-sp.diff(X,z)*sp.diff(Y,t)
            equal('puiseux_volume_identity',det,-q*t**(a-1))
            lam=-Y*sp.diff(X,t)
            equal('puiseux_resonance',lcoeff(lam,t,-1),-q*bs[a])
            corrected=Y+bs[a]*t**q
            equal('puiseux_resonance_eliminated',
                  lcoeff(-corrected*sp.diff(X,t),t,-1),0)
            for G in (x,y,x*y+x**2,y**2+x*y):
                Gtheta=sp.expand(G.subs({x:X,y:Y},simultaneous=True))
                equal('pulled_polynomial_exact_residue',
                      lcoeff(sp.diff(Gtheta,t),t,-1),0)
            # A Laurent x fails chart regularity even for the identity Keller map.
            check('source_chart_premise_guard',order(X,t)<0)


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('checks.json'))
    args=parser.parse_args()
    collar_checks(); trace_checks(); coframe_checks(); nonkeller_controls(); chart_strategy_checks()
    result={
        'status':'PASS_AUTHOR_FINITE_CONTROLS_ONLY',
        'assertions':sum(COUNTS.values()),
        'categories':dict(sorted(COUNTS.items())),
        'python':platform.python_version(), 'sympy':sp.__version__,
        'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'proof_review':'PENDING', 'source_existence':'NOT_TESTED',
        'full_repository_gate':'NOT_RUN', 'lean':'NOT_RUN',
        'jc2':'OPEN',
    }
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__':
    main()
