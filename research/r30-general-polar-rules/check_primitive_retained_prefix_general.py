#!/usr/bin/env python3
"""Exact checker for the primitive canonical retained-prefix theorem.

The checker is self-contained. It constructs the literal rectangle and
low-jet rows, verifies the fixed-weight moment/divisibility certificate, and
replays the projective resultant and its leading coefficient on fresh
primitive parameter choices. It is a finite oracle for the stated formula;
the proof of the weighted Newton lemma is in the companion note.
"""
from __future__ import annotations

import sympy as sp


x, y, t, U = sp.symbols("x y t U")
sigma, X = sp.symbols("sigma X")


def monomials_and_rows(a: int, b: int, k: int, r: int):
    M, N = a * r, (k + b) * r
    monomials = [(i, j) for i in range(M + 1) for j in range(N + 1)]
    keys = sorted({
        (b * i - a * j + a * k * h, h)
        for i, j in monomials
        for h in range(j + 1)
        if b * i - a * j + a * k * h <= b
    })
    rows = sp.Matrix([
        [
            sp.binomial(j, h)
            if b * i - a * j + a * k * h == e
            else 0
            for i, j in monomials
        ]
        for e, h in keys
    ])
    return monomials, keys, rows


def coefficient_vector(poly, monomials):
    p = sp.Poly(sp.expand(poly), x, y)
    return sp.Matrix([
        p.coeff_monomial(x**i * y**j)
        for i, j in monomials
    ])


def sparse_base(a: int, b: int, k: int, r: int):
    return sp.expand((y**k * (x**a * y**b - 1))**r + x)


def dense_kernel_member(a: int, b: int, k: int, r: int):
    monomials, keys, rows = monomials_and_rows(a, b, k, r)
    basis = rows.nullspace()
    coefficients = [index % 7 + 1 for index in range(len(basis))]
    delta = sp.expand(sum(
        coefficient * sum(
            vector[pos] * x**i * y**j
            for pos, (i, j) in enumerate(monomials)
        )
        for coefficient, vector in zip(coefficients, basis)
    ))
    assert delta != 0
    assert rows * coefficient_vector(delta, monomials) == sp.zeros(rows.rows, 1)
    return sp.expand(sparse_base(a, b, k, r) + delta), delta, basis


def valuation(poly, variable):
    terms = sp.Poly(sp.expand(poly), variable).terms()
    assert terms
    return min(monomial[0] for monomial, _ in terms)


def primary_resultant(poly, D: int):
    phi = sp.expand(
        sigma**D * poly.subs(
            {x: X / sigma, y: 1 / sigma}, simultaneous=True
        )
    )
    F = sp.diff(phi, X)
    G = sp.expand(D * phi - sigma * sp.diff(phi, sigma) - X * F)
    return phi, F, G, sp.factor(sp.resultant(F, G, X))


def group_polynomial(vector, monomials, a: int, b: int, e: int):
    return sp.expand(sum(
        vector[pos] * U**i
        for pos, (i, j) in enumerate(monomials)
        if b * i - a * j == e
    ))


def weighted_kernel_certificate(a: int, b: int, k: int, r: int):
    """Check the all-parameter lattice inequalities used in the proof."""
    assert a > 0 and b > 0 and k > 0 and r >= 2
    assert sp.gcd(a, b) == 1
    M, N = a * r, (k + b) * r
    ak, E = a * k, a * k * r + b
    monomials, _, rows = monomials_and_rows(a, b, k, r)
    basis = rows.nullspace()
    weights = sorted({b * i - a * j for i, j in monomials})
    summary = {"weights": len(weights), "killed_weights": 0, "divisibility_checks": 0}

    for e in weights:
        line = [(i, j) for i, j in monomials if b * i - a * j == e]
        assert len(line) <= r + 1
        if e <= b:
            H = (b - e) // ak
            line_length = len(line)
            assert line_length >= 1
            # A nominal H can exceed every j on a short line, so the
            # corresponding high-h rows are identically absent.  The first
            # line_length rows already form a full-rank binomial Vandermonde
            # matrix; such a line is therefore zero before divisibility is
            # invoked.  Every surviving line has H < line_length-1 and hence
            # H <= max(j on the line), so all rows h=0,...,H really occur.
            if H >= line_length - 1:
                moment_matrix = sp.Matrix([
                    [sp.binomial(j, h) for i, j in line]
                    for h in range(line_length)
                ])
                assert moment_matrix.rank() == line_length
                summary["killed_weights"] += 1
                for vector in basis:
                    assert group_polynomial(vector, monomials, a, b, e) == 0
                continue

            m = H + 1
            assert m >= 1
            assert H <= max(j for _, j in line)
            moment_matrix = sp.Matrix([
                [sp.binomial(j, h) for i, j in line]
                for h in range(H + 1)
            ])
            if e <= b - ak * r:
                assert H >= r
                assert moment_matrix.rank() == len(line)
                summary["killed_weights"] += 1
                for vector in basis:
                    assert group_polynomial(vector, monomials, a, b, e) == 0
            else:
                assert m <= r
                assert (a * k * r + e) * r > E * (r - m)
                divisor = (U**a - 1)**m
                for vector in basis:
                    group = group_polynomial(vector, monomials, a, b, e)
                    assert sp.rem(group, divisor, U) == 0
                    summary["divisibility_checks"] += 1
        else:
            assert a * k * r + e > E

    return summary


def check_member(a: int, b: int, k: int, r: int):
    M, N, D = a * r, (k + b) * r, (a + k + b) * r
    P, delta, basis = dense_kernel_member(a, b, k, r)
    certificate = weighted_kernel_certificate(a, b, k, r)
    Pxy = sp.Poly(P, x, y)
    assert Pxy.degree(x) == M
    assert Pxy.degree(y) == N
    assert Pxy.coeff_monomial(x**M * y**N) == 1

    _, F, G, resultant = primary_resultant(P, D)
    got = valuation(resultant, sigma)
    expected = M * (D - k - 1) - b
    leading = sp.Poly(sp.expand(resultant), sigma).coeff_monomial(sigma**got)
    leading_expected = (
        (-1)**(M**2 - 1)
        * r**(M - 1)
        * M**a
        * b**(a * (r - 1))
        * k**(a - 1)
    )
    assert got == expected
    assert leading == leading_expected
    assert sp.Poly(F, X).degree() == M - 1
    assert sp.Poly(G, X).degree() == M
    # SymPy may return a nonzero constant content (the resultant is over Q);
    # only a nonconstant common X-factor would invalidate the polar check.
    assert sp.Poly(sp.gcd(F, G), X).degree() == 0
    return {
        "parameters": (a, b, k, r),
        "kernel_dimension": len(basis),
        "delta_terms": len(sp.Poly(delta, x, y).terms()),
        "primary_order": got,
        "leading_coefficient": leading,
        "certificate": certificate,
    }


def check_symbolic_small_cell():
    """An all-parameter six-dimensional cell, independent of dense samples."""
    a, b, k, r = 1, 1, 2, 2
    M, N, D = a * r, (k + b) * r, (a + k + b) * r
    monomials, _, rows = monomials_and_rows(a, b, k, r)
    basis = rows.nullspace()
    q = sp.symbols("q0:6")
    delta = sp.expand(sum(
        q[index] * sum(
            vector[pos] * x**i * y**j
            for pos, (i, j) in enumerate(monomials)
        )
        for index, vector in enumerate(basis)
    ))
    P = sp.expand(sparse_base(a, b, k, r) + delta)
    _, _, _, resultant = primary_resultant(P, D)
    poly = sp.Poly(sp.expand(resultant), sigma)
    assert min(monomial[0] for monomial, _ in poly.terms()) == 9
    assert sp.factor(poly.coeff_monomial(sigma**9)) == -4
    return {
        "kernel_dimension": len(basis),
        "primary_order": 9,
        "leading_coefficient": -4,
        "next_coefficient": sp.factor(poly.coeff_monomial(sigma**10)),
    }


def main():
    controls = (
        (1, 1, 1, 2),
        (1, 1, 2, 3),
        (2, 1, 2, 5),
        (3, 1, 2, 3),
        (1, 2, 2, 3),
    )
    results = [check_member(*case) for case in controls]
    print("PASS primitive canonical retained-prefix general formula")
    print("fresh controls:", results)
    print("symbolic six-parameter cell:", check_symbolic_small_cell())
    print("scope: primitive literal canonical kernel; source/Keller bridge OPEN")


if __name__ == "__main__":
    main()
