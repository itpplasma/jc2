#!/usr/bin/env python3
"""Exact replay of the one-step saturated square-lift bracket formula."""

import sympy as sp


x, w, gamma = sp.symbols("x w gamma")
T = sp.Function("T")(w)
E = sp.Function("E")(w)


def reduce_gamma(expression):
    numerator, denominator = sp.together(expression).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.factor(remainder.as_expr() / denominator)


def coefficient_of(expression, power):
    return sp.expand(expression).coeff(x, power)


def main() -> None:
    G = T**5 * E**2
    r = T**2 * E**2
    q = gamma * T**3 * E**2
    n = gamma**2 * T**4 * E**2 / 6

    cases = ((4, 1), (4, 2), (5, 3), (6, 4), (8, 2), (7, 3))
    for delta, m in cases:
        rho = 2 * m
        k = 5 * delta - 3 * rho
        assert m < k

        U = n + x**m * T * E
        qbar = q + x**m * gamma**2 * E / 3
        square = U**2 - G * qbar - x**(2 * m) * r
        assert reduce_gamma(square) == 0

        bracket = (
            (x * sp.diff(U, x) - (2 * delta - rho) * U)
            * sp.diff(qbar, w)
            - sp.diff(U, w)
            * (x * sp.diff(qbar, x) - (3 * delta - 2 * rho) * qbar)
            - 2 * (
                (x * sp.diff(G, x) - delta * G) * sp.diff(r, w)
                - sp.diff(G, w)
                * (x * sp.diff(r, x) - (4 * delta - 3 * rho) * r)
            )
        )
        actual = coefficient_of(bracket, m)
        A = 7 * (3 * delta - 5 * m)
        B0 = 7 * (delta - 2 * m)
        expected = gamma * T**3 * E**2 * (
            A * E * sp.diff(T, w) + B0 * T * sp.diff(E, w)
        )
        assert reduce_gamma(actual - expected) == 0
        assert 2 * A - 5 * B0 == 7 * delta

    # The coprime nonconstant test pair makes the logarithmic obstruction
    # visible as an actual nonzero polynomial for every listed case.
    t_poly = w**2 - 1
    e_poly = w**3 + 2
    assert sp.gcd(sp.Poly(t_poly, w), sp.Poly(e_poly, w)).degree() == 0
    for delta, m in cases:
        A = 7 * (3 * delta - 5 * m)
        B0 = 7 * (delta - 2 * m)
        expression = sp.expand(
            t_poly**3 * e_poly**2
            * (A * e_poly * sp.diff(t_poly, w)
               + B0 * t_poly * sp.diff(e_poly, w))
        )
        assert expression != 0

    print("one-step saturated square-lift bracket: exact replay passed")


if __name__ == "__main__":
    main()
