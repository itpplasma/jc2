#!/usr/bin/env python3
"""Fresh exact checks for the e=3 residual and its T(2,7) fibre equation."""

from fractions import Fraction
from math import gcd


# Recompute the C414 ceiling intersection from its reviewed s.1--3 table,
# then subtract the independently reviewed actual-source G<=2 theorem.
ceilings = {
    1: 12,
    3: 11,
    5: 9,
    7: 8,
    9: 7,
    11: 7,
    13: 7,
    15: 7,
    17: 7,
    19: 7,
    21: 7,
}
residual = {}
for j, e_max in ceilings.items():
    residual[j] = [e for e in range(2, e_max + 1) if gcd(e, 17 - j) > 2]

expected = {
    1: [4, 8, 12],
    3: [7],
    5: [3, 4, 6, 8, 9],
    7: [5],
    9: [4],
    11: [3, 6],
    13: [4],
    15: [],
    17: [3, 4, 5, 6, 7],
    19: [],
    21: [4],
}
assert residual == expected
e3_levels = [j for j, es in residual.items() if 3 in es]
assert e3_levels == [5, 11, 17]
print("C414 ceilings intersected with G>2:")
for j, es in residual.items():
    print(f"  j={j:2d}, B={17-j:3d}: {es}")
print("e=3 levels:", e3_levels)


# Check the source-star companion equation in its unsimplified orbifold-Euler
# form. For T(2,7), the two cone indicators are a2,a7 in {0,1}.
solutions = []
for q in range(1, 4):
    for r in range(4):
        for a2 in range(2):
            for a7 in range(2):
                lhs = 1 - Fraction(a2, 2) - Fraction(6 * a7, 7)
                rhs = -Fraction(5 * (q + r), 14) + r
                if lhs == rhs:
                    solutions.append((q, r, a2, a7))

# At q<=3, r>=4 is already impossible in the unsimplified equation:
# rhs >= -5*(3+4)/14 + 4 = 3/2, while lhs <= 1.
assert Fraction(3, 2) > 1
assert solutions == [(1, 0, 1, 1)]
assert not any(r > 0 for _, r, _, _ in solutions)
print("T(2,7) direct orbifold-Euler solutions with q<=3:", solutions)
print("For q<=3 and r>=4, RHS >= 3/2 > max LHS 1.")
