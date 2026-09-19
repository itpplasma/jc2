#!/usr/bin/env python3
"""Bounded independent replay of the native target-ideal control.

This is intentionally a yellow control, not a source-uniform theorem.  The
matrix calculations below use an independent exact linear solve and gcd of
minors.  The native-source calls use the reviewed interface only to construct
the finite pencil; their mathematical completeness remains a separate
AUTHOR-PROOF dependency.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path
import sys

import sympy as sp

# Keep this checker runnable from the repository root and from its own folder.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from native_mate_pencil import build_pencil, solve_pencil, jac, x, y, z


def _matrix_target_ideal(A: sp.Matrix, e: sp.Matrix, var: sp.Symbol):
    """Return (status, monic h) by exact field solving, independently.

    A has full column rank over QQ(var).  An inconsistent augmented system is
    the free obstruction h=0.  Otherwise the unique field solution is cleared
    minimally by the monic lcm of its reduced denominators.
    """
    K = sp.QQ.frac_field(var)
    aug = A.row_join(e)
    rank_a = sp.polys.matrices.DomainMatrix.from_Matrix(A).convert_to(K).rank()
    rank_aug = sp.polys.matrices.DomainMatrix.from_Matrix(aug).convert_to(K).rank()
    if rank_a != A.cols:
        raise AssertionError("control requires full column rank")
    if rank_aug != rank_a:
        return "FREE_OBSTRUCTION", sp.Integer(0)

    # gauss_jordan_solve is exact over QQ(var), and uniqueness follows from
    # full column rank.  Do not use the project target-certificate routine.
    sol = A.gauss_jordan_solve(e)[0]
    h = sp.Poly(1, var, domain=sp.QQ)
    for coeff in sol:
        den = sp.Poly(sp.denom(sp.cancel(coeff)), var, domain=sp.QQ)
        h = sp.lcm(h, den).monic()
    return ("POLYNOMIAL_IMAGE" if h.degree() == 0 else "TORSION_OBSTRUCTION",
            h.as_expr())


def _minor_gcd(A: sp.Matrix, rank: int, var: sp.Symbol):
    """Small exact determinantal divisor, used only on 3x2 controls."""
    from itertools import combinations

    g = sp.Poly(0, var, domain=sp.QQ)
    for rows in combinations(range(A.rows), rank):
        for cols in combinations(range(A.cols), rank):
            d = sp.Poly(sp.expand(A.extract(rows, cols).det()), var,
                        domain=sp.QQ)
            g = sp.gcd(g, d)
    return sp.Integer(0) if g.is_zero else g.monic().as_expr()


def _check_matrix_controls():
    cases = [
        (sp.Matrix([[z, 1], [0, z], [0, 0]]), sp.Matrix([0, 1, 0]), z**2),
        (sp.Matrix([[z, 1], [0, z], [0, 0]]), sp.Matrix([1, 0, 0]), z),
        (sp.Matrix([[z, 1], [0, z], [0, 0]]), sp.Matrix([1, z, 0]), 1),
        (sp.Matrix([[z, 1], [0, z], [0, 0]]), sp.Matrix([0, 0, 1]), 0),
    ]
    for A, e, expected in cases:
        status, h = _matrix_target_ideal(A, e, z)
        assert sp.expand(h - expected) == 0
        if expected != 0:
            ratio = sp.cancel(_minor_gcd(A, A.cols, z) /
                              _minor_gcd(A.row_join(e), A.cols, z))
            assert sp.expand(ratio - expected) == 0
    return len(cases)


def _check_native_controls():
    # The three controls are exact submersions with distinct target outcomes.
    controls = [
        ("coordinate", x + y**2, "POLYNOMIAL_MATE", sp.Integer(1)),
        ("torsion", x + x**2*y, "RATIONAL_ONLY", z),
        ("free", x + x**2*y**2, "NO_RATIONAL_MATE", sp.Integer(0)),
    ]
    for _, p, expected_status, expected_h in controls:
        native = solve_pencil(p)
        assert native["status"] == expected_status
        if expected_status == "POLYNOMIAL_MATE":
            h = sp.Integer(1)
            assert sp.cancel(jac(p, native["rational_mate"]) - 1) == 0
        elif expected_status == "RATIONAL_ONLY":
            h = sp.Poly(1, z, domain=sp.QQ)
            for _, den in native["denominator_obstructions"]:
                h = sp.lcm(h, sp.Poly(den, z, domain=sp.QQ)).monic()
            h = h.as_expr()
            assert sp.expand(h - expected_h) == 0
            assert any(sp.expand(den - z) == 0
                       for _, den in native["denominator_obstructions"])
        else:
            h = sp.Integer(0)
            assert "left_certificate" in native
            ell = native["left_certificate"]
            pencil = build_pencil(p)
            assert all(sp.cancel(v) == 0 for v in ell * pencil.matrix)
            assert sp.cancel((ell * pencil.target)[0] - 1) == 0
        assert sp.expand(h - expected_h) == 0
    return len(controls)


def _check_transport_controls():
    base = x + x**2*y
    source_shear = sp.expand(base.subs(x, x + y))
    source_shift = sp.expand(base + 1)
    # A determinant-one source automorphism leaves the target ideal in z
    # unchanged; an affine replacement P -> P+1 translates its roots.
    for p, expected in [(source_shear, z), (source_shift, z - 1)]:
        native = solve_pencil(p)
        assert native["status"] == "RATIONAL_ONLY"
        h = sp.Poly(1, z, domain=sp.QQ)
        for _, den in native["denominator_obstructions"]:
            h = sp.lcm(h, sp.Poly(den, z, domain=sp.QQ)).monic()
        h = h.as_expr()
        assert sp.expand(h - expected) == 0
    return 2


def main():
    counts = {
        "matrix_cases": _check_matrix_controls(),
        "native_sources": _check_native_controls(),
        "transport_controls": _check_transport_controls(),
    }
    files = ["check_108_target_ideal_control.py", "native_mate_pencil.py"]
    print(json.dumps({
        "status": "PASS_EXACT_YELLOW_CONTROL",
        "scope": (
            "Target-specific PID and fixed-source transport controls only; "
            "not a source-uniform nonvanishing theorem or JC2 result."
        ),
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "counts": counts,
        "sha256": {
            name: hashlib.sha256(
                (Path(__file__).resolve().parents[1] / name).read_bytes()
                if name == "native_mate_pencil.py" else
                (Path(__file__).resolve().parent / name).read_bytes()
            ).hexdigest()
            for name in files
        },
        "first_open_implication": (
            "No source-level argument identifies every admissible minimal RNS "
            "source with the nonzero/free target cases."
        ),
    }, indent=2))


if __name__ == "__main__":
    main()
