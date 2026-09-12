#!/usr/bin/env python3
"""Exact replay of the source/Rees-compatible higher-band control."""

import sympy as sp


w, x, gamma = sp.symbols("w x gamma")


def reduce_gamma(expression):
    numerator, denominator = sp.together(sp.expand(expression)).as_numer_denom()
    remainder = sp.Poly(sp.expand(numerator), gamma).rem(
        sp.Poly(gamma**3 - 36, gamma)
    )
    return sp.cancel(remainder.as_expr() / denominator)


def leading_row(n, q, G, r, delta, rho):
    return sp.expand(
        (rho - 2 * delta) * n * sp.diff(q, w)
        + (3 * delta - 2 * rho) * sp.diff(n, w) * q
        + 2 * delta * G * sp.diff(r, w)
        - 2 * (4 * delta - 3 * rho) * sp.diff(G, w) * r
    )


def intermediate_row(n, q, u, v, order, delta, rho):
    left_shift = 2 * delta - rho
    right_shift = 3 * delta - 2 * rho
    return sp.expand(
        (order - left_shift) * u * sp.diff(q, w)
        - left_shift * n * sp.diff(v, w)
        - (order - right_shift) * sp.diff(n, w) * v
        + right_shift * q * sp.diff(u, w)
    )


def source_invariant(expression):
    z, t, zeta = sp.symbols("z t zeta")
    chart = sp.expand(expression.subs({x: z**5, w: z * t}))
    transformed = sp.expand(chart.subs({z: zeta * z, t: zeta**4 * t}))
    difference = sp.Poly(sp.expand(transformed - chart), zeta)
    return difference.rem(sp.Poly(zeta**5 - 1, zeta)).as_expr() == 0


def main():
    cases = 0
    for M in range(1, 9):
        cases += 1
        delta = 4 * M
        m = M + 1
        rho = 2 * m
        T = w ** (2 * M) + 1
        E = w ** (5 * M - 1) * (w + 1)
        G = sp.expand(T**5 * E**2)
        r = sp.expand(T**2 * E**2)
        q = sp.expand(gamma * T**3 * E**2)
        n = sp.expand(gamma**2 * T**4 * E**2 / 6)
        u = sp.expand(T * E)
        v = sp.expand(gamma**2 * E / 3)

        assert [sp.degree(value, w) for value in (G, n, q, r)] == [
            20 * M,
            18 * M,
            16 * M,
            14 * M,
        ]
        assert sp.gcd(sp.Poly(T, w), sp.Poly(E, w)).degree() == 0
        min_G_degree = min(term[0][0] for term in sp.Poly(G, w).terms())
        assert min_G_degree >= 4 * M
        assert sp.Poly(r, w).coeff_monomial(w ** (10 * M - 2)) != 0
        assert reduce_gamma(n**2 - G * q) == 0
        assert reduce_gamma(leading_row(n, q, G, r, delta, rho)) == 0

        actual = reduce_gamma(
            intermediate_row(n, q, u, v, m, delta, rho)
        )
        expected = 7 * gamma * T**3 * E**2 * (
            (3 * delta - 5 * m) * E * sp.diff(T, w)
            + (delta - 2 * m) * T * sp.diff(E, w)
        )
        assert reduce_gamma(actual - expected) == 0
        assert actual != 0

        for value in (G, n, q, r, u, v):
            assert source_invariant(value)

        min_r_degree = min(term[0][0] for term in sp.Poly(r, w).terms())
        # The marked remainder scaling is x^(3*rho)=x^(6*m), not x^(6*M).
        assert 3 * rho == 6 * m
        assert -16 * M + 6 * m + min_r_degree == 4
        assert 5 * delta - 3 * rho > m

    assert cases == 8
    print("higher-band source/Rees countercontrol: exact replay passed (8 cases)")
    print("source chart: x=z^5, w=z*t; marked Rees minimum x-power: 4")
    print("leading row: zero; first intermediate row: nonzero before scalar depth")


if __name__ == "__main__":
    main()
