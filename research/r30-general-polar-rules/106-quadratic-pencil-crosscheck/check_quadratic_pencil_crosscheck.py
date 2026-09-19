#!/usr/bin/env python3
"""Exact cross-check of the quadratic generic-field and native-pencil backends.

This is a fixed-source regression only.  The quadratic backend supplies a
pole-bound/linear-system rational outcome, while the native pencil supplies a
complete fixed-source outcome only on its polynomial-submersion interface.
Non-Keller cases are deliberately run in diagnostic mode and never promoted
to that interface.
"""
from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
import time
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
BACKEND = HERE.parent
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

import native_mate_pencil as native  # noqa: E402
import quadratic_generic_mate_solver as quadratic  # noqa: E402


x, y = native.x, native.y


def jac(p: sp.Expr, q: sp.Expr) -> sp.Expr:
    return sp.cancel(sp.diff(p, x) * sp.diff(q, y)
                     - sp.diff(p, y) * sp.diff(q, x))


def source_record(name: str, p: sp.Expr, *, native_expected: str,
                  q_expected: str, kind: str = "submersion",
                  q_bound: int | None = None,
                  native_require_submersion: bool = True,
                  exceptional_infinity: bool = False,
                  degree_drop: bool = False) -> dict[str, object]:
    """Run both backends and check only the stated fixed-source contract."""
    started = time.monotonic()
    p = sp.expand(p)
    q = quadratic.solve(p)
    if q_expected == "positive":
        assert q.source_primitive is not None
        assert jac(p, q.source_primitive) == 1
    elif q_expected == "negative":
        assert q.source_primitive is None
        assert q.status.startswith("NO_RATIONAL_MATE")
    else:
        raise AssertionError(q_expected)
    if q_bound is not None:
        assert q.numerator_bound == q_bound, (name, q.numerator_bound)

    guard = None
    if kind == "non_keller_shadow":
        # The native source bridge must reject these before any complete
        # classification is claimed.  This is an explicit scope check.
        try:
            native.solve_pencil(p, require_submersion=True)
        except ValueError as exc:
            guard = str(exc)
        else:
            raise AssertionError(f"non-Keller guard accepted {name}")

    n = native.solve_pencil(p,
                            require_submersion=native_require_submersion)
    assert n["status"] == native_expected, (name, n["status"])
    if q_expected == "positive":
        assert "rational_mate" in n
        rn = n["rational_mate"]
        assert jac(p, rn) == 1
        # Primitive ambiguity is a function of P.  Comparing Jacobians avoids
        # treating a harmless invariant adjustment as a backend disagreement.
        assert jac(p, sp.cancel(q.source_primitive - rn)) == 0
    else:
        assert "rational_mate" not in n

    if native_expected == "POLYNOMIAL_MATE":
        assert not n["denominator_obstructions"]
        sp.Poly(n["rational_mate"], x, y, domain=sp.QQ)
        # The quadratic solver intentionally does not make this descent
        # decision, so this distinction is part of the regression contract.
        assert q.status == "RATIONAL_MATE_FOUND_POLYNOMIAL_DESCENT_NOT_DECIDED"
    elif native_expected == "RATIONAL_ONLY":
        assert n["denominator_obstructions"]
        if q_expected == "positive":
            assert q.status == "RATIONAL_MATE_FOUND_POLYNOMIAL_DESCENT_NOT_DECIDED"

    record: dict[str, object] = {
        "name": name,
        "source": str(p),
        "kind": kind,
        "quadratic_status": q.status,
        "quadratic_square_part": str(q.square_part),
        "quadratic_squarefree_part": str(q.squarefree_part),
        "quadratic_denominator": str(q.denominator),
        "quadratic_numerator_bound": q.numerator_bound,
        "native_status": n["status"],
        "native_degree": n["degree"],
        "native_rows": n["rows"],
        "native_columns_without_constant": n["columns_without_constant"],
        "native_rank": n.get("rank"),
        "native_shear": n["shear"],
        "native_denominator_obstructions": [
            [int(k), str(v)] for k, v in n.get("denominator_obstructions", [])
        ],
        "seconds": round(time.monotonic() - started, 4),
    }
    if guard is not None:
        record["complete_interface_guard"] = guard
    if q.source_primitive is not None:
        record["quadratic_source_primitive"] = str(q.source_primitive)
        record["native_rational_mate"] = str(n["rational_mate"])
        record["jacobian_difference"] = str(
            jac(p, sp.cancel(q.source_primitive - n["rational_mate"])))
    if exceptional_infinity:
        # P=y^3*x^2+y has S=y, D=4*p*y-4*y^2, U=y, s=1,d=2,u=1.
        # Without the even-d cancellation N would be -1; the exceptional
        # n=-d/2 branch gives N=0 and is necessary for the positive result.
        s = sp.Poly(q.square_part, y, domain=quadratic.K).degree()
        d = sp.Poly(q.squarefree_part, y, domain=quadratic.K).degree()
        u = sp.Poly(q.denominator, y, domain=quadratic.K).degree()
        ordinary = u + 1 - s - d
        exceptional = u + max(1 - s - d, -d // 2)
        assert (s, d, u, ordinary, exceptional) == (1, 2, 1, -1, 0)
        assert q.numerator_bound == exceptional
        record["infinity_accounting"] = {
            "s": s, "d": d, "u": u,
            "ordinary_bound": ordinary,
            "exceptional_bound": exceptional,
        }
    if degree_drop:
        # A=y^2 vanishes at y=0, so this tests a legal generic quadratic
        # source whose affine x-degree drops on a finite source slice.
        assert sp.Poly(p, x).nth(2).subs(y, 0) == 0
        assert q.numerator_bound == -1
        record["finite_degree_drop"] = "A(y) vanishes at y=0"
    return record


def file_hashes() -> dict[str, str]:
    names = [
        "quadratic_generic_mate_solver.py",
        "native_mate_pencil.py",
        "quadratic-generic-exactness-solver-20260919.md",
        "native-mate-pencil-and-source-bridge-20260919.md",
        Path(__file__).name,
    ]
    return {
        name: hashlib.sha256((BACKEND / name if name != Path(__file__).name
                              else HERE / name).read_bytes()).hexdigest()
        for name in names
    }


def main() -> None:
    started = time.monotonic()
    cases = [
        source_record("polynomial_coordinate_x2_plus_y", x**2 + y,
                      native_expected="POLYNOMIAL_MATE", q_expected="positive"),
        source_record("polynomial_coordinate_shifted_square",
                      (x + y**2)**2 + y,
                      native_expected="POLYNOMIAL_MATE", q_expected="positive"),
        source_record("rational_nonpolynomial_x_plus_x2y", x + x**2*y,
                      native_expected="RATIONAL_ONLY", q_expected="positive"),
        source_record("exceptional_even_infinity_with_overlap", y**3*x**2 + y,
                      native_expected="RATIONAL_ONLY", q_expected="positive",
                      q_bound=0, exceptional_infinity=True),
        source_record("submersion_negative_pole_bound_degree_drop",
                      x**2*y**2 + y,
                      native_expected="NO_RATIONAL_MATE", q_expected="negative",
                      q_bound=-1, degree_drop=True),
        # These two are controls outside the native complete interface.  They
        # are useful for guarding labels, but their native outcomes are only
        # diagnostic exact computations with require_submersion=False.
        source_record("non_keller_rational_shadow_x2y", x**2*y,
                      native_expected="RATIONAL_ONLY", q_expected="positive",
                      kind="non_keller_shadow", native_require_submersion=False),
        source_record("non_keller_pole_shadow_x2_plus_y3", x**2 + y**3,
                      native_expected="NO_RATIONAL_MATE", q_expected="negative",
                      kind="non_keller_shadow", q_bound=-2,
                      native_require_submersion=False),
    ]
    receipt = {
        "status": "PASS_EXACT_QUADRATIC_NATIVE_PENCIL_CROSSCHECK",
        "scope": (
            "fixed QQ sources only; quadratic rational exactness versus native "
            "pencil labels; non-Keller cases are diagnostic"
        ),
        "base_commit": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True).strip(),
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "cases": cases,
        "seconds": round(time.monotonic() - started, 4),
        "files": file_hashes(),
        "non_claims": [
            "No universal source-family obstruction is proved.",
            "A negative truncated matrix is not used as a universal exclusion.",
            "The quadratic positive status does not decide polynomial descent.",
            "The native complete theorem is not applied to non-Keller shadows.",
        ],
    }
    print(json.dumps(receipt, indent=2, sort_keys=False))


if __name__ == "__main__":
    main()
