#!/usr/bin/env python3
"""Independent local checks for the W4 deep-tail modular oracle.

This is a harness audit, not a mathematical certificate.  It checks the
implemented recurrence against a separate generalized-binomial convolution
over Q, then replays the archived beta=3 truncation controls at two primes.
"""
from __future__ import annotations

from fractions import Fraction
import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parent
W4_PATH = ROOT / "tail_search_w4.py"


def load_w4():
    spec = importlib.util.spec_from_file_location("tail_search_w4", W4_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {W4_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def trunc_mul(left, right, limit):
    out = [Fraction(0) for _ in range(limit + 1)]
    for i, a in enumerate(left):
        if not a:
            continue
        for j, b in enumerate(right):
            if i + j > limit:
                break
            out[i + j] += a * b
    return out


def direct_binomial_series(coefficients, numerator, denominator, limit):
    """Compute (1+B)^e by generalized-binomial convolution, independently."""
    degree = len(coefficients) - 1
    base = [Fraction(0) for _ in range(limit + 1)]
    for j in range(1, min(degree, limit) + 1):
        base[j] = Fraction(coefficients[degree - j])
    result = [Fraction(0) for _ in range(limit + 1)]
    power = [Fraction(0) for _ in range(limit + 1)]
    power[0] = 1
    exponent = Fraction(numerator, denominator)
    binomial = Fraction(1)
    for order in range(limit + 1):
        for index in range(limit + 1):
            result[index] += binomial * power[index]
        if order == limit:
            break
        binomial *= (exponent - order) / (order + 1)
        power = trunc_mul(power, base, limit)
    return result


def mod_fraction(value, prime):
    return (value.numerator % prime) * pow(value.denominator, -1, prime) % prime


def check_series(w4):
    samples = (
        ([5, -2, 7, 1], -5, 6, 18),
        ([3, 0, 4, -1, 1], 1, 6, 20),
        ([-7, 2, 0, 9, 1], 4, 6, 16),
        ([11, -3, 5, 0, 2, 1], 9, 6, 14),
    )
    for coefficients, numerator, denominator, limit in samples:
        expected = direct_binomial_series(
            coefficients, numerator, denominator, limit
        )
        for prime in (1009, 10007):
            actual = w4.series(
                [value % prime for value in coefficients],
                numerator,
                denominator,
                limit,
                prime,
            )
            reduced = [mod_fraction(value, prime) for value in expected]
            assert actual == reduced, (coefficients, numerator, prime)


def check_control(w4):
    for c in (1, 2, 3, 5):
        record = w4.run_one(
            6,
            9,
            3,
            2,
            [0, c, 0, 1],
            [c, 0, 1],
            [0],
            "archived-control",
            (1009, 10007),
            16,
            34,
        )
        assert record["consistent_mod_prime"] is True
        assert record["consistent_deep_p1"] is False
        assert record["consistent_deep_p2"] is False
        assert record["model_agrees"] is False
        assert record["primes_agree"] is True


def main():
    w4 = load_w4()
    check_series(w4)
    check_control(w4)
    print("W4 oracle audit: PASS")
    print("independent rational recurrence: 4 cases x 2 primes")
    print("archived beta=3 controls: c=1,2,3,5; truncated-only survivors")


if __name__ == "__main__":
    main()
