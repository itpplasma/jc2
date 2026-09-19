#!/usr/bin/env python3
"""Exact extension controls for the primitive retained-prefix candidate.

This checker builds the literal monomial rectangle and low-jet kernel rather
than importing a source parametrization.  It adds three primitive weights to
the earlier five controls and proves the complete six-parameter
(a,b,k,r)=(1,1,2,2) kernel cell has primary resultant order 9.  The broader
primitive-kernel statement and every source/Keller bridge remain open.
"""
from __future__ import annotations

import sympy as sp

from check_primitive_retained_prefix import (
    chart_low_terms,
    coefficient_vector,
    full_kernel_sample,
    jet_matrix,
    primary_resultant,
    sparse_base,
    valuation,
)


x, y = sp.symbols("x y")
sigma = sp.symbols("sigma")


def check_additional_controls():
    controls = (
        (1, 1, 2, 2),
        (2, 3, 2, 2),
        (1, 1, 3, 2),
    )
    results = []
    for a, b, k, r in controls:
        assert sp.gcd(a, b) == 1
        M, N, D = a * r, (k + b) * r, (a + k + b) * r
        P, delta, dimension, row_count = full_kernel_sample(a, b, k, r)
        monomials, _, rows = jet_matrix(a, b, k, r)
        assert rows * coefficient_vector(delta, monomials) == sp.zeros(rows.rows, 1)
        assert chart_low_terms(P, a, b, k, r) == [(0, r, b**r), (b, 0, 1)]
        Pxy = sp.Poly(P, x, y)
        assert Pxy.degree(x) == M
        assert Pxy.degree(y) == N
        assert Pxy.coeff_monomial(x**M * y**N) == 1
        _, F, G, resultant = primary_resultant(P, D)
        got = valuation(resultant, sigma)
        expected = M * (D - k - 1) - b
        assert got == expected
        assert sp.Poly(F, sp.symbols("X")).degree() == M - 1
        assert sp.Poly(G, sp.symbols("X")).degree() == M
        results.append((a, b, k, r, dimension, row_count, got, expected))
    return results


def check_symbolic_small_cell():
    """Uniformly replay the full six-parameter primitive (1,1,2,2) cell."""
    a, b, k, r = 1, 1, 2, 2
    M, N, D = a * r, (k + b) * r, (a + k + b) * r
    monomials, _, rows = jet_matrix(a, b, k, r)
    basis = rows.nullspace()
    assert len(basis) == 6
    q = sp.symbols("q0:6")
    delta = sp.expand(sum(
        coefficient * sum(
            vector[pos] * x**i * y**j
            for pos, (i, j) in enumerate(monomials)
        )
        for coefficient, vector in zip(q, basis)
    ))
    expected_delta = sp.expand(
        q[0] * (x * y - 1) + q[1] * x**2 + q[2] * (x**2 * y - x)
        + q[3] * (x**2 * y**2 - 1)
        + q[4] * (x**2 * y**3 - 2 * x * y**2 + y)
        + q[5] * (x**2 * y**4 - 2 * x * y**3 + y**2)
    )
    assert sp.expand(delta - expected_delta) == 0
    assert rows * coefficient_vector(delta, monomials) == sp.zeros(rows.rows, 1)

    P = sp.expand(sparse_base(a, b, k, r) + delta)
    assert chart_low_terms(P, a, b, k, r) == [(0, r, b**r), (b, 0, 1)]
    _, F, G, resultant = primary_resultant(P, D)
    poly = sp.Poly(sp.expand(resultant), sigma)
    assert min(monomial[0] for monomial, _ in poly.terms()) == 9
    assert sp.factor(poly.coeff_monomial(sigma**9)) == -4
    assert sp.factor(poly.coeff_monomial(sigma**10) + 8*q[1]) == 0
    assert sp.factor(poly.coeff_monomial(sigma**11) + 8*q[5]) == 0
    assert sp.Poly(F, sp.symbols("X")).degree() == M - 1
    assert sp.Poly(G, sp.symbols("X")).degree() == M
    return {
        "parameters": (a, b, k, r),
        "kernel_dimension": len(basis),
        "primary_order": 9,
        "leading_resultant_coefficient": -4,
        "next_coefficient": sp.factor(poly.coeff_monomial(sigma**10)),
    }


def main():
    print("PASS primitive retained-prefix extension controls")
    print("additional controls:", check_additional_controls())
    print("symbolic small cell:", check_symbolic_small_cell())
    print("symbolic coefficients: sigma^9=-4, sigma^10=-8*q1, sigma^11=-8*q5")
    print("broader primitive-kernel formula and source/Keller bridge: OPEN")


if __name__ == "__main__":
    main()
