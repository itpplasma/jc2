#!/usr/bin/env python3
"""Exact scoped checks for R26 note 20: global passport Hermite congruences."""

import sympy as sp

w, a, b, gamma, K = sp.symbols("w a b gamma K", nonzero=True)

# ---------------------------------------------------------------------------
# S211, scaled double root a=1.
# ---------------------------------------------------------------------------
q = w**2 - 3*w + 3
c211 = gamma*w*(w-1)**2*q
Delta211 = w-1
A211 = -K/(3*gamma*(w-1))
B211 = sp.cancel(Delta211*A211)
m211 = w**2*(w-1)**5*q**2

assert sp.simplify(Delta211*c211**2 - gamma**2*m211) == 0
assert sp.simplify(B211 + K/(3*gamma)) == 0

rho211 = sp.cancel(A211/c211**2)
R211 = sp.cancel(-rho211)
assert sp.simplify(R211 - K/(3*gamma**3*m211)) == 0

apart211 = (
    K/(3*gamma**3*(w-1)**5)
    - 2*K/(3*gamma**3*(w-1)**2)
    - K/(27*gamma**3*w**2)
    - 7*K/(27*gamma**3*w)
    + K/(9*gamma**3*q**2)
    + K*(7*w-2)/(27*gamma**3*q)
)
assert sp.simplify(R211-apart211) == 0

s = sp.symbols("s")
pp1 = sp.series(R211.subs(w, 1+s), s, 0, 0).removeO()
expected_pp1 = K/(3*gamma**3*s**5) - 2*K/(3*gamma**3*s**2)
assert sp.simplify(pp1-expected_pp1) == 0

# Thus the S211 cleared target is the nonzero constant K/(3 gamma^3):
assert sp.simplify(m211*R211 - K/(3*gamma**3)) == 0

# ---------------------------------------------------------------------------
# S22, reduced by the golden relation a^2-3ab+b^2=0.
# ---------------------------------------------------------------------------
golden = a**2 - 3*a*b + b**2
c22 = gamma*w*(w-a)**2*(w-b)**2
Delta22 = (w-a)*(w-b)
A1 = -K/(3*gamma*a**2*b)
A2 = -K/(3*gamma*a*b**2)
A22 = A1/(w-a) + A2/(w-b)
B22 = sp.cancel(Delta22*A22)
m22 = w**2*(w-a)**5*(w-b)**5

assert sp.simplify(Delta22*c22**2 - gamma**2*m22) == 0

target_B22 = -K*((a+b)*w-3*a*b)/(3*gamma*a**2*b**2)
numB = sp.together(B22-target_B22).as_numer_denom()[0]
remB = sp.rem(sp.Poly(sp.expand(numB), a), sp.Poly(golden, a)).as_expr()
assert sp.factor(remB) == 0

rho22 = sp.cancel(A22/c22**2)
R22 = sp.cancel(-rho22)
target_R22 = K*((a+b)*w-3*a*b)/(3*gamma**3*a**2*b**2*m22)
numR = sp.together(R22-target_R22).as_numer_denom()[0]
remR = sp.rem(sp.Poly(sp.expand(numR), a), sp.Poly(golden, a)).as_expr()
assert sp.factor(remR) == 0

# The degree-12 cleared target is affine in w.
cleared22 = K*((a+b)*w-3*a*b)/(3*gamma**3*a**2*b**2)
assert sp.Poly(sp.together(cleared22).as_numer_denom()[0], w).degree() == 1
assert sp.Poly(m211, w).degree() == 11
assert sp.Poly(m22, w).degree() == 12

print("PASS: S211 endpoint matching is a degree-11 constant Hermite remainder")
print("PASS: S211 exact principal part has the s^-4, s^-3, s^-1 three-gap")
print("PASS: S22 endpoint matching is a degree-12 affine Hermite remainder")
print("PASS: S22 affine target holds modulo the golden relation")
