#!/usr/bin/env python3
"""Exact arithmetic replay for constant-tail absorption."""

from fractions import Fraction


def classify(delta: int, rho: int):
    # The preceding bound is 4*delta/3 < rho <= 2*delta.
    if not Fraction(4 * delta, 3) < rho or rho > 2 * delta:
        return "outside"
    if 3 * rho == 5 * delta:
        return "scalar-equality"
    if rho < Fraction(5 * delta, 3):
        return ("balance", 3 * rho)
    return "impossible"


# The three beta5,s14 possibilities from next-order quantization.
assert classify(4, 6) == ("balance", 18)
assert classify(4, 7) == "impossible"
assert classify(4, 8) == "impossible"

# Check the universal arithmetic partition in a range of delta values.
for delta in range(1, 40):
    for rho in range(1, 2 * delta + 1):
        kind = classify(delta, rho)
        if kind == "outside":
            continue
        if kind == "scalar-equality":
            assert 3 * rho == 5 * delta
        elif kind == "impossible":
            assert rho > Fraction(5 * delta, 3)
        else:
            assert kind[0] == "balance"
            assert kind[1] == 3 * rho
            assert rho < Fraction(5 * delta, 3)

print("constant-tail absorption: exact replay passed")
