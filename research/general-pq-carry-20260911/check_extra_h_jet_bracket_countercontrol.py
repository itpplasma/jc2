#!/usr/bin/env python3
"""Exact replay of an extra-H-jet bracket countercontrol."""

import sympy as sp


y, w, gamma, m, delta = sp.symbols("y w gamma m delta")
T = w
W = w**6 + 4
G = W * T**5
r = W * T**2
q = gamma * W * T**3
n = gamma**2 * W * T**4 / 6


def reduce_gamma(expression):
    numerator, denominator = sp.together(expression).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.factor(remainder.as_expr() / denominator)


def main() -> None:
    H = G + gamma * y * W * T**2 / 4
    U = n + y * W * T
    Q = q + gamma**2 * y * W / 12 + y**2 * T**3 / 4 - gamma * y**3 / 16
    R = W * T**2 * (1 + gamma**2 * y**2 / 64)

    assert reduce_gamma(U**2 - H * Q - y**2 * R) == 0
    assert reduce_gamma(n**2 - G * q) == 0
    assert reduce_gamma(q**3 - 36 * G * r**2) == 0
    assert sp.resultant(G, r, w) == 0
    assert sp.rem(r, W**2, w) != 0
    assert sp.rem(G, W**2, w) != 0
    assert [sp.degree(v, w) for v in (G, n, q, r)] == [11, 10, 9, 8]

    rho = 2 * m
    bracket = (
        (m * y * sp.diff(U, y) - (2 * delta - rho) * U) * sp.diff(Q, w)
        - sp.diff(U, w)
        * (m * y * sp.diff(Q, y) - (3 * delta - 2 * rho) * Q)
        - 2
        * (
            (m * y * sp.diff(H, y) - delta * H) * sp.diff(R, w)
            - sp.diff(H, w)
            * (m * y * sp.diff(R, y) - (4 * delta - 3 * rho) * R)
        )
    )
    assert reduce_gamma(
        sp.Poly(sp.expand(bracket), y).coeff_monomial(y)
    ) == 0

    specialized = sp.expand(bracket.subs({m: 1, delta: 2}))
    second = reduce_gamma(
        sp.Poly(specialized, y).coeff_monomial(y**2)
    )
    expected = gamma**2 * W * (3 * w**12 + 2 * w**6 + 2) / 6
    assert reduce_gamma(second - expected) == 0
    assert second != 0

    print("extra-H-jet bracket countercontrol: exact replay passed")


if __name__ == "__main__":
    main()
