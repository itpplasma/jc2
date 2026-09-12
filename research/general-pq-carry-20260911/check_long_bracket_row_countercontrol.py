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


def general_bracket(H, V, S, delta, rho):
    U = H * V
    Q = H * V**2 - x**2 * S
    R = H * S
    return sp.expand(
        (x * sp.diff(U, x) - (2 * delta - rho) * U) * sp.diff(Q, z)
        - sp.diff(U, z) * (x * sp.diff(Q, x) - (3 * delta - 2 * rho) * Q)
        - 2
        * (
            (x * sp.diff(H, x) - delta * H) * sp.diff(R, z)
            - sp.diff(H, z) * (x * sp.diff(R, x) - (4 * delta - 3 * rho) * R)
        )
    )


def main() -> None:
    # Independent fresh-jet replay for the common-factor leading data.  The
    # h coefficient cancels, while the v/s terms have the displayed exact
    # diagonal operators for several unrelated parameter choices.
    h = sp.Function("h")(z)
    v = sp.Function("v")(z)
    s = sp.Function("s")(z)
    for delta, rho, k in ((3, 2, 3), (3, 2, 4), (5, 2, 7), (4, 3, 6)):
        Hk = z + h * x**k
        Vk = gamma**2 * z / 6 + v * x**k
        Sk = z**3 + s * x**k
        row = reduce_gamma(
            sp.Poly(general_bracket(Hk, Vk, Sk, delta, rho), x)
            .coeff_monomial(x**k)
        )
        expected = (
            -gamma * z**3 * (delta * z * sp.diff(v, z)
                              + (k + 3 * rho - delta) * v)
            + 2 * z * (delta * z * sp.diff(s, z)
                        + (k + 3 * rho - 3 * delta) * s)
        )
        assert reduce_gamma(row - expected) == 0
        assert sp.diff(row, h) == 0

    # The k=3 constant S mode is an exact null direction in the full chart,
    # not merely a zero of one truncated coefficient.
    arbitrary_s = sp.Function("arbitrary_s")(x, z)
    H0 = z + gamma * x / 6
    V0 = gamma**2 * z / 6 + x
    assert reduce_gamma(
        general_bracket(H0, V0, arbitrary_s + sp.Symbol("c") * x**3, 3, 2)
        - general_bracket(H0, V0, arbitrary_s, 3, 2)
    ) == 0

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
    print("fresh-jet operator: exact common-factor replay passed")
    print("exact resonance: (delta,rho,k)=(3,2,3), constant S mode")


if __name__ == "__main__":
    main()
