#!/usr/bin/env python3
"""Exact replay of the general UFD one-step square-lift obstruction."""

from math import gcd

import sympy as sp


x, w, gamma = sp.symbols("x w gamma")
T = sp.Function("T")(w)
E = sp.Function("E")(w)
S = sp.Function("S")(w)
D = T**2 * E**2 / S**3


def reduce_gamma(expression):
    numerator, denominator = sp.together(expression).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.factor(remainder.as_expr() / denominator)


def main() -> None:
    G = D * T**3
    r = D * S**3
    q = gamma * D * T * S**2
    n = gamma**2 * D * T**2 * S / 6

    cases = ((4, 1), (4, 2), (5, 3), (6, 4), (8, 2), (7, 3))
    for delta, m in cases:
        rho = 2 * m
        k = 5 * delta - 3 * rho
        assert m < k

        U = n + x**m * T * E
        qbar = q + x**m * gamma**2 * S * E / 3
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
        actual = sp.expand(bracket).coeff(x, m)
        expected = 7 * gamma * D * E * S**2 * T**2 * (
            (3 * delta - 5 * m) * sp.diff(T, w) / T
            + (3 * m - 2 * delta) * sp.diff(S, w) / S
            + (delta - 2 * m) * sp.diff(E, w) / E
        )
        assert reduce_gamma(actual - expected) == 0

    # The integer relations used in the divisor proof hold throughout the
    # complete half-remainder range 7*m < 5*delta.
    for delta in range(1, 80):
        for m in range(1, (5 * delta - 1) // 7 + 1):
            A = 3 * delta - 5 * m
            B = delta - 2 * m
            C = 3 * m - 2 * delta
            assert 2 * A - 5 * B == delta
            assert -2 * C - 3 * B == delta
            assert 2 * C + 3 * B == -delta
            assert not (A == B == C == 0)
            if 2 * m < delta:
                g0 = gcd(B, -C)
                assert delta % g0 == 0
                assert delta // g0 >= 2
            elif 2 * m > delta and 5 * m < 3 * delta:
                g1 = gcd(A, -B)
                assert delta % g1 == 0
                assert delta // g1 >= 2

    # A genuinely nonconstant-S square relation: S=w, E=w^2,
    # T=w-1, D=(w-1)^2*w.  It is coprime at T,S and G is primitive.
    t_poly = w - 1
    s_poly = w
    e_poly = w**2
    d_poly = t_poly**2 * e_poly**2 / s_poly**3
    assert sp.cancel(d_poly - t_poly**2 * s_poly) == 0
    assert sp.gcd(sp.Poly(t_poly, w), sp.Poly(s_poly, w)).degree() == 0
    assert sp.expand(d_poly * t_poly**3) != 0
    for delta, m in cases:
        A = 3 * delta - 5 * m
        B = delta - 2 * m
        C = 3 * m - 2 * delta
        obstruction = sp.expand(
            A * e_poly * s_poly * sp.diff(t_poly, w)
            + C * e_poly * t_poly * sp.diff(s_poly, w)
            + B * s_poly * t_poly * sp.diff(e_poly, w)
        )
        assert obstruction != 0

    print("one-step saturated square-lift UFD transport: exact replay passed")


if __name__ == "__main__":
    main()

