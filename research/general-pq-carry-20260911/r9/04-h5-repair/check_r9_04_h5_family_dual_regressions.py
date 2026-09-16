#!/usr/bin/env python3
"""Exact A/B regression for the corrected R9-04 two-row dual.

Checks both family-A quadratic roots at (m,n)=(2,7) and family B at
(m,n)=(3,7), using the explicit source primitives only as fixed-case
regression controls.  The universal proof is in the companion markdown.
"""
import sympy as s
from time import perf_counter

start=perf_counter()
z=s.symbols("z")
kappa=s.symbols("kappa")
w=s.symbols("w")
checks=0

def req(expr,label):
    global checks
    if s.simplify(expr) != 0:
        raise AssertionError(f"FAIL {label}: {s.simplify(expr)}")
    checks += 1

def deficit_coeff(H,power,deficit):
    unit=s.expand(w**6*H.subs(z,1/w))
    return s.expand(s.series(unit**power,w,0,deficit+1).removeO()).coeff(w,deficit)

# Family A: m=2,n=7,K=5,p0=17/3, both roots of 2b^2-5b+5.
roots=[(s.Integer(5)+s.I*s.sqrt(15))/4,
       (s.Integer(5)-s.I*s.sqrt(15))/4]
for idx,b in enumerate(roots):
    H=z*(z-1)**4*(z-b)
    R=kappa*z*(z-1)*(2*b*z*(z-1)-7*z**2+15*z-10)/10
    K=5; ell0=34; ell3=31; p0=s.Rational(17,3)
    r4=s.Poly(s.expand(R),z).coeff_monomial(z**4)
    c0=s.Poly(s.expand(H**K*R),z).coeff_monomial(z**ell0)
    c3=s.Poly(s.expand(H**K*R),z).coeff_monomial(z**ell3)
    h3=deficit_coeff(H,p0,3)
    req(c0-r4,f"A root {idx} critical")
    req(c3-r4*h3+kappa/s.Integer(9),f"A root {idx} deficit-three")

# Family B: m=3,n=7,K=11,p0=35/3.
H=z*(z-1)**5
R=-kappa*z*(z-1)*(14-21*z+9*z**2)/14
K=11; ell0=70; ell3=67; p0=s.Rational(35,3)
r4=s.Poly(s.expand(R),z).coeff_monomial(z**4)
c0=s.Poly(s.expand(H**K*R),z).coeff_monomial(z**ell0)
c3=s.Poly(s.expand(H**K*R),z).coeff_monomial(z**ell3)
h3=deficit_coeff(H,p0,3)
req(c0-r4,"B critical")
req(c3-r4*h3+kappa/s.Integer(9),"B deficit-three")

print(f"PASS: {checks} exact family-dual checks in {perf_counter()-start:.3f}s")
