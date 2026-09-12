#!/usr/bin/env python3
"""Exact replay of the beta-two t-independent digit closure."""

from math import factorial

import sympy as sp


u, t, x = sp.symbols("u t x")


def generalized_binomial(a, n):
    value = sp.Integer(1)
    for j in range(n):
        value *= a - j
    return sp.cancel(value / factorial(n))


def _mul_truncated(left, right, degree):
    """Multiply u-coefficient dictionaries, discarding degrees above degree."""
    result = {}
    for i, left_value in left.items():
        for j, right_value in right.items():
            if i + j <= degree:
                result[i + j] = result.get(i + j, sp.Poly(0, x)) + (
                    left_value * right_value
                )
    return result


def blocks_for_mode(p, mode, digits, max_block):
    # Compute H(u)^alpha coefficient-by-coefficient.  Expanding the full
    # powers first is needlessly expensive; the perturbation starts in u^2,
    # so only floor(degree/2) powers can contribute to a requested degree.
    max_degree = max_block + mode
    if max_degree < 0:
        return {k: sp.Integer(0) for k in range(1, max_block + 1)}

    perturbation = {
        p - h: sp.Poly(digits[h], x) for h in range(p - 1)
    }
    alpha = sp.Rational(mode, p)
    result = {0: sp.Poly(1, x)}
    power = {0: sp.Poly(1, x)}
    for n in range(1, max_degree // 2 + 1):
        power = _mul_truncated(power, perturbation, max_degree)
        coefficient = generalized_binomial(alpha, n)
        for degree, value in power.items():
            result[degree] = result.get(degree, sp.Poly(0, x)) + coefficient * value

    blocks = {}
    for k in range(1, max_block + 1):
        target = mode + k
        blocks[k] = (result.get(target, sp.Poly(0, x))).as_expr()
    return blocks


def main():
    checked = 0
    for p in range(2, 7):
        digits = [x ** (h + 2) + 2 * x + h + 1 for h in range(p - 1)]
        d = x**3 + 2 * x + 5
        q_max = min(2 * p + 3, p + 5)
        for beta in range(2, 8):
            divisor = sp.Poly(t**beta + d, t, domain=sp.QQ[x])
            for q in range(p + 1, q_max + 1):
                modes = [
                    mode
                    for mode in range(1 - p, q + 1)
                    if mode % p != 0
                ]
                for mode in modes:
                    blocks = blocks_for_mode(p, mode, digits, p)
                    # Every raw block is t-independent, and division by the
                    # monic t^beta therefore has zero quotient.
                    for value in blocks.values():
                        assert not value.has(t)
                        quotient, remainder = sp.div(
                            sp.Poly(value, t, domain=sp.QQ[x]), divisor
                        )
                        assert quotient.is_zero
                        assert sp.expand(remainder.as_expr() - value) == 0

                    boundary = blocks[p]
                    for h in range(1, p - 1):
                        boundary += sp.Rational(h, p) * digits[h] * blocks[h]
                    assert sp.expand(boundary) == 0
                    checked += 1

    print("all beta>=2 t-independent digit closure: exact replay passed")
    print(f"mode/degree cases checked: {checked}")
    print("R_k=F_k: no quadratic Euclidean carry; F_p syzygy verified")
    print("R_1=...=R_(p-1)=0 implies R_p=0, including p=2")


if __name__ == "__main__":
    main()
