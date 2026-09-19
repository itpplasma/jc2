#!/usr/bin/env python3
"""Independent exact replay of the fixed-source native mate pencil.

This module deliberately does not import ``native_mate_pencil.py``.  It uses a
separate coefficient path: the y-remainder is made by explicit monic
division, and coefficient vectors are extracted from the resulting QQ[x,z]
polynomials.  It is a bounded reference checker, not a proof of the cutoff or
of a nonzero target class for every source.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys

import sympy as sp
from sympy.polys.matrices import DomainMatrix

x, y, z = sp.symbols("x y z")


def jacobian(p: sp.Expr, q: sp.Expr) -> sp.Expr:
    """The source derivation J(p,-), with exact cancellation."""
    return sp.cancel(sp.diff(p, x) * sp.diff(q, y)
                     - sp.diff(p, y) * sp.diff(q, x))


def _qq_poly(expr: sp.Expr) -> sp.Expr:
    """Reject inexact input and canonicalize a QQ[x,y] expression."""
    expr = sp.sympify(expr)
    if expr.atoms(sp.Float):
        raise ValueError("the reference accepts only exact QQ input")
    return sp.Poly(sp.expand(expr), x, y, domain=sp.QQ).as_expr()


def submersion_certificate(p: sp.Expr) -> bool:
    """Check (P_x,P_y)=1 in QQ[x,y] by an exact Groebner basis."""
    p = _qq_poly(p)
    gb = sp.groebner([sp.diff(p, x), sp.diff(p, y)], x, y, domain=sp.QQ)
    return list(gb) == [sp.Integer(1)]


def _total_degree(p: sp.Expr) -> int:
    return int(sp.Poly(p, x, y, domain=sp.QQ).total_degree())


def _shear_source(p: sp.Expr) -> tuple[sp.Expr, int, sp.Rational]:
    """Choose the first determinant-one x -> x+lambda*y shear with y-degree d."""
    d = _total_degree(p)
    for lam in range(d + 1):
        q = sp.expand(p.subs(x, x + lam * y))
        coeff_ring = sp.QQ.poly_ring(x)
        ypoly = sp.Poly(q, y, domain=coeff_ring)
        lc = ypoly.coeff_monomial(y ** d)
        if lc != 0 and not lc.has(x):
            return q, lam, sp.Rational(lc)
    raise AssertionError("d+1 shear choices did not find a nonzero top y coefficient")


def _monomial_order(limit: int, d: int, *, omit_constant: bool) -> list[tuple[int, int]]:
    # This is the order claimed in the source implementation: y exponent
    # outermost, x exponent increasing inside each y band.
    return [(i, j) for j in range(d) for i in range(limit - j + 1)
            if not (omit_constant and (i, j) == (0, 0))]


def _explicit_y_remainder(expr: sp.Expr, divisor: sp.Poly, ring) -> sp.Expr:
    """Remainder modulo a monic divisor, using a separate long-division path."""
    rem = sp.Poly(sp.expand(expr), y, domain=ring)
    degree = divisor.degree()
    while not rem.is_zero and rem.degree() >= degree:
        shift = rem.degree() - degree
        lead = rem.LC()
        rem = sp.Poly(sp.expand(rem.as_expr() - lead * y ** shift
                                * divisor.as_expr()), y, domain=ring)
    return sp.expand(rem.as_expr())


@dataclass
class Pencil:
    original: sp.Expr
    source: sp.Expr
    shear: int
    degree: int
    leading_y: sp.Rational
    cutoff: int
    columns: list[tuple[int, int]]
    rows: list[tuple[int, int]]
    divisor: sp.Poly
    matrix: sp.Matrix
    target: sp.Matrix

    @property
    def all_columns(self) -> list[tuple[int, int]]:
        return [(0, 0)] + self.columns


def _derivation_image(source: sp.Expr, i: int, j: int) -> sp.Expr:
    """Return J(source,x^i y^j), without using a precomputed matrix."""
    image = sp.Integer(0)
    if j:
        image += j * sp.diff(source, x) * x ** i * y ** (j - 1)
    if i:
        image -= i * sp.diff(source, y) * x ** (i - 1) * y ** j
    return sp.expand(image)


def _coefficient_vector(remainder: sp.Expr, rows: list[tuple[int, int]],
                        row_index: dict[tuple[int, int], int], ring) -> dict[int, sp.Expr]:
    """Extract QQ[z] coefficients keyed by the row's (x,y) monomial."""
    terms = sp.Poly(remainder, x, y, domain=ring).terms()
    vector: dict[int, sp.Expr] = {}
    for (i, j), coeff in terms:
        if coeff == 0:
            continue
        if (i, j) not in row_index:
            raise AssertionError(f"remainder escaped W_B at {(i, j)}")
        zpoly = sp.Poly(coeff, z, domain=sp.QQ)
        if zpoly.degree() > 1:
            raise AssertionError(f"remainder coefficient is not affine in z: {coeff}")
        vector[row_index[(i, j)]] = coeff
    return vector


def build_reference(p: sp.Expr) -> Pencil:
    """Build C_P(z) with the source-native cutoff, independently."""
    original = _qq_poly(p)
    source, shear, leading_y = _shear_source(original)
    d = _total_degree(original)
    B = 2 * d * d - d
    columns = _monomial_order(B, d, omit_constant=True)
    rows = _monomial_order(B + d - 2, d, omit_constant=False)
    row_index = {mon: k for k, mon in enumerate(rows)}
    coeff_ring = sp.QQ.poly_ring(x, z)
    divisor = sp.Poly((source - z) / leading_y, y, domain=coeff_ring)
    entries: dict[tuple[int, int], sp.Expr] = {}
    for c, (i, j) in enumerate(columns):
        image = _derivation_image(source, i, j)
        remainder = _explicit_y_remainder(image, divisor, coeff_ring)
        for r, coeff in _coefficient_vector(remainder, rows, row_index,
                                             sp.QQ.poly_ring(z)).items():
            entries[(r, c)] = coeff
    matrix = sp.MutableSparseMatrix(len(rows), len(columns), entries)
    target = sp.zeros(len(rows), 1)
    target[row_index[(0, 0)], 0] = 1
    return Pencil(original, source, shear, d, leading_y, B, columns, rows,
                  divisor, matrix, target)


def full_matrix(pencil: Pencil) -> sp.Matrix:
    """Rebuild the matrix with the constant column, which must be zero."""
    ring = sp.QQ.poly_ring(x, z)
    row_index = {mon: k for k, mon in enumerate(pencil.rows)}
    result = sp.zeros(len(pencil.rows), len(pencil.all_columns))
    for c, (i, j) in enumerate(pencil.all_columns):
        rem = _explicit_y_remainder(_derivation_image(pencil.source, i, j),
                                     pencil.divisor, ring)
        for r, coeff in _coefficient_vector(rem, pencil.rows, row_index,
                                             sp.QQ.poly_ring(z)).items():
            result[r, c] = coeff
    return result


def direct_remainder_check(pencil: Pencil) -> int:
    """Cross-check each stored column with SymPy's independent Poly.rem path."""
    ring = sp.QQ.poly_ring(x, z)
    row_index = {mon: k for k, mon in enumerate(pencil.rows)}
    checked = 0
    for c, (i, j) in enumerate(pencil.columns):
        image = _derivation_image(pencil.source, i, j)
        independent = sp.Poly(image, y, domain=ring).rem(pencil.divisor).as_expr()
        vector = _coefficient_vector(independent, pencil.rows, row_index,
                                     sp.QQ.poly_ring(z))
        for r in range(len(pencil.rows)):
            assert sp.cancel(pencil.matrix[r, c] - vector.get(r, 0)) == 0
        assert sp.Poly(independent, x, y, domain=sp.QQ.poly_ring(z)).total_degree() \
            <= pencil.cutoff + pencil.degree - 2
        checked += 1
    return checked


def _rank_and_rref(matrix: sp.Matrix, target: sp.Matrix):
    field = sp.QQ.frac_field(z)
    augmented = DomainMatrix.from_Matrix(matrix.row_join(target)).convert_to(field)
    rr, pivots = augmented.rref()
    rank = len(pivots)
    return rr.to_Matrix(), tuple(pivots), rank


def solve_reference(p: sp.Expr, *, require_submersion: bool = True) -> dict:
    """Classify the fixed source over QQ(z), with exact witnesses."""
    p = _qq_poly(p)
    if require_submersion and not submersion_certificate(p):
        raise ValueError("source is not a polynomial submersion")
    pencil = build_reference(p)
    A, b = pencil.matrix, pencil.target
    rr, pivots, rank_aug = _rank_and_rref(A, b)
    rank_A = DomainMatrix.from_Matrix(A).convert_to(sp.QQ.frac_field(z)).rank()
    n = A.cols
    if rank_A != n:
        raise AssertionError(f"full-column-rank replay failed: {rank_A} != {n}")
    base = {
        "degree": pencil.degree,
        "cutoff": pencil.cutoff,
        "rows": A.rows,
        "columns_without_constant": n,
        "rank": rank_A,
        "shear": pencil.shear,
        "source": pencil.source,
    }
    # A full-column-rank augmented system is inconsistent exactly when the
    # augmented column becomes an additional pivot.
    if rank_aug == n + 1:
        left = DomainMatrix.from_Matrix(A.T).convert_to(sp.QQ.frac_field(z)).nullspace()
        nullrows = left.to_Matrix()
        certificate = None
        for row in range(nullrows.rows):
            ell = nullrows.row(row)
            pairing = sp.cancel((ell * b)[0])
            if pairing != 0:
                certificate = ell.applyfunc(lambda v: sp.cancel(v / pairing))
                break
        if certificate is None:
            raise AssertionError("inconsistency did not produce a dual certificate")
        assert all(sp.cancel(v) == 0 for v in certificate * A)
        assert sp.cancel((certificate * b)[0] - 1) == 0
        base.update(status="NO_RATIONAL_MATE", dual_certificate=certificate)
        return base
    if rank_aug != n or any(j != k for k, j in enumerate(pivots)):
        raise AssertionError("unexpected rank/pivot pattern in full-column-rank system")
    coeffs = sp.Matrix([sp.cancel(rr[k, n]) for k in range(n)])
    assert all(sp.cancel(v) == 0 for v in A * coeffs - b)
    representation = sp.expand(sum(c * x ** i * y ** j
                                    for c, (i, j) in zip(coeffs, pencil.columns)))
    sheared_mate = sp.cancel(representation.subs(z, pencil.source))
    mate = sp.cancel(sheared_mate.subs(x, x - pencil.shear * y))
    assert sp.cancel(jacobian(p, mate) - 1) == 0
    z_denominators = [sp.factor(sp.denom(sp.cancel(c))) for c in coeffs
                      if z in sp.denom(sp.cancel(c)).free_symbols]
    status = "RATIONAL_ONLY" if z_denominators else "POLYNOMIAL_MATE"
    if status == "POLYNOMIAL_MATE":
        sp.Poly(mate, x, y, domain=sp.QQ)
    base.update(status=status, normalized_representation=representation,
                coefficients=coeffs, rational_mate=mate,
                z_denominators=z_denominators)
    return base


def _trace_of_quotient(element: sp.Poly, f: sp.Poly, field) -> sp.Expr:
    """Trace of an element of field[y]/(f), from its multiplication matrix."""
    d = f.degree()
    cols = []
    for k in range(d):
        rem = (element * sp.Poly(y ** k, y, domain=field)).rem(f)
        cols.append([rem.coeff_monomial(y ** h) for h in range(d)])
    return sp.cancel(sum(cols[k][k] for k in range(d)))


def trace_dual_replay(pencil: Pencil) -> int:
    """Check the b_j indexing and Tr(R b_j/f_y)=coefficient_j identities."""
    field = sp.QQ.frac_field(x, z)
    f = sp.Poly(pencil.divisor.as_expr(), y, domain=field)
    f_y = sp.Poly(sp.diff(f.as_expr(), y), y, domain=field)
    inverse = sp.invert(f_y, f)
    d = pencil.degree
    p_k = [f.nth(k) for k in range(d + 1)]
    # First check that b_j really is the coefficient of T^j in f(T)/(T-y).
    T = sp.Symbol("T")
    tpoly = sp.Poly(f.as_expr().subs(y, T), T,
                    domain=sp.QQ.poly_ring(x, y, z))
    divisor = sp.Poly(T - y, T, domain=sp.QQ.poly_ring(x, y, z))
    quotient = tpoly.div(divisor)[0]
    checked = 0
    duals = []
    for j in range(d):
        bj = sp.expand(sum(p_k[k] * y ** (k - 1 - j)
                           for k in range(j + 1, d + 1)))
        assert sp.expand(quotient.coeff_monomial(T ** j) - bj) == 0
        duals.append(sp.Poly(bj, y, domain=field))
    for i in range(d):
        for j in range(d):
            element = (sp.Poly(y ** i, y, domain=field) * duals[j]
                       * inverse).rem(f)
            trace = _trace_of_quotient(element, f, field)
            assert sp.cancel(trace - int(i == j)) == 0
            checked += 1
    return checked


def load_quadratic_solver():
    """Load the existing quadratic backend only for a cross-backend control."""
    here = Path(__file__).resolve().parent
    parent = here.parent
    sys.path.insert(0, str(parent))
    import quadratic_generic_mate_solver as quadratic
    return quadratic
