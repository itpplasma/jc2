#!/usr/bin/env python3
"""Exact audit of the omitted ``Y^2+1`` factor in the A2=0 curve.

This is a scoped characteristic-zero check, not a JC2 proof.  The factor
``Y^2+1`` occurs in the corrected projection gcd for the original k5/k6
curve equations.  Here we intersect it with the original A2=0 equation and
the legal condition r != 0.  The resulting ideal is the unit ideal.
"""
import sympy as sp


r, Y, q = sp.symbols("r Y q")
Q4 = Y**4 - 6*Y**3 + 5*Y**2 + 4
A2 = (
    (Y - 1)**2 * Q4 * r**2
    + 16 * Y * (Y - 1) * (Y**2 + 1) * r
    + 16 * Y**2 * (Y**2 + 1)
)

# This is the exact coefficient of c^2 in the original k4 numerator after
# the note-07 equations P2=k3=0, not a pseudo-remainder from note 08.
modulus = sp.Poly(Y**2 + 1, Y, domain=sp.QQ)
remainder = sp.Poly(A2, Y, domain=sp.QQ[r]).rem(modulus).as_expr()
assert sp.expand(remainder - 12 * r**2) == 0

# Saturate by the legal factor r.  The auxiliary equation q*r-1 is expanded
# over Q, so this is a characteristic-zero certificate rather than a
# finite-field or numerical test.
GB = sp.groebner(
    [Y**2 + 1, A2, q * r - 1],
    Y, r, q,
    order="lex",
    domain=sp.QQ,
)
assert len(GB.polys) == 1 and GB.polys[0].as_expr() == 1

print("PASS triple-root A2=0 audit at Y^2+1")
print("A2 mod (Y^2+1) = 12*r^2")
print("legal saturated characteristic-zero ideal: [1]")
print("scope: omitted projection factor only; no claim about A2!=0 candidates")
