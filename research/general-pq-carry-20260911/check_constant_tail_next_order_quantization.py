#!/usr/bin/env python3
"""Exact arithmetic replay for constant-tail next-order quantization."""

from fractions import Fraction


def allowed_pairs(delta: int):
    out = []
    for rho in range(1, 2 * delta + 1):
        if not Fraction(4 * delta, 3) < rho:
            continue
        if Fraction(3 * rho, 1) == Fraction(5 * delta, 1):
            out.append((rho, "b>=5delta"))
        elif Fraction(3 * rho, 1) < Fraction(5 * delta, 1):
            assert Fraction(3 * rho, 1) > Fraction(4 * delta, 1)
            out.append((rho, 3 * rho))
        else:
            assert Fraction(3 * rho, 1) > Fraction(5 * delta, 1)
            out.append((rho, 5 * delta))
    return out


# The square equation and the constant-tail theorem leave rho in this range.
assert allowed_pairs(4) == [(6, 18), (7, 20), (8, 20)]

# Check the three arithmetic regimes for several deltas, including equality
# resonance when 3 divides 5*delta.
for delta in range(1, 25):
    for rho, b in allowed_pairs(delta):
        assert rho > Fraction(4 * delta, 3)
        assert rho <= 2 * delta
        if b == "b>=5delta":
            assert 3 * rho == 5 * delta
        elif rho < Fraction(5 * delta, 3):
            assert b == 3 * rho
        else:
            assert rho > Fraction(5 * delta, 3)
            assert b == 5 * delta

print("constant-tail next-order quantization: exact replay passed")
