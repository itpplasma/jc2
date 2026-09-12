#!/usr/bin/env python3
"""Exact replay of a deep common-factor bracket countercontrol."""

import sympy as sp


x, w, gamma = sp.symbols("x w gamma")


def reduce_gamma(expression):
    numerator, denominator = sp.together(sp.expand(expression)).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.cancel(remainder.as_expr() / denominator)


def bracket(U, Q, H, R):
    return sp.expand(
        (x * sp.diff(U, x) - 4 * U) * sp.diff(Q, w)
        - sp.diff(U, w) * (x * sp.diff(Q, x) - 5 * Q)
        - 2
        * (
            (x * sp.diff(H, x) - 3 * H) * sp.diff(R, w)
            - sp.diff(H, w) * (x * sp.diff(R, x) - 6 * R)
        )
    )


def main() -> None:
    H = w + gamma * x / 6
    V = gamma**2 * w / 6 + (w + 1) * x
    s = {
        0: w**3,
        1: gamma * (w**3 + w**2) / 2,
        2: gamma**2 * (w**3 / 48 + w**2 / 6 + w / 12),
        3: -4 * w**3 / 3 - 5 * w**2 / 8 + w / 2,
        4: -3 * gamma * w**3 / 16 - gamma * w**2 / 2 - 3 * gamma * w / 16,
        5: (
            11 * gamma**2 * w**3 / 96
            + gamma**2 * w**2 / 32
            - gamma**2 * w / 24
            - gamma**2 / 96
        ),
        6: 37 * w**3 / 32 + 15 * w**2 / 8 + 9 * w / 16,
        7: (
            -11 * gamma * w**3 / 32
            - gamma * w**2 / 192
            + 5 * gamma * w / 32
            + gamma / 32
        ),
        8: -17 * gamma**2 * w**3 / 96 - 7 * gamma**2 * w**2 / 32 - 65 * gamma**2 * w / 1152,
        9: 51 * w**3 / 64 - 17 * w**2 / 32 - 21 * w / 32 - sp.Rational(19, 192),
        10: 935 * gamma * w**3 / 1024 + 187 * gamma * w**2 / 192 + 91 * gamma * w / 384,
    }
    S = sum(sj * x**j for j, sj in s.items())
    U = sp.expand(H * V)
    R = sp.expand(H * S)
    Q = sp.expand(H * V**2 - x**2 * S)

    assert reduce_gamma(U**2 - H * Q - x**2 * R) == 0
    assert [sp.degree(value, w) for value in (H, U, Q, R)] == [1, 2, 3, 4]
    assert [sp.degree(value, x) for value in (H, U, Q, R)] == [1, 2, 12, 11]

    B = bracket(U, Q, H, R)
    rows = {
        j: reduce_gamma(sp.Poly(B, x).coeff_monomial(x**j))
        for j in range(11)
    }
    assert all(rows[j] == 0 for j in range(10))
    assert rows[10] == gamma / 72
    assert sp.Poly(rows[10], w).coeff_monomial(1) == gamma / 72

    v10 = sp.Function("v10")(w)
    fresh_s10 = sp.Function("fresh_s10")(w)
    fresh_V = V + v10 * x**10
    fresh_S = S + fresh_s10 * x**10
    fresh_U = sp.expand(H * fresh_V)
    fresh_Q = sp.expand(H * fresh_V**2 - x**2 * fresh_S)
    fresh_R = sp.expand(H * fresh_S)
    fresh_row = reduce_gamma(
        sp.Poly(
            bracket(fresh_U, fresh_Q, H, fresh_R),
            x,
        ).coeff_monomial(x**10)
    )
    expected_change = (
        -3 * gamma * w**4 * sp.diff(v10, w)
        - 13 * gamma * w**3 * v10
        + 6 * w**2 * sp.diff(fresh_s10, w)
        + 14 * w * fresh_s10
    )
    assert reduce_gamma(fresh_row - gamma / 72 - expected_change) == 0

    # Polynomial fresh jets cannot change the constant coefficient.
    v10p = sp.Poly(sum(sp.symbols("v0:4")[i] * w**i for i in range(4)), w).as_expr()
    fresh_s10p = sp.Poly(sum(sp.symbols("s0:4")[i] * w**i for i in range(4)), w).as_expr()
    changed = sp.expand(
        expected_change.subs(
            {
                v10: v10p,
                sp.diff(v10, w): sp.diff(v10p, w),
                fresh_s10: fresh_s10p,
                sp.diff(fresh_s10, w): sp.diff(fresh_s10p, w),
            }
        )
    )
    assert sp.Poly(changed, w).coeff_monomial(1) == 0

    print("deep common-factor bracket countercontrol: exact replay passed")
    print("vanishing rows: x^0 through x^9")
    print("first unavoidable constant: gamma/72")


if __name__ == "__main__":
    main()
