#!/usr/bin/env python3
"""Exact index/coefficient replay for primitive lambda removal."""

from fractions import Fraction


for d in range(1, 25):
    p, q = 2 * d, 3 * d
    contributors = []
    for r in range(q + 1):
        difference = Fraction(r, p) - Fraction(1, 2)
        if difference.denominator == 1 and difference >= 0:
            contributors.append((r, int(difference)))
    assert contributors == [(d, 0), (3 * d, 1)]

lam = Fraction(17, 11)
c = Fraction(2, 3) * lam
assert lam - Fraction(3, 2) * c == 0
print("primitive lambda target translation: exact replay passed")
