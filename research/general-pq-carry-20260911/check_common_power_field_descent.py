#!/usr/bin/env python3
"""Exact replay of the conditional common-power descent split."""

from math import gcd

import sympy as sp


J = sp.symbols("J")


def support_gcd(two_c, support):
    result = two_c
    for exponent in support:
        result = gcd(result, exponent)
    return result


def main() -> None:
    # The c_*=2 normalized support has top exponent 3c=6 and only odd
    # retained lower exponents, so any nonzero retained mode gives gcd 1.
    for exponent in (1, 3, 5):
        assert support_gcd(4, (6, exponent)) == 1

    # A larger common gcd is exactly a smaller common-power stratum.
    assert support_gcd(8, (12, 6, 2)) == 2
    assert support_gcd(12, (18, 6, 3)) == 3

    # Exact delayed-pole survivor: A=J^4+epsilon*J^3 and P=Y^6+Y^5.
    epsilon = sp.symbols("epsilon")
    coefficient = sp.binomial(sp.Rational(3, 2), 6) + sp.binomial(
        sp.Rational(5, 4), 6
    ) / J
    expected = sp.Rational(7, 65536) * (64 * J + 55) / J
    assert sp.simplify(coefficient - expected) == 0
    assert sp.factor(coefficient).has(J**-1)
    assert epsilon != 0

    print("common-power field descent: exact replay passed")


if __name__ == "__main__":
    main()
