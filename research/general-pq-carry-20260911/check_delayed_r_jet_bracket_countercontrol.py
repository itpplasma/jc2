#!/usr/bin/env python3
"""Exact replay of a delayed-remainder bracket countercontrol."""

import sympy as sp


y, w, gamma, m, c = sp.symbols("y w gamma m c")
W = sp.Function("W")(w)


def reduce_gamma(expression):
    numerator, denominator = sp.together(expression).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.factor(remainder.as_expr() / denominator)


def main() -> None:
    H = W
    r0 = W**7
    q = gamma * W**5
    n = gamma**2 * W**3 / 6
    u1 = W**2 + c * W
    r1 = gamma * (c * W**5 + W**6) / 2

    U = n + y * u1
    R = r0 + y * r1
    Q = sp.cancel((U**2 - y**2 * R) / H)

    assert sp.denom(Q) == 1
    assert reduce_gamma(n**2 - H * q) == 0
    assert reduce_gamma(U**2 - H * Q - y**2 * R) == 0

    rho = 2 * m
    delta = 2 * m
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

    second = reduce_gamma(
        sp.Poly(sp.expand(bracket), y).coeff_monomial(y**2)
    )
    expected = -gamma**2 * m * (
        3 * c**2 + 8 * c * W - 6 * W**5 + 5 * W**2
    ) * W**3 * sp.diff(W, w) / 3
    assert reduce_gamma(second - expected) == 0

    W0 = w
    assert sp.resultant(W0, W0**7, w) == 0
    assert sp.rem(W0**7, W0**8, w) != 0
    concrete_expected = -gamma**2 * m * (
        3 * c**2 + 8 * c * W0 - 6 * W0**5 + 5 * W0**2
    ) * W0**3 / 3
    assert sp.Poly(concrete_expected, w).is_zero is False

    print("delayed-R-jet bracket countercontrol: exact replay passed")


if __name__ == "__main__":
    main()
