#!/usr/bin/env python3
"""Exact arithmetic replay of the beta5 a=9 shared-root closure."""

from fractions import Fraction

for M in range(1, 4):
    q1_coefficient = Fraction(44 * M + 6, 3)
    l_coefficient = Fraction(-48 * M - 2, 3)
    assert q1_coefficient != 0
    assert l_coefficient != 0
    if M >= 2:
        assert 3 * M + 1 < 4 * M
        assert 3 * M + 1 < 6 * M

# A cubic supported on at most two roots has a repeated support root.
for first_multiplicity in range(4):
    second_multiplicity = 3 - first_multiplicity
    if first_multiplicity and second_multiplicity:
        assert max(first_multiplicity, second_multiplicity) >= 2
    else:
        assert max(first_multiplicity, second_multiplicity) == 3

print("beta5 a=9 closure: exact replay passed")
