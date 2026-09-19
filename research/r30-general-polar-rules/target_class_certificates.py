#!/usr/bin/env python3
"""Exact target-specific certificates for a polynomial matrix of full column rank.

This module does not assert a JC2 source theorem. Source completeness is a
separate dependency on the native-mate-pencil AUTHOR proof. Parameters are
handled generically over QQ(parameters); zero loci must be checked separately.
"""
from __future__ import annotations
from itertools import combinations
from math import comb
from typing import Any, Sequence
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def _is_zero(values) -> bool:
    return all(sp.cancel(v) == 0 for v in values)


def target_certificate(matrix: sp.MatrixBase, target: sp.MatrixBase,
                       z: sp.Symbol, parameters: Sequence[sp.Symbol] = ()) -> dict[str, Any]:
    """Return Ann([target]), a dual certificate or a minimal clearing witness.

    Ann=(0): rational incompatibility and an exact polynomial left row.
    Ann=(1): target already in the polynomial image.
    Otherwise: nonzero torsion with minimal monic annihilator and polynomial
    image witness. Polynomiality is in z, over QQ(parameters).
    """
    A, e = sp.Matrix(matrix), sp.Matrix(target)
    if A.cols < 1 or A.rows < A.cols or e.shape != (A.rows, 1):
        raise ValueError("Require m>=n>=1 and a single target column")
    if any(sp.sympify(v).has(sp.Float) for v in list(A)+list(e)):
        raise ValueError("Exact coefficients required")
    F = sp.QQ.frac_field(*parameters) if parameters else sp.QQ
    for v in list(A)+list(e):
        sp.Poly(v, z, domain=F)  # reject a hidden z-denominator
    K = sp.QQ.frac_field(*parameters, z)
    D = DomainMatrix.from_Matrix(A).convert_to(K)
    _, cpiv = D.rref()
    if len(cpiv) != A.cols:
        raise ValueError("Full-column-rank hypothesis fails; no classification")
    R, piv = DomainMatrix.from_Matrix(A.row_join(e)).convert_to(K).rref()
    n = A.cols
    if n in piv:
        rows = DomainMatrix.from_Matrix(A.T).convert_to(K).nullspace().to_Matrix()
        for k in range(rows.rows):
            row = rows.row(k)
            pairing = sp.cancel((row*e)[0])
            if pairing != 0:
                h = sp.Poly(1, z, domain=F)
                for v in row:
                    h = sp.lcm(h, sp.Poly(sp.denom(sp.cancel(v)), z, domain=F)).monic()
                ell = row.applyfunc(lambda v: sp.cancel(h.as_expr()*v))
                for v in ell:
                    sp.Poly(v, z, domain=F)
                assert _is_zero(ell*A)
                pairing = sp.cancel((ell*e)[0])
                assert pairing != 0
                return {"status": "FREE_OBSTRUCTION", "annihilator": sp.Integer(0),
                        "dual": ell, "pairing": pairing, "rank": n}
        raise AssertionError("No dual certificate for an inconsistent system")
    rr = R.to_Matrix()
    a = sp.Matrix([sp.cancel(rr[i, n]) for i in range(n)])
    assert _is_zero(A*a-e)
    h = sp.Poly(1, z, domain=F)
    for v in a:
        h = sp.lcm(h, sp.Poly(sp.denom(v), z, domain=F)).monic()
    v = a.applyfunc(lambda c: sp.cancel(h.as_expr()*c))
    g = h
    for c in v:
        g = sp.gcd(g, sp.Poly(c, z, domain=F))
    assert g.degree() == 0  # independently checks minimality of clearing h
    assert _is_zero(A*v-h.as_expr()*e)
    return {"status": "POLYNOMIAL_IMAGE" if h.degree() == 0 else "TORSION_OBSTRUCTION",
            "annihilator": h.as_expr(), "solution": a, "image_witness": v,
            "rank": n}


def determinantal_divisor(A: sp.MatrixBase, rank: int, z: sp.Symbol,
                          *, max_minors: int = 5000) -> sp.Expr:
    """Small-control gcd of minors; never launch an unbounded minor enumeration."""
    if rank < 1 or rank > min(A.shape):
        raise ValueError("Invalid rank")
    count = comb(A.rows, rank)*comb(A.cols, rank)
    if count > max_minors:
        raise RuntimeError(f"Minor cap: {count}>{max_minors}; no conclusion")
    g = sp.Poly(0, z, domain=sp.QQ)
    for ri in combinations(range(A.rows), rank):
        for ci in combinations(range(A.cols), rank):
            d = sp.Poly(sp.expand(A.extract(ri, ci).det()), z, domain=sp.QQ)
            g = sp.gcd(g, d)
            if g.degree() == 0 and not g.is_zero:
                return sp.Integer(1)
    return sp.Integer(0) if g.is_zero else g.monic().as_expr()


def polynomial_image_matrix(A: sp.MatrixBase, e: sp.MatrixBase,
                            z: sp.Symbol, *, max_entries: int = 300000) -> tuple[sp.Matrix, sp.Matrix]:
    """Coefficient system for all polynomial solutions of an affine full-rank pencil.

    Constant target required. Cramer's rule bounds a polynomial solution's
    z-degree by n-1, where n is the number of columns. No generic stratum is
    removed here; specialize the returned coefficient matrix on each stratum.
    """
    A, e = sp.Matrix(A), sp.Matrix(e)
    if e.shape != (A.rows, 1) or any(z in v.free_symbols for v in e):
        raise ValueError("Require a target independent of z")
    if any(sp.Poly(v, z).degree() > 1 for v in A if v != 0):
        raise ValueError("Require an affine pencil")
    n, m = A.cols, A.rows
    if n < 1 or m < n:
        raise ValueError("Require m>=n>=1")
    if m*(n+1)*n*n > max_entries:
        raise RuntimeError("Coefficient-matrix resource cap; no conclusion")
    C0 = A.applyfunc(lambda v: sp.expand(v).coeff(z, 0))
    C1 = A.applyfunc(lambda v: sp.expand(v).coeff(z, 1))
    H = sp.zeros(m*(n+1), n*n)
    for j in range(n):
        H[j*m:(j+1)*m, j*n:(j+1)*n] = C0
        H[(j+1)*m:(j+2)*m, j*n:(j+1)*n] = C1
    b = sp.zeros(m*(n+1), 1)
    b[:m, 0] = e
    return H, b
