#!/usr/bin/env python3
"""Exact bounded replay for q=3 collision lower-row obstruction.

Scope: literal packet-13/native opposite bands, collision faces [6] and
[4,2], and actual even scales m=2,4,6.  This does not construct a Keller
mate and does not identify a rectangle bound with the actual Q scale.
"""
from __future__ import annotations

from math import gcd

import sympy as sp


x, y, u, tau = sp.symbols("x y u tau")
b0, b1, b2 = sp.symbols("b0 b1 b2")
c0, c1, c2 = sp.symbols("c0 c1 c2")
d0 = sp.symbols("d0")


def packet_bands(a0):
    """Literal packet-13 P bands for a monic degree-six A0."""
    coefficients = [
        sp.Poly(sp.expand(a0), u).coeff_monomial(u**j)
        for j in range(6)
    ]
    a3, a4, a5 = coefficients[3], coefficients[4], coefficients[5]
    a1_band = b0 + b1 * u + b2 * u**2
    a2_band = (
        c0 + c1 * u + c2 * u**2
        - 2 * a4 * u**3
        - 2 * a5 * u**4
        - 2 * u**5
    )
    a3_band = d0 - b2 * u
    a4_band = (
        u**4 + a5 * u**3 + a4 * u**2
        - (c2 + a3) * u - (c1 + coefficients[2])
    )
    return [
        sp.expand(a0),
        sp.expand(a1_band),
        sp.expand(a2_band),
        sp.expand(a3_band),
        sp.expand(a4_band),
    ]


def collision_root(name):
    if name == "six":
        return u**3
    if name == "four_two":
        return u**2 * (u - 1)
    raise ValueError(name)


def row(p_bands, q_bands, m, n):
    """Coefficient C_n in J_(tau,u)=tau^(-2m-5)*sum C_n tau^n."""
    result = sp.S.Zero
    for i, a_i in enumerate(p_bands):
        j = n - i
        if 0 <= j < len(q_bands):
            h_j = q_bands[j]
            result += (
                (i - 4) * a_i * sp.diff(h_j, u)
                - (j - 2 * m) * sp.diff(a_i, u) * h_j
            )
    return sp.expand(result)


def proportional(left, right):
    if left == 0 or right == 0:
        return left == right
    ratio = sp.cancel(left / right)
    return ratio != 0 and not ratio.free_symbols


def coefficient_bands_from_shadow(p_bands, m):
    """Return H_0,...,H_{2m} from Q_shadow=P^(m/2)."""
    assert m % 2 == 0
    k = m // 2
    p_chart = sum(tau ** (i - 4) * p_bands[i] for i in range(5))
    q_scaled = sp.expand(p_chart**k * tau ** (2 * m))
    return [
        sp.expand(q_scaled.coeff(tau, j))
        for j in range(2 * m + 1)
    ]


def source_polynomial(p_bands):
    return sp.expand(sum(
        x ** (4 - i) * p_bands[i].subs(u, y)
        for i in range(5)
    ))


def check_recurrence_identity():
    """Direct differentiation independently checks the row formula."""
    s = u**3
    p_bands = packet_bands(s**2)
    m = 2
    h1, h2 = sp.symbols("h1 h2")
    q_bands = [s**m, h1, h2]
    p_chart = sum(tau ** (i - 4) * p_bands[i] for i in range(3))
    q_chart = sum(tau ** (j - 2 * m) * q_bands[j]
                  for j in range(3))
    direct = sp.expand(
        sp.diff(p_chart, tau) * sp.diff(q_chart, u)
        - sp.diff(p_chart, u) * sp.diff(q_chart, tau)
    )
    normalized = sp.expand(direct * tau ** (2 * m + 5))
    for n in range(3):
        assert sp.expand(
            normalized.coeff(tau, n) - row(p_bands[:3], q_bands, m, n)
        ) == 0


def check_explicit_first_two_rows():
    """The common-power shadow solves C_0,C_1,C_2 for both collision faces."""
    for name in ("six", "four_two"):
        s = collision_root(name)
        p_bands = packet_bands(sp.expand(s**2))
        for m in (2, 4, 6):
            q_bands = coefficient_bands_from_shadow(p_bands, m)
            assert row(p_bands, q_bands, m, 0) == 0
            assert row(p_bands, q_bands, m, 1) == 0
            assert row(p_bands, q_bands, m, 2) == 0

            h0, h1, h2 = q_bands[:3]
            a1_band, a2_band = p_bands[1:3]
            expected_h0 = s**m
            expected_h1 = sp.Rational(m, 2) * s**(m - 2) * a1_band
            expected_h2 = (
                sp.Rational(m, 2) * s**(m - 2) * a2_band
                + sp.Rational(m * (m - 2), 8)
                * s**(m - 4) * a1_band**2
            )
            assert sp.expand(h0 - expected_h0) == 0
            assert sp.expand(h1 - expected_h1) == 0
            assert sp.expand(h2 - expected_h2) == 0


def check_full_shadow_support_and_jacobian():
    """Q=P^(m/2) is native-supported but deliberately non-Keller."""
    controls = (
        ("six", 2,
         {b0: 1, b1: 0, b2: 0, c0: 0, c1: 0, c2: 0, d0: 1}),
        ("four_two", 4,
         {b0: 0, b1: 1, b2: 0, c0: 0, c1: 0, c2: 0, d0: 1}),
        ("four_two", 6,
         {b0: 0, b1: 0, b2: 1, c0: 0, c1: 0, c2: 0, d0: 1}),
    )
    for name, m, values in controls:
        s = collision_root(name)
        p_bands = [
            sp.expand(band.subs(values))
            for band in packet_bands(sp.expand(s**2))
        ]
        p_source = source_polynomial(p_bands)
        q_shadow = sp.expand(p_source ** (m // 2))
        q_poly = sp.Poly(q_shadow, x, y)
        assert q_poly.degree(x) <= 2 * m
        assert q_poly.degree(y) <= 3 * m
        assert q_poly.coeff_monomial(x ** (2 * m) * y ** (3 * m)) == 1
        jacobian = sp.expand(
            sp.diff(p_source, x) * sp.diff(q_shadow, y)
            - sp.diff(p_source, y) * sp.diff(q_shadow, x)
        )
        assert jacobian == 0

        q_bands = coefficient_bands_from_shadow(p_bands, m)
        for n in range(2 * m + 5):
            assert row(p_bands, q_bands, m, n) == 0
        assert values[d0] != -values[b1]


def check_degree_drop_and_parity():
    # An advertised box M does not force the actual scale m.  Embed an
    # actual m=2 shadow in the larger M=4 rectangle; the advertised NE
    # coefficient is zero.  This is a support control, not a Keller pair.
    s = collision_root("six")
    p_bands = [
        sp.expand(band.subs({
            b0: 0, b1: 0, b2: 0, c0: 0, c1: 0, c2: 0, d0: 1
        }))
        for band in packet_bands(sp.expand(s**2))
    ]
    p_source = source_polynomial(p_bands)
    q_actual = sp.expand(p_source)
    assert sp.Poly(q_actual, x, y).degree(x) <= 4
    assert sp.Poly(q_actual, x, y).degree(y) <= 6
    assert sp.Poly(q_actual, x, y).coeff_monomial(x**8 * y**12) == 0
    assert gcd(10, 5 * 2) == 10
    assert gcd(10, 5 * 4) == 10


def main():
    check_recurrence_identity()
    print("PASS exact opposite-chart recurrence C_n for n=0,1,2")
    check_explicit_first_two_rows()
    print("PASS collision [6]/[4,2] common-power bands solve C0,C1,C2 at m=2,4,6")
    check_full_shadow_support_and_jacobian()
    print("PASS native-supported Q=P^(m/2) shadows vanish in every opposite row")
    check_degree_drop_and_parity()
    print("PASS advertised-box degree drop and even-scale gcd boundary")
    print("scope: non-Keller shadow/lower rows only; no collision closure or source bridge")


if __name__ == "__main__":
    main()
