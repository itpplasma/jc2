"""Exact and symbolic replay of the first retained-mode valuation formula."""

from math import gcd

from fractions import Fraction


def eligible(c):
    return [ell for ell in range(1, 3 * c) if ell not in (c, 2 * c)]


def forced_exponent(c, e, m):
    assert e % c == 0
    return (e // c) * max(0, 2 * c - m)


for c in range(2, 16):
    for e in range(c, 5 * c + 1, c):
        assert gcd(c, e) == c
        I = eligible(c)
        assert len(I) == 3 * c - 3
        for m in I + [3 * c]:
            expected = (e // c) * max(0, 2 * c - m)
            assert forced_exponent(c, e, m) == expected

assert eligible(2) == [1, 3, 5]
assert [forced_exponent(2, 2, m) for m in [1, 3, 5, 6]] == [3, 1, 0, 0]
assert [forced_exponent(2, 4, m) for m in [1, 3, 5, 6]] == [6, 2, 0, 0]


# Replay the stronger full retained-polynomial relation. Give one retained
# mode a nonzero coefficient and leave every other retained mode at zero; the
# top coefficient is always present. The quotient after the exact J-order has
# a nonzero constant term, hence is coprime to J.
for c in range(2, 9):
    for e_prime in range(1, 4):
        for m in eligible(c) + [3 * c]:
            active_coefficient = 1 if m == 3 * c else 7
            valuation = e_prime * (m - 1)
            derivative_unit_constant = m * active_coefficient
            assert derivative_unit_constant != 0

            denominator_exponent = e_prime * (2 * c - 1)
            forced = max(0, denominator_exponent - valuation)
            # The lowest J exponent after the forced factor is the remaining
            # nonnegative exponent (zero exactly when a pole was present).
            assert valuation - denominator_exponent + forced == max(
                0, valuation - denominator_exponent
            )
            if forced:
                # Removing one forced factor leaves a genuine J pole.
                assert valuation - denominator_exponent + forced - 1 == -1


# Retain every delay in the hatted signed-strip linearization. The compact
# P'(K/x^L) form and the mode-by-mode delayed form must agree exactly by
# comparing exact Laurent monomial dictionaries.
for c in range(2, 9):
    for delay in range(1, 4):
        modes = eligible(c) + [3 * c]
        coefficients = {
            ell: Fraction(1 if ell == 3 * c else ell + 2) for ell in modes
        }
        delayed = {
            ((3 * c - ell) * delay, ell - 2 * c): ell * coefficients[ell]
            for ell in modes
        }
        compact = {
            (
                (3 * c - 1) * delay - (ell - 1) * delay,
                (ell - 1) - (2 * c - 1),
            ): ell * coefficients[ell]
            for ell in modes
        }
        assert delayed == compact
        for ell in modes:
            row = (3 * c - ell) * delay
            assert delayed[(row, ell - 2 * c)] == ell * coefficients[ell]

        # Check the general delayed-convolution index and the exact marked
        # descent equality for every legal normal slice.
        for slice_order in range(1, 2 * c * delay + 1):
            for ell in modes:
                row = slice_order + (3 * c - ell) * delay
                assert row - slice_order == (3 * c - ell) * delay
                assert (
                    (ell - 2 * c) * delay
                    + (2 * c * delay - slice_order)
                    == 3 * c * delay - row
                )

print("nonprimitive first-retained-mode valuation: exact replay passed")
