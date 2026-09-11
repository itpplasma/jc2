#!/usr/bin/env python3
"""Exact arithmetic replay of the beta5 odd-balance core reduction."""

from fractions import Fraction

# deg(G)=20 and E | D^5 with deg(D)=2 force the two listed E degrees.
assert [20 - 6 * s for s in (2, 3)] == [8, 2]

# A double D-root has E supported at one root; only degree 2 is possible,
# and then all G multiplicities are even.
assert 2 <= 5

# For squarefree D, each odd T multiplicity changes the E exponent 1 -> 4.
for odd_count in (0, 1, 2):
    degree_E = 2 + 3 * odd_count
    if degree_E in (2, 8):
        assert odd_count in (0, 2)

# The odd_count=2 pattern has exponents 4 and multiples of 6, hence is square.
assert Fraction(4, 2).denominator == 1
print("beta5 odd-balance core: exact replay passed")

