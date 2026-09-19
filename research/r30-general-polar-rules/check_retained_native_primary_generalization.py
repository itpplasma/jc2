#!/usr/bin/env python3
"""Exact replay of the retained-native primary-order falsifier.

The checker defines the canonical full low-jet native-band kernel, verifies an
exact (a,b,k,r)=(2,2,2,2) member with lambda=1, computes its projective polar
resultant, and replays primitive-weight controls.  It makes no source bridge,
Keller, or JC2 claim.
"""
from __future__ import annotations

import random
import sympy as sp


x, y, t, w = sp.symbols("x y t w")
sigma, X, Y = sp.symbols("sigma X Y")


def jet_matrix(a: int, b: int, k: int, r: int):
    """Return monomial list and the exact rows of the truncated toric jet map."""
    M, N = a * r, (k + b) * r
    monomials = [(i, j) for i in range(M + 1) for j in range(N + 1)]
    keys = sorted({
        (b * i - a * j + a * k * h, h)
        for i, j in monomials
        for h in range(j + 1)
        if b * i - a * j + a * k * h <= b
    })
    rows = []
    for e, hh in keys:
        rows.append([
            sp.binomial(j, hh)
            if b * i - a * j + a * k * hh == e
            else 0
            for i, j in monomials
        ])
    return monomials, keys, sp.Matrix(rows)


def sparse_base(a: int, b: int, k: int, r: int):
    return sp.expand((y**k * (x**a * y**b - 1))**r + x)


def coefficient_vector(poly, monomials):
    p = sp.Poly(sp.expand(poly), x, y)
    return sp.Matrix([p.coeff_monomial(x**i * y**j) for i, j in monomials])


def primary_resultant(poly, D):
    phi = sp.expand(
        sigma**D * poly.subs(
            {x: X / sigma, y: 1 / sigma}, simultaneous=True
        )
    )
    F = sp.diff(phi, X)
    G = sp.expand(D * phi - sigma * sp.diff(phi, sigma) - X * F)
    return phi, F, G, sp.factor(sp.resultant(F, G, X))


def valuation(poly, variable):
    terms = sp.Poly(sp.expand(poly), variable).terms()
    assert terms
    return min(monomial[0] for monomial, _ in terms)


def kernel_sample(a: int, b: int, k: int, r: int, trial: int):
    monomials, _, rows = jet_matrix(a, b, k, r)
    basis = rows.nullspace()
    base = sparse_base(a, b, k, r)
    poly = base
    for index, vector in enumerate(basis):
        coefficient = ((index + 2 * trial) % 5) - 2
        poly += coefficient * sum(
            vector[pos] * x**i * y**j
            for pos, (i, j) in enumerate(monomials)
        )
    return sp.expand(poly), len(basis)


def main():
    # Exact counterexample in the complete canonical low-jet kernel.
    a = b = k = r = 2
    M, N, D = a * r, (k + b) * r, (a + k + b) * r
    monomials, keys, rows = jet_matrix(a, b, k, r)
    assert (M, N, D) == (4, 8, 12)
    assert rows.rank() == 22
    assert len(rows.nullspace()) == 23

    base = sparse_base(a, b, k, r)
    delta = sp.expand((x * y - 1) * (x * y**2 - y - 1))
    P = sp.expand(base + delta)
    assert rows * coefficient_vector(delta, monomials) == sp.zeros(rows.rows, 1)
    assert sp.Poly(P, x, y).coeff_monomial(x**4 * y**8) == 1
    assert sp.Poly(P, x, y).degree(x) == 4
    assert sp.Poly(P, x, y).degree(y) == 8
    assert sp.Poly(P, x, y).total_degree() == 12

    chart = sp.expand(
        P.subs({x: t**2, y: t**-2 + t**2 * w}, simultaneous=True)
    )
    assert sp.expand(chart.coeff(t, 0) - 4 * w**2) == 0
    assert sp.expand(chart.coeff(t, 2) - 1) == 0
    assert all(
        sp.expand(chart.coeff(t, e)) == (4 * w**2 if e == 0 else 1 if e == 2 else 0)
        for e in range(-16, 3)
    )

    phi, F, G, resultant = primary_resultant(P, D)
    expected_phi = (
        (X**2 - sigma**4)**2 + X * sigma**11
        + sigma**7 * (X - sigma**2) * (X - sigma**2 - sigma**3)
    )
    assert sp.expand(phi - expected_phi) == 0
    assert sp.Poly(F, X).degree() == 3
    assert sp.Poly(G, X).degree() == 4
    assert sp.Poly(F, X).LC() == 4
    assert sp.Poly(G, X).LC() == 8
    expected_resultant = 16 * sigma**32 * (
        32 * sigma**12 - 77 * sigma**11 + 4 * sigma**10
        + 65 * sigma**9 + 24 * sigma**8 - 72 * sigma**7
        - 28 * sigma**6 + 208 * sigma**5 - 256 * sigma**4
        - 128 * sigma**3 - 64 * sigma**2 - 256
    )
    assert sp.expand(resultant - expected_resultant) == 0
    assert valuation(resultant, sigma) == 32
    assert sp.Poly(resultant, sigma).coeff_monomial(sigma**32) == -4096

    # lambda is the t^b coefficient in the retained-prefix chart.
    assert sp.expand(chart.coeff(t, 2)) == 1
    assert sp.factor(sp.gcd(sp.diff(P, x), sp.diff(P, y))) == 1
    phi_h = sp.expand(sum(
        coefficient * X**i * Y**j * sigma**(D - i - j)
        for (i, j), coefficient in sp.Poly(P, x, y).terms()
    ))
    assert sp.factor(sp.gcd(sp.diff(phi_h, X), sp.diff(phi_h, Y))) == 1

    predicted = M * (D - k - 1) - b
    assert predicted == 34
    assert valuation(resultant, sigma) != predicted

    # Primitive controls: exact kernel samples, not a universal proof.
    controls = ((2, 1, 2, 2), (2, 1, 2, 3), (2, 1, 2, 4),
                (3, 2, 2, 2), (2, 9, 10, 2))
    control_results = []
    for aa, bb, kk, rr in controls:
        sample, dimension = kernel_sample(aa, bb, kk, rr, trial=0)
        MM, NN, DD = aa * rr, (kk + bb) * rr, (aa + kk + bb) * rr
        _, FF, GG, RR = primary_resultant(sample, DD)
        got = valuation(RR, sigma)
        expected = MM * (DD - kk - 1) - bb
        assert got == expected
        assert sp.Poly(FF, X).degree() == MM - 1
        assert sp.Poly(GG, X).degree() == MM
        control_results.append((aa, bb, kk, rr, dimension, got))

    # The sparse lambda=0 boundary is a common-component control.
    H = y**2 * (x**2 * y**2 - 1)
    assert sp.factor(sp.gcd(sp.diff(H**2, x), sp.diff(H**2, y))) != 1

    print("PASS exact retained-native nonprimitive falsifier")
    print("counterexample parameters: (a,b,k,r)=(2,2,2,2), lambda=1")
    print("counterexample primary order: 32")
    print("proposed M*(D-k-1)-b: 34")
    print("primitive kernel controls (a,b,k,r,dim,order):", control_results)
    print("primitive all-parameter theorem and source/Keller bridge: OPEN")


if __name__ == "__main__":
    main()
