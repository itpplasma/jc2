#!/usr/bin/env python3
"""Exact reference implementation of the AUTHOR finite-mate-pencil theorem.

Scope: rational-coefficient inputs; characteristic-zero proofs are in the
companion note. This is a fixed-source solver, NOT a uniform JC2 exclusion.
Only fully executed exact calculations receive a result. Resource limits raise.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import sympy as sp
from sympy.polys.matrices import DomainMatrix

x, y, z = sp.symbols("x y z")


def jac(p: sp.Expr, q: sp.Expr) -> sp.Expr:
    return sp.cancel(sp.diff(p, x)*sp.diff(q, y)-sp.diff(p, y)*sp.diff(q, x))


@dataclass
class MatePencil:
    original: sp.Expr
    source: sp.Expr
    shear: int
    degree: int
    cutoff: int
    columns: list[tuple[int, int]]
    rows: list[tuple[int, int]]
    matrix: sp.Matrix
    target: sp.Matrix


def build_pencil(p: sp.Expr, *, max_columns: int = 4000) -> MatePencil:
    """Use a determinant-one shear and the PROVED-CANDIDATE cutoff, not an ansatz.

    Completeness depends on the companion author proof, pending independent
    review. Inputs outside QQ[x,y], nonconstant inputs and resource overruns
    are rejected explicitly. The omitted column is the constant monomial.
    """
    if sp.sympify(p).has(sp.Float):
        raise ValueError("Floating inputs are not exact rational source data")
    p = sp.Poly(p, x, y, domain=sp.QQ).as_expr()
    d = int(sp.Poly(p, x, y).total_degree())
    if d < 1:
        raise ValueError("P must be nonconstant")
    for shear in range(d+1):
        source = sp.expand(p.subs(x, x+shear*y))
        lc = sp.Poly(source, y).coeff_monomial(y**d)
        if lc != 0:
            assert not lc.free_symbols
            break
    else:
        raise AssertionError("d+1-shear existence lemma failed")
    cutoff = 2*d*d-d
    columns = [(i, j) for j in range(d) for i in range(cutoff-j+1)
               if (i, j) != (0, 0)]
    if len(columns) > max_columns:
        raise RuntimeError(f"Resource cap: {len(columns)} columns > {max_columns}; NO classification")
    rows = [(i, j) for j in range(d) for i in range(cutoff+d-1-j)]
    row_index = {ij: k for k, ij in enumerate(rows)}
    ring = sp.QQ.poly_ring(x, z)
    f = sp.Poly((source-z)/lc, y, domain=ring)
    px, py = sp.diff(source, x), sp.diff(source, y)
    entries: dict[tuple[int, int], sp.Expr] = {}
    for col, (i, j) in enumerate(columns):
        image = 0
        if j:
            image += j*px*x**i*y**(j-1)
        if i:
            image -= i*py*x**(i-1)*y**j
        remainder = sp.Poly(image, y, domain=ring).rem(f).as_expr()
        for ij, c in sp.Poly(remainder, x, y).terms():
            if c == 0:
                continue
            if ij not in row_index:
                raise AssertionError(f"Row-bound violation: {ij}")
            if sp.Poly(c, z).degree() > 1:
                raise AssertionError("Matrix is not an affine pencil in z")
            entries[(row_index[ij], col)] = c
    matrix = sp.MutableSparseMatrix(len(rows), len(columns), entries)
    target = sp.zeros(len(rows), 1)
    target[row_index[(0, 0)], 0] = 1
    return MatePencil(p, source, shear, d, cutoff, columns, rows, matrix, target)


def solve_pencil(p: sp.Expr, *, max_columns: int = 4000,
                 require_submersion: bool = True) -> dict[str, Any]:
    """Return an exact fixed-source outcome and a verifiable witness.

    On a polynomial submersion, the rational constant field is C(P). Thus the
    constant-column-normalized rational solution is unique, and polynomial
    descent is equivalent to its entries belonging to C[z].
    """
    if sp.sympify(p).has(sp.Float):
        raise ValueError("Floating inputs are not exact rational source data")
    p = sp.Poly(p, x, y, domain=sp.QQ).as_expr()
    if require_submersion:
        gb = sp.groebner([sp.diff(p, x), sp.diff(p, y)], x, y)
        if list(gb) != [sp.Integer(1)]:
            raise ValueError("Input is not a submersion; cannot use this complete source interface")
    pencil = build_pencil(p, max_columns=max_columns)
    A, b = pencil.matrix, pencil.target
    n = A.cols
    domain = sp.QQ.frac_field(z)
    augmented = DomainMatrix.from_Matrix(A.row_join(b)).convert_to(domain)
    rr, pivots = augmented.rref()
    result: dict[str, Any] = {
        "degree": pencil.degree, "cutoff": pencil.cutoff,
        "rows": A.rows, "columns_without_constant": n,
        "shear": pencil.shear,
    }
    if n in pivots:
        # A left-kernel witness supplies an independently checkable obstruction.
        nullrows = DomainMatrix.from_Matrix(A.T).convert_to(domain).nullspace().to_Matrix()
        for j in range(nullrows.rows):
            ell = nullrows.row(j)
            pairing = sp.cancel((ell*b)[0])
            if pairing:
                ell = ell.applyfunc(lambda v: sp.cancel(v/pairing))
                assert all(sp.cancel(v) == 0 for v in ell*A)
                assert sp.cancel((ell*b)[0]-1) == 0
                result.update(status="NO_RATIONAL_MATE", rank=len(pivots)-1,
                              left_certificate=ell)
                return result
        raise AssertionError("Inconsistency without a recovered dual certificate")
    if len(pivots) != n:
        raise ValueError("Extra rational constants / unsupported input: no primitive-field classification")
    rrmat = rr.to_Matrix()
    coeffs = sp.Matrix([sp.cancel(rrmat[j, n]) for j in range(n)])
    assert all(sp.cancel(v) == 0 for v in A*coeffs-b)
    representation = sum(c*x**i*y**j for c, (i, j) in zip(coeffs, pencil.columns))
    rational = sp.cancel(representation.subs(z, pencil.source))
    rational = sp.cancel(rational.subs(x, x-pencil.shear*y))
    assert sp.cancel(jac(p, rational)-1) == 0
    obstructions = [(k, sp.factor(sp.denom(c))) for k, c in enumerate(coeffs)
                    if z in sp.denom(c).free_symbols]
    status = "RATIONAL_ONLY" if obstructions else "POLYNOMIAL_MATE"
    if not obstructions:
        sp.Poly(rational, x, y, domain=sp.QQ)
    result.update(status=status, rank=n, rational_mate=rational,
                  normalized_representation=sp.cancel(representation),
                  denominator_obstructions=obstructions,
                  coefficients=coeffs)
    return result


def binomial_resonant_mate(m: int, n: int) -> sp.Expr:
    """Explicit rational mate for x+x^m*y^n when m-1 is divisible by n."""
    if m < 2 or n < 1 or (m-1) % n:
        raise ValueError("Require m>=2, n>=1 and n | (m-1)")
    ell = (m-1)//n
    c = sp.Rational(1, m-n)
    v = sp.Symbol("v")
    f = c*v
    for k in range(2, ell+1):
        c *= sp.Rational(m-1-n*(k-1), m-n*k)
        f += c*v**k
    p = x+x**m*y**n
    return sp.cancel(y*f.subs(v, x/p))
