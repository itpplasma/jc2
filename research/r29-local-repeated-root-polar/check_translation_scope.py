#!/usr/bin/env python3
"""Exact obstruction to translating a repeated root to the origin. Not a JC2 proof.

Notes 14 and 15 compute with A0 = u^6 and A0 = u^5(u-r), i.e. a repeated root
AT THE ORIGIN. Transporting those conclusions to a repeated root at general
alpha requires the substitution u -> v + alpha to carry a packet-13 family to
a packet-13 family. It does not.

C0 is tied to A0 by C0 = c0 + c1 u + c2 u^2 - 2 a4 u^3 - 2 a5 u^4 - 2 u^5.
After u -> v + alpha the a_i become the coefficients of the translated A0, so
the packet-13 form in v REQUIRES specific v^4 and v^3 coefficients. The actual
translated C0 has different ones. This script exhibits the exact difference.
"""
import sympy as sp

u, v, alpha = sp.symbols("u v alpha")
a0, a1, a2, a3, a4, a5 = sp.symbols("a0 a1 a2 a3 a4 a5")
c0, c1, c2 = sp.symbols("c0 c1 c2")

A0 = u**6 + a5*u**5 + a4*u**4 + a3*u**3 + a2*u**2 + a1*u + a0
C0 = c0 + c1*u + c2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5

# a_i of the translated A0
At = sp.Poly(sp.expand(A0.subs(u, v + alpha)), v)
newa = list(reversed(At.all_coeffs()))
assert newa[6] == 1, "translation must preserve monic degree six"
A4, A5 = newa[4], newa[5]

actual = sp.Poly(sp.expand(C0.subs(u, v + alpha)), v)
required = sp.Poly(sp.expand(c0 + c1*v + c2*v**2 - 2*A4*v**3 - 2*A5*v**4 - 2*v**5), v)

d5 = sp.simplify(actual.coeff_monomial(v**5) - required.coeff_monomial(v**5))
d4 = sp.simplify(actual.coeff_monomial(v**4) - required.coeff_monomial(v**4))
d3 = sp.simplify(actual.coeff_monomial(v**3) - required.coeff_monomial(v**3))

assert d5 == 0, d5
assert sp.simplify(d4 - 2*alpha) == 0, d4
assert sp.simplify(d3 - 2*alpha*(a5 + 5*alpha)) == 0, d3

# The obstruction vanishes exactly on alpha = 0, and nowhere else in general.
assert sp.simplify(d4.subs(alpha, 0)) == 0 and sp.simplify(d3.subs(alpha, 0)) == 0
assert sp.simplify(d4.subs(alpha, 1)) == 2

print("PASS r29 translation scope")
print("C0 after u -> v+alpha differs from the packet-13 form in v by")
print("  v^4 coefficient: 2*alpha")
print("  v^3 coefficient: 2*alpha*(a5 + 5*alpha)")
print("so notes 14-15 (A0 = u^6, u^5(u-r)) are alpha = 0 statements only")
