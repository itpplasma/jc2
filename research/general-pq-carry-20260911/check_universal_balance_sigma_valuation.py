#!/usr/bin/env python3
"""Exact replay of the Sigma-transport valuation refinement."""

from math import gcd

import sympy as sp


w = sp.symbols("w")


def order_at(expr, root):
    u = sp.symbols("u")
    shifted = sp.cancel(expr.subs(w, u + root))
    numerator, denominator = sp.fraction(shifted)
    numerator_poly = sp.Poly(sp.expand(numerator), u)
    denominator_poly = sp.Poly(sp.expand(denominator), u)
    numerator_order = min(power[0] for power, coeff in numerator_poly.terms() if coeff)
    denominator_order = min(power[0] for power, coeff in denominator_poly.terms() if coeff)
    return numerator_order - denominator_order


def normalized_transport(D, T, S, delta, rho):
    return sp.cancel(
        D * S**4 / T
        * (
            (rho - delta) * sp.diff(D, w) / D
            + (3 * rho - 4 * delta) * sp.diff(T, w) / T
            + delta * sp.diff(S, w) / S
        )
    )


def main():
    delta, rho = 4, 5
    examples = (
        (w * (w - 1), w**3, -3, -2),
        (w**5 * (w - 1), w**3, 1, 2),
        (w**3 * (w - 1), w**3, 0, 0),
    )
    for D, T, expected_order, expected_c in examples:
        ratio = normalized_transport(D, T, 1, delta, rho)
        d_pi = order_at(D, 0)
        t_pi = order_at(T, 0)
        c_pi = (rho - delta) * d_pi + (3 * rho - 4 * delta) * t_pi
        assert c_pi == expected_c
        assert order_at(ratio, 0) == expected_order
        if c_pi != 0:
            assert expected_order == d_pi - t_pi - 1
        else:
            assert expected_order >= d_pi - t_pi

    # In the nonresonant divisible case, T*rad(T)=w^4 divides D.
    D = w**5 * (w - 1)
    T = w**3
    assert sp.rem(D, w**4, domain=sp.QQ) == 0

    pole_ratio = normalized_transport(w * (w - 1), T, 1, delta, rho)
    assert order_at(pole_ratio, 0) < 0
    regular_ratio = normalized_transport(D, T, 1, delta, rho)
    assert order_at(regular_ratio, 0) >= 0
    assert order_at(regular_ratio, 1) >= 0
    assert gcd(5, 3) == 1

    # The scalar coincidence gives the stronger equivalence G|K iff T|D.
    assert sp.rem(D, T, domain=sp.QQ) == 0
    assert order_at(regular_ratio, 0) >= 0

    # At a non-scalar resonant prime, T need not divide D. Use L=28a+1 so
    # gcd(L,28a)=1 and the source chart is primitive.
    a, L = 1, 29
    delta, rho = 28 * a, 36 * a
    T = w ** (8 * a)
    D = w ** (4 * a) * (1 + w**L)
    ratio = normalized_transport(D, T, 1, delta, rho)
    d_pi, t_pi = order_at(D, 0), order_at(T, 0)
    c_pi = (rho - delta) * d_pi + (3 * rho - 4 * delta) * t_pi
    assert c_pi == 0
    assert sp.rem(D, T, domain=sp.QQ) != 0
    assert order_at(ratio, 0) >= 0
    assert sp.degree(sp.together(ratio).as_numer_denom()[0], w) == L - 4 * a - 1

    print("Sigma-transport valuation refinement: exact replay passed")
    print("nonresonant orders: -3, 1; resonant order: 0")
    print("scalar coincidence: G|K iff T divides D; non-scalar resonance retained")


if __name__ == "__main__":
    main()
