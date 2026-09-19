#!/usr/bin/env python3
"""Bounded exact replay for ``reference_native_pencil.py``.

The checks are source-local regressions.  A PASS here is not a uniform
nonvanishing theorem and does not close JC2.
"""
from __future__ import annotations

import hashlib
import json
import platform
import time

import sympy as sp

from reference_native_pencil import (
    x, y, z, build_reference, direct_remainder_check, full_matrix,
    jacobian, load_quadratic_solver, solve_reference,
    submersion_certificate, trace_dual_replay,
)


def _matrix_digest(matrix: sp.Matrix) -> str:
    rows = []
    for i in range(matrix.rows):
        for j in range(matrix.cols):
            value = sp.cancel(matrix[i, j])
            if value != 0:
                rows.append((i, j, str(value)))
    payload = json.dumps(rows, separators=(",", ":"), sort_keys=False).encode()
    return hashlib.sha256(payload).hexdigest()


def _assert_dimensions(pencil) -> None:
    d, B = pencil.degree, pencil.cutoff
    expected_columns = d * (B + 1) - d * (d - 1) // 2 - 1
    expected_rows = d * (B + d - 1) - d * (d - 1) // 2
    assert B == 2 * d * d - d
    assert len(pencil.columns) == expected_columns
    assert len(pencil.rows) == expected_rows
    assert pencil.columns == [
        (i, j) for j in range(d) for i in range(B - j + 1)
        if (i, j) != (0, 0)
    ]
    assert pencil.rows == [
        (i, j) for j in range(d) for i in range(B + d - 1 - j)
    ]


def _run_case(name: str, p: sp.Expr, expected: str) -> dict:
    assert submersion_certificate(p), f"{name} was expected to be a submersion"
    pencil = build_reference(p)
    _assert_dimensions(pencil)
    checked_columns = direct_remainder_check(pencil)
    full = full_matrix(pencil)
    assert all(full[row, 0] == 0 for row in range(full.rows))
    assert full[:, 1:] == pencil.matrix
    result = solve_reference(p)
    assert result["status"] == expected, (name, result["status"])
    assert result["rank"] == result["columns_without_constant"]
    assert result["rows"] - result["rank"] == (result["degree"] - 1) ** 2
    if expected == "NO_RATIONAL_MATE":
        cert = result["dual_certificate"]
        assert all(sp.cancel(v) == 0 for v in cert * pencil.matrix)
        assert sp.cancel((cert * pencil.target)[0] - 1) == 0
        extra = {"dual_nonzero_entries": sum(v != 0 for v in cert)}
    else:
        mate = result["rational_mate"]
        assert sp.cancel(jacobian(p, mate) - 1) == 0
        extra = {"z_denominators": sorted(set(map(str, result["z_denominators"])))}
    return {
        "name": name,
        "degree": pencil.degree,
        "cutoff": pencil.cutoff,
        "rows": len(pencil.rows),
        "columns_without_constant": len(pencil.columns),
        "rank": result["rank"],
        "shear": pencil.shear,
        "source": str(pencil.source),
        "direct_remainder_columns": checked_columns,
        "matrix_sha256": _matrix_digest(pencil.matrix),
        "status": expected,
        **extra,
    }


def main() -> None:
    started = time.monotonic()
    cases = [
        ("linear", x, "POLYNOMIAL_MATE"),
        ("triangular", x + y ** 2, "POLYNOMIAL_MATE"),
        ("quadratic-coordinate", x ** 2 + y, "POLYNOMIAL_MATE"),
        ("cubic-coordinate", x + y ** 3, "POLYNOMIAL_MATE"),
        ("quadratic-rational-only", x + x ** 2 * y, "RATIONAL_ONLY"),
        ("quartic-no-rational", x + x ** 2 * y ** 2, "NO_RATIONAL_MATE"),
        ("quartic-composed-coordinate", (x + y ** 2) ** 2 + y,
         "POLYNOMIAL_MATE"),
    ]
    records = [_run_case(name, p, expected) for name, p, expected in cases]

    # The d=5 coordinate source exercises the stated cutoff and row bound
    # without attempting a larger symbolic rank computation.
    degree5 = build_reference(x + y ** 5)
    _assert_dimensions(degree5)
    degree5_columns = direct_remainder_check(degree5)

    # Trace-dual indexing and coefficient extraction are checked on two
    # genuinely nontrivial source degrees, independently of the solver output.
    trace_checks = 0
    for p in (x + x ** 2 * y, (x + y ** 2) ** 2 + y):
        trace_checks += trace_dual_replay(build_reference(p))

    # Cross-backend controls on the two quadratic-in-x sources shared with the
    # existing generic quadratic solver.  Only existence and J=1 are compared;
    # normalized primitives may differ by a function of P.
    quadratic = load_quadratic_solver()
    quadratic_controls = []
    for p in (x ** 2 + y, x + x ** 2 * y, (x + y ** 2) ** 2 + y):
        reference = solve_reference(p)
        qresult = quadratic.solve(p)
        ref_found = reference["status"] != "NO_RATIONAL_MATE"
        q_found = qresult.source_primitive is not None
        assert ref_found == q_found, (p, reference["status"], qresult.status)
        if q_found:
            assert sp.cancel(jacobian(p, qresult.source_primitive) - 1) == 0
        quadratic_controls.append({
            "P": str(p), "reference": reference["status"],
            "quadratic": qresult.status, "rational_mate_agreement": ref_found,
        })

    # Constant-column deletion and a common-power non-Keller shadow are
    # explicit controls, not inputs to the Keller classification.
    shadow_p = x + y ** 2
    shadow_q = shadow_p ** 2
    assert jacobian(shadow_p, shadow_q) == 0
    assert jacobian(shadow_p, shadow_q) != 1
    rejected = []
    for bad in (x ** 2 + y ** 2, x ** 2 + y ** 3):
        assert not submersion_certificate(bad)
        try:
            solve_reference(bad)
        except ValueError:
            rejected.append(str(bad))
        else:
            raise AssertionError("non-submersion entered the complete interface")
    try:
        solve_reference(x + sp.Float("0.5") * y)
    except ValueError:
        rejected.append("floating input")
    else:
        raise AssertionError("inexact source was accepted")

    print(json.dumps({
        "status": "PASS_INDEPENDENT_SCOPED_REPLAY",
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "cases": records,
        "degree5_cutoff_control": {
            "degree": degree5.degree, "cutoff": degree5.cutoff,
            "rows": len(degree5.rows), "columns": len(degree5.columns),
            "direct_remainder_columns": degree5_columns,
        },
        "trace_dual_identity_entries": trace_checks,
        "quadratic_controls": quadratic_controls,
        "constant_column": "zero and deleted without rank change",
        "common_power_shadow": "J(P,P^2)=0 (not Keller)",
        "scope_rejections": rejected,
        "seconds": round(time.monotonic() - started, 4),
    }, indent=2))


if __name__ == "__main__":
    main()
