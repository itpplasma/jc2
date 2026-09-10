#!/usr/bin/env python3
"""Exact self-checks for the signed-weight strip and marked resonance chart.

Run with Python 3 and SymPy. No external code is reused. These bounded
checks validate identities and controls, not the universal paper theorem.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from math import gcd
from pathlib import Path

import sympy as sp

x, y, z, w, Y, t = sp.symbols('x y z w Y t')
counts: Counter[str] = Counter()


def check(group: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(f'Failed check in {group}')
    counts[group] += 1


def equal(group: str, lhs: sp.Expr, rhs: sp.Expr = sp.S.Zero) -> None:
    check(group, sp.cancel(lhs - rhs) == 0)


def bracket(F: sp.Expr, G: sp.Expr, a=x, b=y) -> sp.Expr:
    return sp.diff(F, a) * sp.diff(G, b) - sp.diff(F, b) * sp.diff(G, a)


# The signed-coordinate chain rule, with a genuinely rational slice.
f = Y**4 + 2*Y**2 + Y + 3
A = (Y**2 + 3)/(Y - 2)
for r in range(1, 4):
    for s in range(r + 1, r + 4):
        if gcd(r, s) != 1:
            continue
        for N in range(1, 4):
            S = z**(r-s) * A.subs(Y, z**s*y)
            H = z**(-N) * f.subs(Y, z**s*y)
            actual = bracket(S, H, z, y)/(r*z**(r-1))
            expected = z**(-N)/r * (N*sp.diff(A,Y)*f-(s-r)*A*sp.diff(f,Y))
            equal('signed_chain_rule', actual, expected.subs(Y,z**s*y))

# Exact inequality supporting the all-degree root argument.
for a in range(1, 8):
    for b in range(a+1, 10):
        for r in range(1, 6):
            for s in range(r+1, 8):
                N = s*b-r*a
                check('strict_degree_inequality', 0 < (s-r)*b < N)
                for L in (1, 2, 5):
                    check('infinity_multiplier', N*L-(s-r)*b > 0)
                for e in (0, 1, b):
                    for k in (-1, -2):
                        check('finite_pole_multiplier', N*k-(s-r)*e < 0)

# Nonmonomial first-face models cannot have the required linear A.
a0, b0 = sp.symbols('a0 b0')
for r,s,aa,bb in ((1,2,2,3),(1,3,3,4),(2,3,3,5),(2,5,5,7)):
    N=s*bb-r*aa
    face=Y**(bb-r)*(Y**r+1)
    eq=sp.Poly(sp.expand(N*face*a0-(s-r)*(a0*Y+b0)*sp.diff(face,Y)-face),Y)
    check('linear_slice_inconsistent', sp.linsolve(eq.all_coeffs(),(a0,b0)) == sp.EmptySet)

# The diagonal endpoint does not force a monomial face.
H = y*(x*y+1)
equal('diagonal_endpoint_control', bracket(x*y,H),H)


def generic_strip(alpha: int, beta: int, p: int, seed: int) -> sp.Expr:
    n=beta*p
    top=x**(alpha*p)*y**n
    terms=[]
    for i in range(alpha*p+1):
        for j in range(n+1):
            if (i,j)==(alpha*p,n) or j-i>(beta-alpha)*p:
                continue
            c=((11*i+7*j+seed)%9)-4
            if c:
                terms.append(c*x**i*y**j)
    return sp.expand(top+sum(terms))

# Full transformed Jacobian identity and exact original-descent constraints.
for alpha,beta,p,q in ((1,2,1,2),(1,2,2,3),(1,3,1,2),(2,3,1,2)):
    N=beta-alpha
    n,m=beta*p,beta*q
    P=generic_strip(alpha,beta,p,1)
    Q=generic_strip(alpha,beta,q,3)
    lead=sp.Poly(P,y).coeff_monomial(y**(n-1))
    K=sp.cancel(lead/(n*x**(alpha*p-1)))
    check('centering_affine', sp.Poly(K,x).degree() <= 1)
    slope=sp.Poly(K,x).coeff_monomial(x)
    P=sp.expand(P.subs(y,y-slope))
    Q=sp.expand(Q.subs(y,y-slope))
    kappa=sp.cancel(K-slope*x)
    check('centering_constant', not kappa.has(x))
    AA=sp.cancel(x**(N*p)*P.subs(y,(w-kappa)/x)).expand()
    BB=sp.cancel(x**(N*q)*Q.subs(y,(w-kappa)/x)).expand()
    Ap,Bp=sp.Poly(AA,x,w),sp.Poly(BB,x,w)
    equal('monic_and_depressed',sp.Poly(AA,w).LC(),1)
    equal('monic_and_depressed',sp.Poly(AA,w).coeff_monomial(w**(n-1)))
    lhs=x*bracket(AA,BB,x,w)+N*(q*sp.diff(AA,w)*BB-p*AA*sp.diff(BB,w))
    rhs=x**(N*(p+q))*bracket(P,Q).subs(y,(w-kappa)/x)
    equal('full_log_jacobian',lhs,rhs)
    for poly,component_power,degree in ((AA,p,n),(BB,q,m)):
        xp=sp.Poly(poly,x)
        for r in range(degree+1):
            row=xp.coeff_monomial(x**r)
            wp=sp.Poly(row,w)
            check('original_descent_degree',wp.is_zero or wp.degree() <= degree-r)
            order=max(N*component_power-r,0)
            for ell in range(order):
                equal('original_descent_jet',sp.diff(row,w,ell).subs(w,kappa))
    equal('round_trip',x**(-N*p)*AA.subs(w,x*y+kappa),P)
    for j in range(2,n+1):
        Uj=sp.Poly(AA,w).coeff_monomial(w**(n-j))
        check('coefficient_degree',Uj==0 or sp.Poly(Uj,x).degree()<=j)
        uj=sp.expand(z**(-N*j)*Uj.subs(x,z**beta))
        for term in sp.Add.make_args(uj):
            if term==0:
                continue
            exponent=int(term.as_powers_dict().get(z,0))
            check('pole_bound',exponent>=-N*j)
            check('deck_character',(exponent-alpha*j)%beta==0)
    # Verify the rescaling against the original ramified normalization.
    kval=kappa*z**(-N)
    original_A=P.subs({x:z**beta,y:(t-kval)/z**alpha},simultaneous=True)
    rescaled_A=z**(-N*n)*AA.subs({x:z**beta,w:z**N*t},simultaneous=True)
    equal('ramified_rescaling',original_A,rescaled_A)

# Marked common-root form and a family saturating the allowed shift pole.
c=sp.symbols('c', nonzero=True)
for alpha,beta,d in ((1,2,1),(1,3,1),(2,3,1),(2,5,2),(3,5,2)):
    N=beta-alpha
    g=beta*d
    kappa=sp.Rational(alpha,beta)*c
    DD=(w-kappa)**(N*d)*(w-kappa+c)**(alpha*d)
    Dp=sp.Poly(DD,w)
    equal('marked_root_form',Dp.LC(),1)
    equal('marked_root_form',Dp.coeff_monomial(w**(g-1)))
    check('marked_root_form',Dp.degree()==g)
    for j in range(N*d):
        equal('marked_root_multiplicity',sp.diff(DD,w,j).subs(w,kappa))

for alpha,beta,p,q in ((1,2,2,3),(1,3,2,3),(2,3,1,2)):
    N=beta-alpha
    HH=y**N*(x*y+c)**alpha
    PP,QQ=HH**p,HH**q
    equal('polynomial_zero_bracket_control',bracket(PP,QQ))
    n=beta*p
    row=sp.Poly(sp.expand(PP),y).coeff_monomial(y**(n-1))
    kappa=sp.Rational(alpha,beta)*c
    equal('sharp_shift_pole',row,n*kappa*x**(alpha*p-1))
    R=-(x*y+c)**(1-alpha)/(N*y**N)
    equal('rational_unit_bracket_control',bracket(HH,R),1)
    rational_Q=HH**q+R/(p*HH**(p-1))
    equal('rational_unit_bracket_control',bracket(PP,rational_Q),1)
    check('rational_control_not_polynomial',sp.fraction(sp.cancel(rational_Q))[1].has(x,y))

# General converse: arbitrary rows obeying the descent jets reconstruct
# a polynomial in the stated rectangle, not merely one on a cover.
for alpha,beta,p in ((1,2,2),(1,3,2),(2,3,1)):
    N=beta-alpha
    n=beta*p
    kappa=sp.Rational(2,3)
    AA=w**n
    # Use (w-kappa)^n for a monic base; depression is not needed here.
    AA=(w-kappa)**n
    for r in range(n+1):
        lo=max(N*p-r,0)
        hi=n-r
        for j in range(lo,hi+1):
            if r==0 and j==n:
                continue
            AA += sp.Rational((r+2*j)%5-2,3)*x**r*(w-kappa)**j
    P=sp.cancel(x**(-N*p)*AA.subs(w,x*y+kappa)).expand()
    poly=sp.Poly(P,x,y)
    for (i,j),coef in poly.terms():
        check('converse_rectangle',0<=i<=alpha*p and 0<=j<=beta*p)
        check('converse_strip',j-i<=N*p)
    equal('converse_corner',poly.coeff_monomial(x**(alpha*p)*y**(beta*p)),1)

result={
    'status':'PASS',
    'assertions':sum(counts.values()),
    'groups':dict(sorted(counts.items())),
    'sympy_version':sp.__version__,
    'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'scope':'Bounded exact identity checks and countercontrols; not a proof of JC2 or independent review.'
}
print(json.dumps(result,indent=2,sort_keys=True))
