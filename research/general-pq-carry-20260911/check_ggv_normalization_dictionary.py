#!/usr/bin/env python3
"""Independent exact arithmetic checks for the GGV/repository dictionary."""

from math import gcd
from sympy import Poly, symbols, expand

x, y, lam, c = symbols("x y lam c", nonzero=True)


def check_degree_dictionary() -> None:
    # Exhaust a finite range only as a replay of the proved gcd identity.
    for alpha in range(1, 9):
        for beta in range(alpha + 1, 12):
            if gcd(alpha, beta) != 1:
                continue
            for p in range(2, 33):
                for q in range(2, 33):
                    d = gcd(p, q)
                    m, n = p // d, q // d
                    N, M = (alpha + beta) * p, (alpha + beta) * q
                    assert gcd(m, n) == 1
                    assert gcd(N, M) == (alpha + beta) * d
                    assert (alpha * d, beta * d) == (
                        alpha * p // m,
                        beta * p // m,
                    )


def check_b16_shape() -> None:
    # GGV R0=x(x*y^4-lam)^3.  Its mth power has rightmost x exponent
    # 4m and coefficient y^(12m), up to the external scalar lambda_P.
    for m in range(2, 9):
        R0m = Poly(expand((x * (x * y**4 - lam) ** 3) ** m), x)
        assert R0m.degree() == 4 * m
        assert R0m.nth(4 * m) == y ** (12 * m)
        assert Poly(R0m.as_expr(), x, y).total_degree() == 16 * m

        p = 4 * m
        assert y ** (12 * m) == y ** (3 * p)


def check_translation() -> None:
    # A y-translation moves roots but preserves their multiplicities.
    A = (y - 1) ** 2 * (y + 2) ** 6
    translated = expand(A.subs(y, y + c))
    expected = expand((y - (1 - c)) ** 2 * (y - (-2 - c)) ** 6)
    assert expand(translated - expected) == 0

    # A source shear y -> y+x does not preserve the literal [x^p]
    # coefficient, even in a toy term x^p A(y).
    p = 4
    toy = x**p * (y**3 + y + 1) + x ** (p - 1) * y
    sheared = Poly(expand(toy.subs(y, y + x)), x)
    assert Poly(toy, x).nth(p) == y**3 + y + 1
    assert sheared.nth(p) == y**3 + y + 2
    assert sheared.degree() == p + 3


if __name__ == "__main__":
    check_degree_dictionary()
    check_b16_shape()
    check_translation()
    print("PASS: degree dictionary, B=16 right coefficient, translation, shear obstruction")
