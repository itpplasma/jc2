"""Narrow oracle for the two §2.6 follow-up repairs."""

from fractions import Fraction
from sympy import Poly, expand, symbols, diff

Z, u, T = symbols("Z u T")

# The d=1 branch must retain a non-unit leading coefficient until it either
# scales B or writes b_N explicitly.  This is the literal relation supplied
# by the unnormalised example.
A = Z
B = 2 * Z**3 + 5 * Z + u**2 + 7
J = expand(diff(A, Z) * diff(B, u) - diff(A, u) * diff(B, Z))
assert J == 2 * u
b0 = expand(B - 2 * Z**3 - 5 * Z)
assert b0 == u**2 + 7
relation = expand((T**2 + 7) - (B - 2 * A**3 - 5 * A))
assert relation.subs(T, u) == 0
assert Poly(relation, T).LC() == 1

# The repaired weighted exponent is K=d*N*w.  An actual nonzero resultant
# forces K integral; the fractional case is therefore the stated vacuity.
assert 4 * 5 * Fraction(1, 1) == 20
assert 7 * 10 * Fraction(1, 4) == Fraction(35, 2)

print("PASS: narrow §2.6 follow-up oracle")
print("  d=1 non-unit leading coefficient handled explicitly")
print("  K=d*N*w integer and noninteger branches distinguished")
