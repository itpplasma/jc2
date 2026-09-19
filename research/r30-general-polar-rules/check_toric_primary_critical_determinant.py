#!/usr/bin/env python3
"""Exact bounded replay of the sparse toric primary/critical formulas.

This is an algebraic reference checker for the theorem in note 09.  It does
not test the open source-to-normal-form bridge or claim a general native
support theorem.
"""
from __future__ import annotations

import sympy as sp


s, X, y, x = sp.symbols("s X y x")


def valuation(poly, variable):
    terms = sp.Poly(sp.expand(poly), variable).terms()
    assert terms
    return min(monomial[0] for monomial, _ in terms)


def toric_case(a: int, b: int, k: int, r: int):
    assert a > 0 and b > 0 and k > 0 and r >= 2
    M = a * r
    N = (k + b) * r
    D = M + N
    L = a + b

    U = X**a - s**L
    Phi = U**r + X * s ** (D - 1)
    F = sp.diff(Phi, X)
    G = sp.expand(D * Phi - s * sp.diff(Phi, s) - X * sp.diff(Phi, X))
    assert sp.factor(
        G - r * U ** (r - 1) * ((k + b) * X**a - k * s**L)
    ) == 0

    primary = sp.resultant(F, G, X)
    assert valuation(primary, s) == M * (D - k - 1) - b
    assert sp.Poly(F, X).degree() == M - 1
    assert sp.Poly(F, X).LC() == M

    Q = y**b - s**a
    Psi = y ** (k * r) * Q**r + s ** (M - 1)
    F_opposite = sp.diff(Psi, y)
    G_opposite = sp.expand(M * Psi - s * sp.diff(Psi, s))
    assert sp.factor(
        F_opposite
        - r * y ** (k * r - 1) * Q ** (r - 1)
        * ((k + b) * y**b - k * s**a)
    ) == 0
    assert sp.factor(
        G_opposite - (M * y ** (k * r + b) * Q ** (r - 1) + s ** (M - 1))
    ) == 0
    opposite = sp.resultant(F_opposite, G_opposite, y)
    assert valuation(opposite, s) == (M - 1) * (N - 1)

    # Original sparse seed: exact derivative factorization and torus lattice.
    H = y**k * (x**a * y**b - 1)
    P = H**r + x
    Px = sp.diff(P, x)
    Py = sp.diff(P, y)
    assert sp.factor(
        Px - (1 + M * x ** (a - 1) * y ** (k + b) * H ** (r - 1))
    ) == 0
    Jxy = (k + b) * x**a * y**b - k
    assert sp.factor(Py - r * y ** (k - 1) * H ** (r - 1) * Jxy) == 0

    exponent_matrix = sp.Matrix(((a, b), (a - 1, k * r + b)))
    determinant = int(exponent_matrix.det())
    assert determinant == a * k * r + b
    row_reduced_matrix = sp.Matrix(((a, b), (-1, k * r)))
    assert row_reduced_matrix.det() == determinant

    # The residual arithmetic is the projective conservation identity used
    # in note 00; the geometric boundary interpretation remains conditional.
    assert (
        (D - 1) ** 2
        - (M * (D - k - 1) - b)
        - N * (N - 1)
        - (M - 1) * (N - 1)
        == determinant
    )
    return M * (D - k - 1) - b, determinant


cases = (
    (1, 1, 2, 2),
    (2, 1, 2, 2),
    (2, 1, 2, 3),
    (2, 1, 3, 2),
    (2, 2, 2, 2),
    (3, 1, 2, 2),
    (2, 9, 10, 2),
)
results = [(*case, *toric_case(*case)) for case in cases]

# Direct binomial resultant checks count the nonzero x-roots with
# multiplicity.  Powers of x are the elimination artifact at x=0 and are
# removed before reading the torus count.
for a, b, k, r in ((1, 1, 2, 2), (2, 1, 2, 2), (2, 2, 2, 2)):
    M = a * r
    first = (k + b) * x**a * y**b - k
    second = 1 + M * (-sp.Rational(b, k + b)) ** (r - 1) * x ** (a - 1) * y ** (k * r + b)
    resultant = sp.Poly(sp.expand(sp.resultant(first, second, y)), x)
    while resultant.eval(0) == 0:
        resultant = sp.Poly(sp.cancel(resultant.as_expr() / x), x)
    assert resultant.degree() == a * k * r + b

print("PASS R30 sparse toric primary/critical determinant theorem")
print("case results (a,b,k,r,I_primary,N_crit):", results)
print("scope: positive sparse seed and displayed normalized charts only")
