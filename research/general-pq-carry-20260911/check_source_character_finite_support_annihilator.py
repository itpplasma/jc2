#!/usr/bin/env python3
"""Exact mode replay for the source-character Euler annihilator."""

import sympy as sp


z = sp.symbols("z")


def euler_annihilate(poly, alpha, beta, j):
    delta = beta - alpha
    result = poly
    for r in range(j + 1):
        result = sp.expand(
            delta * (z / delta) * sp.diff(result, z)
            + (delta * j - beta * r) * result
        )
    return sp.expand(result)


def main() -> None:
    charts = ((1, 2), (1, 3), (2, 5), (3, 5), (5, 7))
    for alpha, beta in charts:
        delta = beta - alpha
        assert sp.gcd(alpha, beta) == 1
        for j in range(2, min(9, beta + 3)):
            exponents = [beta * r - delta * j for r in range(j + 1)]
            coefficients = sp.symbols(f"c0:{j + 1}")
            u = sum(coefficients[r] * z**exponents[r] for r in range(j + 1))
            assert euler_annihilate(u, alpha, beta, j) == 0

            # Every mode has the required source character and hatted degree.
            for r, exponent in enumerate(exponents):
                assert (exponent - alpha * j) % beta == 0
                assert exponent + delta * j == beta * r

            off_support = next(
                e for e in range(min(exponents) - 2, max(exponents) + 3)
                if e not in exponents
            )
            off_mode = z**off_support
            residual = euler_annihilate(off_mode, alpha, beta, j)
            assert residual != 0

    # Preserve the concrete beta-two identity used by the moving-root replay.
    alpha, beta, j = 1, 2, 2
    assert [beta * r - (beta - alpha) * j for r in range(j + 1)] == [-2, 0, 2]
    assert euler_annihilate(z**-2 + z**2, alpha, beta, j) == 0
    assert euler_annihilate(z, alpha, beta, j) != 0

    print("source-character finite-support annihilator: exact replay passed")


if __name__ == "__main__":
    main()
