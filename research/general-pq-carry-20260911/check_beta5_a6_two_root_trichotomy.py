#!/usr/bin/env python3
"""Exact integer replay of the beta5 a=6 two-root trichotomy."""

from math import gcd
from fractions import Fraction

rows = []
for M in range(7):
    A = 3 * M + 1
    if A >= 4 and A <= 19 and gcd(A, 20) == 1:
        rows.append((A, 20 - A, -Fraction(A, 20 - A)))

assert rows == [
    (7, 13, -Fraction(7, 13)),
    (13, 7, -Fraction(13, 7)),
    (19, 1, -Fraction(19, 1)),
]
print("beta5 a=6 two-root trichotomy: exact replay passed")
