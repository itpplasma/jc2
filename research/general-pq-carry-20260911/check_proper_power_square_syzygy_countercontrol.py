#!/usr/bin/env python3
"""Exact replay of the proper-power square-only countercontrol."""

import sympy as sp


x, w, gamma, c = sp.symbols("x w gamma c")
W = sp.Function("W")(w)


def reduce_gamma(expression):
    numerator, denominator = sp.together(expression).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.factor(remainder.as_expr() / denominator)


def main() -> None:
    H = W
    R = W**4
    n = gamma**2 * W**2 / 6
    q = gamma * W**3
    s = W**2 + c * W
    q1 = gamma**2 * (W**3 + c * W**2) / 3
    q2 = 2 * c * W**2 + c**2 * W

    # The identity is polynomial in Y=x^m.  Replay the symbolic Y-form,
    # then substitute several exact positive depths below.
    Y = sp.symbols("Y")
    U_y = n + Y * s
    Q_y = q + Y * q1 + Y**2 * q2
    assert reduce_gamma(U_y**2 - H * Q_y - Y**2 * R) == 0
    assert sp.factor(s - W**2) == c * W
    assert sp.factor(s**2 - W * q2 - R) == 0

    delta = 2
    rho = 2
    bracket_y = (
        (Y * sp.diff(U_y, Y) - (2 * delta - rho) * U_y)
        * sp.diff(Q_y, w)
        - sp.diff(U_y, w)
        * (Y * sp.diff(Q_y, Y) - (3 * delta - 2 * rho) * Q_y)
        - 2
        * (
            (-delta * H) * sp.diff(R, w)
            - sp.diff(H, w) * (-(4 * delta - 3 * rho) * R)
        )
    )
    assert reduce_gamma(
        sp.Poly(sp.expand(bracket_y), Y).coeff_monomial(Y)
        + gamma * W**3 * (5 * c + 7 * W) * sp.diff(W, w)
    ) == 0

    # Replacing Y by x^m changes x*d/dx into m*Y*d/dY.  The same exact
    # computation therefore applies at every m>=1 with delta=rho=2m.
    for m in range(1, 7):
        U = U_y.subs(Y, x**m)
        Q = Q_y.subs(Y, x**m)
        assert reduce_gamma(U**2 - H * Q - x ** (2 * m) * R) == 0

        bracket = (
            (x * sp.diff(U, x) - 2 * m * U) * sp.diff(Q, w)
            - sp.diff(U, w) * (x * sp.diff(Q, x) - 2 * m * Q)
            - 2
            * (
                (-2 * m * H) * sp.diff(R, w)
                - sp.diff(H, w) * (-2 * m * R)
            )
        )
        first_row = sp.Poly(sp.expand(bracket), x).coeff_monomial(x**m)
        assert reduce_gamma(
            first_row + gamma * m * W**3 * (5 * c + 7 * W) * sp.diff(W, w)
        ) == 0

    # A concrete nonconstant W makes the zero-resultant and nonvanishing
    # claims ordinary polynomial assertions rather than formal ones.
    W0 = w**2 + w + 1
    assert sp.resultant(W0, W0**4, w) == 0
    assert sp.Poly(W0**3 * (5 + 7 * W0), w).is_zero is False

    print("proper-power square-syzygy countercontrol: exact replay passed")


if __name__ == "__main__":
    main()
