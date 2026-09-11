#!/usr/bin/env python3
"""Exact rational replay of the a=6 local next-bracket coefficient."""

from fractions import Fraction

for multiplicity in range(1, 21):
    coefficient = -Fraction(5) * multiplicity - Fraction(20, 3) * multiplicity
    assert coefficient == -Fraction(35, 3) * multiplicity
    assert coefficient != 0

print("beta5 a=6 root-support coefficient: exact replay passed")
