#!/usr/bin/env python3
"""Exact weighted endpoint carrier discriminator.

This is a finite coefficient-chart replay, not a Keller-pair certificate.
It tests the p=3, q=5, beta=2 hatted endpoint with one fixed all-nonzero
Magnus mode vector.  The polynomial hatted jets are left arbitrary; only the
rows which can affect the x^8 scalar slope are extracted.
"""

from collections import defaultdict

import sympy as sp


XMAX = 8
UMAX = 16
MODES = {-2: 2, -1: 3, 1: 5, 2: 7, 4: 11, 5: 13}
x, u = sp.symbols("x u")


def laurent_mul(left, right):
    out = defaultdict(lambda: sp.Integer(0))
    for i, a in left.items():
        for j, b in right.items():
            if i + j <= UMAX:
                out[i + j] += a * b
    return {j: sp.expand(value) for j, value in out.items() if value != 0}


def coefficient_series(expression):
    """Return the x-series of a polynomial in x with Laurent-u coefficients."""
    out = {i: {} for i in range(1, XMAX + 1)}
    for term in sp.Add.make_args(sp.expand(expression)):
        powers = term.as_powers_dict()
        x_order = powers.get(x, 0)
        u_order = powers.get(u, 0)
        assert x_order.is_Integer and u_order.is_Integer
        x_order = int(x_order)
        u_order = int(u_order)
        assert 1 <= x_order <= XMAX
        assert 0 <= u_order <= UMAX
        coefficient = term / (x**x_order * u**u_order)
        out[x_order][u_order] = out[x_order].get(u_order, 0) + coefficient
    return {
        i: {j: sp.expand(value) for j, value in row.items() if value != 0}
        for i, row in out.items()
    }


def fractional_power_series(e_series, exponent):
    """Expand (1+E)^exponent in x, retaining Laurent-u order <= UMAX."""
    result = {0: {0: sp.Integer(1)}}
    for n in range(1, XMAX + 1):
        row = defaultdict(lambda: sp.Integer(0))
        for i in range(1, n + 1):
            scalar = sp.Rational(1, n) * ((exponent + 1) * i - n)
            product = laurent_mul(e_series[i], result[n - i])
            for u_order, value in product.items():
                row[u_order] += scalar * value
        result[n] = {
            j: sp.expand(value) for j, value in row.items() if value != 0
        }
    return result


def tail_coefficients(delta, c1, c0):
    """Return [x^i u^j] of the complete retained Magnus expression."""
    d_hat = u**-2 + delta
    a_hat = sp.expand(d_hat**3 + c1 * d_hat + c0)
    e_series = coefficient_series(sp.expand(u**6 * a_hat - 1))
    result = {
        (i, j): sp.Integer(0)
        for i in range(XMAX + 1)
        for j in range(1, 7)
    }
    for r, coefficient in MODES.items():
        powers = fractional_power_series(e_series, sp.Rational(r, 3))
        x_shift = 5 - r
        u_shift = -2 * r
        for x_order in range(x_shift, XMAX + 1):
            x_jet = x_order - x_shift
            for u_order in range(1, 7):
                e_order = u_order - u_shift
                if e_order in powers[x_jet]:
                    result[x_order, u_order] += (
                        coefficient * powers[x_jet][e_order]
                    )
    return {key: sp.expand(value) for key, value in result.items()}


def check_small_rows():
    e1 = sp.symbols("e1")
    rows = tail_coefficients(0, 0, e1 * x)
    assert sp.factor(rows[2, 2] - sp.Rational(65, 9) * e1**2) == 0

    b1, c1 = sp.symbols("b1 c1")
    rows = tail_coefficients(0, b1 * x, c1 * x / u)
    assert sp.factor(rows[3, 5] + sp.Rational(65, 81) * c1**3) == 0
    assert sp.factor(rows[3, 2].subs(c1, 0) + sp.Rational(65, 81) * b1**3) == 0

    a1, e2 = sp.symbols("a1 e2")
    rows = tail_coefficients(0, a1 * x / u, e2 * x**2)
    expected_42 = sp.Rational(65, 243) * (
        a1**4 - 9 * a1**2 * e2 + 27 * e2**2
    )
    expected_45 = -sp.Rational(13, 729) * a1 * (
        7 * a1**4 - 60 * a1**2 * e2 + 135 * e2**2
    )
    assert sp.factor(rows[4, 2] - expected_42) == 0
    assert sp.factor(rows[5, 5] - expected_45) == 0

    c2 = sp.symbols("c2")
    rows = tail_coefficients(0, 0, c2 * x**2 / u)
    assert sp.factor(rows[6, 5] + sp.Rational(65, 81) * c2**3) == 0


def check_endpoint_rows():
    d, a, b, c, e = sp.symbols("d a b c e")
    delta = d * x
    c1 = x**2 * (a / u + b)
    c0 = x**3 * (c / u + e)
    rows = tail_coefficients(delta, c1, c0)

    F = 65 * b**3 - 396 * b * e - 135 * b - 585 * e**2 - 378 * e - 243
    G0 = -44 * b**3 - 195 * b**2 * e - 63 * b**2
    G0 += 198 * e**2 + 135 * e + 162
    G = d * F + G0
    assert sp.factor(rows[6, 2] + F / 81) == 0
    assert sp.factor(rows[7, 4] - G / 81) == 0

    m11 = 65 * b**2 - 132 * e - 45
    m12 = -132 * b - 390 * e - 126
    m21 = 65 * b**2 * d - 44 * b**2 - 130 * b * e - 42 * b
    m21 += -132 * d * e - 45 * d
    m22 = -65 * b**2 - 132 * b * d - 390 * d * e - 126 * d
    m22 += 132 * e + 45
    assert sp.factor(rows[6, 1] + (m11 * a + m12 * c) / 27) == 0
    assert sp.factor(rows[7, 3] - (m21 * a + m22 * c) / 27) == 0

    determinant = sp.factor(m11 * m22 - m12 * m21)
    expected_determinant = (
        -4225 * b**4 - 5808 * b**3 - 17160 * b**2 * e
        - 5238 * b**2 - 50700 * b * e**2 - 32760 * b * e
        - 5292 * b - 17424 * e**2 - 11880 * e - 2025
    )
    assert sp.expand(determinant - expected_determinant) == 0
    assert sp.groebner([F, G0, determinant], b, e).polys == [
        sp.Poly(1, b, e, domain=sp.ZZ)
    ]

    h_a = (
        260 * b**3 - 585 * b**2 * d**2 + 792 * b**2 * d
        + 2340 * b * d * e + 756 * b * d - 792 * b * e - 270 * b
        + 1188 * d**2 * e + 405 * d**2 - 585 * e**2 - 378 * e - 243
    )
    h_c = (
        1170 * b**2 * d - 396 * b**2 + 1188 * b * d**2
        - 1170 * b * e - 378 * b + 3510 * d**2 * e + 1134 * d**2
        - 2376 * d * e - 810 * d
    )
    assert sp.factor(rows[8, 5] - (a * h_a + c * h_c) / 243) == 0

    y = sp.symbols("y")
    first = 1 - 9 * y + 27 * y**2
    second = 7 - 60 * y + 135 * y**2
    assert sp.resultant(first, second, y) == 1701


def main():
    check_small_rows()
    check_endpoint_rows()
    print("beta2 weighted endpoint carrier discriminator: exact replay passed")
    print("mode vector:", MODES)
    print("pre-scalar rows: u^1,...,u^4; scalar boundary: x^8 u^5,u^6")
    print("result: x^8 u^5 vanishes on every replayed complex jet stratum")


if __name__ == "__main__":
    main()
