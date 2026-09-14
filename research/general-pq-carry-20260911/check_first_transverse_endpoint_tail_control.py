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


for beta in range(3, 13):
    terms = {
        0: (6 - 3 * beta, Fraction(2 - beta, 1)),
        1: (7 - 2 * beta, Fraction(4 - 2 * beta, 3)),
        2: (8 - beta, Fraction(2 - beta, 3)),
        3: (9, Fraction(0)),
    }

    for n, (r, e_power) in terms.items():
        assert 9 - r + n * (beta + 1) == 3 * (beta + 1)
        coefficient = binomial(Fraction(r, 6), n)
        assert Fraction(r, 3) - n == e_power

        w_power = r - 4 * n
        leading_power = w_power + 3 * (beta - 1) * e_power
        if n == 3:
            assert w_power == -3
            assert e_power == 0
            assert coefficient == Fraction(-1, 16)
        elif coefficient != 0:
            assert leading_power < -beta

    # w^(-3)=w^(beta-3)H^(-1) modulo terms below the first H-row.
    assert 0 <= beta - 3 < beta

print("first transverse endpoint-tail control: exact replay passed")
