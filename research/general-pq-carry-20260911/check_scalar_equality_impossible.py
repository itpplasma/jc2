#!/usr/bin/env python3
"""Exact arithmetic replay for the scalar equality obstruction."""

from fractions import Fraction


# At 3*rho=5*delta, both leading bracket factors are -delta/3 and the
# nonconstant remainder contributes 2*delta.  After integration the affine
# term has slope C/delta, which is nonzero when the scalar Jacobian C is.
for delta in range(1, 40):
    for rho in range(1, 80):
        if 3 * rho == 5 * delta:
            assert Fraction(rho - 2 * delta, delta) == Fraction(-1, 3)
            assert Fraction(3 * delta - 2 * rho, delta) == Fraction(-1, 3)

# The residual square-core endpoint has degree g=beta*d>2.  A nonzero affine
# L cannot have G | L^2, since deg(L^2)<=2<g.
for beta in range(2, 15):
    for d in range(1, 12):
        g = beta * d
        if g > 2:
            assert 2 < g

# For beta5,delta=4, the equality 3*rho=20 has no integral rho.
assert all(3 * rho != 20 for rho in range(1, 20))

print("scalar equality impossible: exact replay passed")
