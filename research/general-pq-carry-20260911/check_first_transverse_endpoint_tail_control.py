#!/usr/bin/env python3
"""Exact rational replay of the first transverse endpoint-tail control."""

from fractions import Fraction


def binomial(a, n):
    value = Fraction(1)
    for i in range(n):
        value *= a - i
    for i in range(1, n + 1):
        value /= i
    return value


terms = {
    -3: (0, Fraction(1), Fraction(-1)),
    1: (1, Fraction(1, 6), Fraction(-2, 3)),
    5: (2, Fraction(-5, 72), Fraction(-1, 3)),
    9: (3, Fraction(-1, 16), Fraction(0)),
}

for r, (n, expected_coefficient, e_power) in terms.items():
    assert 9 - r + 4 * n == 12
    assert binomial(Fraction(r, 6), n) == expected_coefficient
    assert n + Fraction(r, 3) - 2 * n == e_power


# U^n G^(r/3-2n) = w^(r-4n) E^(r/3-n), and every selected term has w^-3.
assert all(r - 4 * n == -3 for r, (n, _, _) in terms.items())

# E has degree six and is monic. Negative E-powers begin at the stated orders.
assert -3 + 6 * terms[-3][2] == -9
assert -3 + 6 * terms[1][2] == -7
assert -3 + 6 * terms[5][2] == -5
assert terms[9][2] == 0

# H^-1=w^-3+O(w^-5), while H^-2 starts at w^-6. Thus only the r=9 term
# contributes to the w^-3 coefficient of the first canonical row.
assert terms[9][1] == Fraction(-1, 16)

print("first transverse endpoint-tail control: exact replay passed")
