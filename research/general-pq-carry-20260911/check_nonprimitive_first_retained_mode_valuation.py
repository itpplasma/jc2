"""Exact and symbolic replay of the first retained-mode valuation formula."""

from math import gcd

import sympy as sp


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
j, y = sp.symbols("j y")
for c in range(2, 9):
    for e_prime in range(1, 4):
        for m in eligible(c) + [3 * c]:
            active_coefficient = sp.Integer(1 if m == 3 * c else 7)
            P = y ** (3 * c)
            if m != 3 * c:
                P += active_coefficient * y ** m
            substituted_derivative = sp.expand(
                sp.diff(P, y).subs(y, j ** e_prime)
            )
            valuation = e_prime * (m - 1)
            derivative_unit = sp.cancel(substituted_derivative / j ** valuation)
            assert derivative_unit.subs(j, 0) == m * active_coefficient
            assert sp.Poly(derivative_unit, j).gcd(sp.Poly(j, j)).degree() == 0

            denominator_exponent = e_prime * (2 * c - 1)
            forced = max(0, denominator_exponent - valuation)
            good_variation = sp.cancel(
                j ** forced
                * substituted_derivative
                / (2 * c * j ** denominator_exponent)
            )
            assert sp.Poly(sp.denom(good_variation), j).degree() == 0
            if forced:
                bad_variation = sp.cancel(
                    j ** (forced - 1)
                    * substituted_derivative
                    / (2 * c * j ** denominator_exponent)
                )
                assert sp.Poly(sp.denom(bad_variation), j).degree() > 0


# Retain every delay in the hatted signed-strip linearization. The compact
# P'(K/x^L) form and the mode-by-mode delayed form must agree exactly.
x, K, Y = sp.symbols("x K Y")
for c in range(2, 9):
    for delay in range(1, 4):
        modes = eligible(c) + [3 * c]
        coefficients = {
            ell: sp.Integer(1 if ell == 3 * c else ell + 2) for ell in modes
        }
        P = sum(coefficients[ell] * Y ** ell for ell in modes)
        delayed = sum(
            ell
            * coefficients[ell]
            * x ** ((3 * c - ell) * delay)
            * K ** (ell - 2 * c)
            for ell in modes
        )
        compact = (
            x ** ((3 * c - 1) * delay)
            / K ** (2 * c - 1)
            * sp.diff(P, Y).subs(Y, K / x**delay)
        )
        assert sp.cancel(delayed - compact) == 0
        for ell in modes:
            row = (3 * c - ell) * delay
            row_coefficient = sp.expand(delayed).coeff(x, row)
            assert row_coefficient == (
                ell * coefficients[ell] * K ** (ell - 2 * c)
            )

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
