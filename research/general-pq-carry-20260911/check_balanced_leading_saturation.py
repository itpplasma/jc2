#!/usr/bin/env python3
"""Exact replay for the universal balanced-leading saturation control."""

import sympy as sp


w, delta, rho, u = sp.symbols("w delta rho u", nonzero=True)
T = sp.Function("T")(w)
D = sp.Function("D")(w)

G = T**3 * D
n = u * T**2 * D
q = u**2 * T * D
r = u**3 * D / 6

square = sp.expand(n**2 - G * q)
balance = sp.expand(
    (rho - 2 * delta) * n * sp.diff(q, w)
    + (3 * delta - 2 * rho) * sp.diff(n, w) * q
    + 2 * delta * G * sp.diff(r, w)
    - 2 * (4 * delta - 3 * rho) * sp.diff(G, w) * r
)

assert square == 0
assert balance == 0

# Live beta5 degree and marked-factor control, without adjoining a cube root of 36.
G5 = w**5 * (w**5 + 1) ** 3
q5_without_scalar = w**3 * (w**5 + 1)
n5_without_scalar = w**4 * (w**5 + 1) ** 2
r5 = w**2

assert sp.degree(G5, w) == 20
assert sp.degree(q5_without_scalar, w) == 8
assert sp.degree(n5_without_scalar, w) == 14
assert sp.degree(r5, w) == 2
assert sp.rem(G5, w**4, domain=sp.QQ) == 0
assert sp.Poly(G5, w).LC() == 1
assert sp.Poly(G5, w).coeff_monomial(w**19) == 0

print("balanced-leading saturation: exact symbolic replay passed")
