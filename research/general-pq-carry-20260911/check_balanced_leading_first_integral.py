#!/usr/bin/env python3
"""Exact symbolic replay of the balanced-leading first-integral identity."""

import sympy as sp


d, rho = sp.symbols("d rho", nonzero=True)
G, n, r = sp.symbols("G n r", nonzero=True)
Gp, np, rp = sp.symbols("Gp np rp")

# n^2=G*q gives q'/q=2*n'/n-G'/G.  Substitute this in the balanced
# bracket and compare with y'= (y-6)*((4-3rho/d)/G*G' - r'/r).
q = n**2 / G
qp = q * (2 * np / n - Gp / G)
bracket = (
    (rho - 2 * d) * n * qp
    + (3 * d - 2 * rho) * np * q
    + 2 * d * G * rp
    - 2 * (4 * d - 3 * rho) * Gp * r
)
y = n * q / (G * r)
yp = y * (3 * np / n - 2 * Gp / G - rp / r)
rhs = (y - 6) * ((4 - 3 * rho / d) * Gp / G - rp / r)

# The bracket equation is equivalent to yp=rhs; the exact proportionality is
# yp-rhs = -3*bracket/(G*d*r).
assert sp.simplify(yp - rhs + 3 * bracket / (G * d * r)) == 0

# The exponent mu=5-3rho/d is positive exactly in the pre-scalar range.
for delta in range(1, 30):
    for order in range(1, 5 * delta // 3 + 1):
        if 3 * order < 5 * delta:
            assert 5 - sp.Rational(3 * order, delta) > 0

print("balanced-leading first integral: exact replay passed")
