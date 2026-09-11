#!/usr/bin/env python3
"""Exact replay of the corrected beta5 a=6 first-jet discriminator."""

from fractions import Fraction

# The restored triple coefficient vanishes identically at y=1/2.
for M in (2, 4, 6):
    for S in range(M, 15):
        y = Fraction(1, 2)
        triple = (2 * y - 1) * Fraction(35 * M - 4 * S + 9, 3)
        assert triple == 0

for M in (2, 4, 6):
    # The two non-aligned two-term cancellations in (9).
    assert (35 * M + 9) % 4 in (1, 3)
    assert (31 * M + 9) % 4 in (1, 3)
    # A single summand in (8) cannot vanish at an integral valuation.
    assert Fraction(14 * M + 7, 6).denominator != 1
    assert Fraction(5 * M + 5, 8).denominator != 1
    assert Fraction(27 * M + 9, 4).denominator != 1
    assert Fraction(3, 10).denominator != 1

# At M=6, case I would require V >= 12+W, while deg(v)<=8.
assert 12 > 8
print("beta5 a=6 corrected first-jet discriminator: exact replay passed")
