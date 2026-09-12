#!/usr/bin/env python3
"""Exact finite-depth replay of a long common-factor bracket control."""

import sympy as sp


x, z, gamma = sp.symbols("x z gamma")
DEPTH = 60


def reduce_gamma(expression):
    numerator, denominator = sp.together(sp.expand(expression)).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.cancel(remainder.as_expr() / denominator)


def bracket(S):
    H = z + gamma * x / 6
    V = gamma**2 * z / 6 + x
    U = H * V
    R = H * S
    Q = H * V**2 - x**2 * S
    return sp.expand(
        (x * sp.diff(U, x) - 4 * U) * sp.diff(Q, z)
        - sp.diff(U, z) * (x * sp.diff(Q, x) - 5 * Q)
        - 2
        * (
            (x * sp.diff(H, x) - 3 * H) * sp.diff(R, z)
            - sp.diff(H, z) * (x * sp.diff(R, x) - 6 * R)
        )
    )


def main() -> None:
    S = sp.expand(
        z**3
        + gamma * z**2 * x / 2
        - gamma**2 * z * (3 * z**2 - 4) * x**2 / 48
        - sp.Rational(9, 8) * z**2 * x**3
    )

    # Check the exact coefficient operator independently at the first
    # recursive step, using a symbolic fresh function.
    fresh = sp.Function("fresh")(z)
    H = z + gamma * x / 6
    V = gamma**2 * z / 6 + x
    U = H * V
    R = H * (S + fresh * x**4)
    Q = H * V**2 - x**2 * (S + fresh * x**4)
    first_fresh = sp.expand(
        (x * sp.diff(U, x) - 4 * U) * sp.diff(Q, z)
        - sp.diff(U, z) * (x * sp.diff(Q, x) - 5 * Q)
        - 2
        * (
            (x * sp.diff(H, x) - 3 * H) * sp.diff(R, z)
            - sp.diff(H, z) * (x * sp.diff(R, x) - 6 * R)
        )
    )
    fresh_row = reduce_gamma(sp.Poly(first_fresh, x).coeff_monomial(x**4))
    base_row = reduce_gamma(sp.Poly(bracket(S), x).coeff_monomial(x**4))
    assert reduce_gamma(
        fresh_row
        - base_row
        - 2 * z * (3 * z * sp.diff(fresh, z) + fresh)
    ) == 0

    for k in range(4, DEPTH + 1):
        forcing = reduce_gamma(sp.Poly(bracket(S), x).coeff_monomial(x**k))
        polynomial = sp.Poly(forcing, z)
        assert polynomial.degree() >= 1
        s_k = sp.Integer(0)
        for j in range(polynomial.degree() + 1):
            coefficient = reduce_gamma(polynomial.coeff_monomial(z**j))
            if coefficient == 0:
                continue
            assert j >= 1
            d = j - 1
            denominator = 2 * (3 * d + k - 3)
            assert denominator != 0
            s_k -= coefficient * z**d / denominator
        S = sp.expand(S + reduce_gamma(s_k) * x**k)

    final = sp.Poly(bracket(S), x)
    rows = [reduce_gamma(final.coeff_monomial(x**k)) for k in range(DEPTH + 1)]
    assert all(row == 0 for row in rows)
    assert max(sp.degree(coefficient, z) for coefficient in sp.Poly(S, x).all_coeffs()) <= 3

    print("long bracket-row countercontrol: exact replay passed")
    print(f"vanishing bracket rows: x^0 through x^{DEPTH}")
    print("coefficient degree bound: 3")


if __name__ == "__main__":
    main()
