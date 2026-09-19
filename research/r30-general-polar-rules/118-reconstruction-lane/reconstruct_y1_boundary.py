#!/usr/bin/env python3
"""Bounded reverse reconstruction from the explicit Y_1 boundary control.

This is a lane-F discovery calculation, not a counterexample search result.
The surface Y_1 contains the source plane through

    q=x, w=1+x*y, r=y*(1+x*y), s=y*(y*(1+x*y)-1).

Its boundary line q=w=0,r=1 is parameterized by s.  The regular target
coordinates (P,Q)=(q,s) give a cubic generic fiber and an actual nonproper
line, but their Jacobian is not constant.  We then test all target functions
of coordinate-degree at most two in QQ[q,w,r,s], keeping P=q, and record the
first exact obstruction to the Keller equation.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "r30-general-polar-rules"))

from keller_pair_certificates import (  # noqa: E402
    Budget,
    construct_generic_certificate,
    certify_keller_pair,
    verify_generic_certificate,
    x,
    y,
)


def main() -> None:
    # The a=1 instance of the explicit smooth affine surface Y_a.
    q = x
    w = 1 + x * y
    r = y * (1 + x * y)
    s = y * (y * (1 + x * y) - 1)

    # Boundary path: y=T, x=-T^{-1}+T^{-2}+t*T^{-3}.
    T, t = sp.symbols("T t")
    x_path = -1 / T + 1 / T**2 + t / T**3
    boundary_values = [
        sp.simplify(expr.subs({x: x_path, y: T}, simultaneous=True))
        for expr in (q, w, r, s)
    ]
    expected_boundary_values = [
        -1 / T + 1 / T**2 + t / T**3,
        1 / T + t / T**2,
        1 + t / T,
        t,
    ]
    assert all(
        sp.simplify(actual - expected) == 0
        for actual, expected in zip(boundary_values, expected_boundary_values)
    )
    assert [sp.limit(v, T, sp.oo) for v in boundary_values] == [0, 0, 1, t]

    # The candidate regular target coordinates on the plane.
    P, Q = q, s
    jacobian = sp.expand(sp.diff(P, x) * sp.diff(Q, y)
                         - sp.diff(P, y) * sp.diff(Q, x))
    assert jacobian == 3 * x * y**2 + 2 * y - 1

    # Verify the actual generic degree of the candidate (before Keller
    # certification, which must reject its nonconstant Jacobian).
    generic = construct_generic_certificate(P, Q, Budget())
    generic_check = verify_generic_certificate(generic, Budget())
    assert generic_check["generic_degree"] == 3
    assert generic_check["jacobian"] == str(jacobian)
    assert not generic_check["is_keller"]

    certifier_rejection = None
    try:
        certify_keller_pair(P, Q, budget=Budget())
    except ValueError as exc:
        certifier_rejection = str(exc)
    assert certifier_rejection == (
        "Not a polynomial Keller pair: constant nonzero Jacobian required"
    )

    # Reverse-extension ansatz: Q is every coordinate-degree <=2 regular
    # function in QQ[q,w,r,s], while P=q is fixed by the chosen line-valued
    # boundary coordinate.  The 15 monomials are kept as a labelled spanning
    # list; relations in the surface ring are harmless for this linear test.
    generators = [q, w, r, s]
    labels = ["1", "q", "w", "r", "s"]
    monomials = [sp.Integer(1), *generators]
    for i in range(4):
        for j in range(i, 4):
            monomials.append(sp.expand(generators[i] * generators[j]))
            labels.append(labels[i + 1] + labels[j + 1])
    assert len(monomials) == len(labels) == 15

    derivative_polys = [sp.Poly(sp.diff(m, y), x, y) for m in monomials]
    derivative_monomials = sorted(
        set().union(*(set(poly.monoms()) for poly in derivative_polys)),
        reverse=True,
    )
    matrix = sp.Matrix([
        [poly.coeff_monomial(mon) for poly in derivative_polys]
        for mon in derivative_monomials
    ])
    target = sp.Matrix([
        1 if mon == (0, 0) else 0 for mon in derivative_monomials
    ])
    rank = matrix.rank()
    augmented_rank = matrix.row_join(target).rank()
    assert (rank, augmented_rank) == (9, 10)

    # A left-null vector gives a compact coefficient-level obstruction.  In
    # the displayed derivative monomial coordinates it is
    # 6*c_(2,4)-15*c_(2,3)+10*c_(2,2)+10*c_(1,2)-15*c_(1,1)
    # +30*c_(0,0)=0 for every ansatz derivative.  Q_y=1 violates it by 30.
    left_obstruction = next(
        vector for vector in matrix.T.nullspace()
        if (vector.T * target)[0] != 0
    )
    obstruction_integer = [sp.Integer(30 * value) for value in left_obstruction]
    assert (sp.Matrix(obstruction_integer).T * matrix) == sp.zeros(1, matrix.cols)
    target_obstruction = (sp.Matrix(obstruction_integer).T * target)[0]
    assert target_obstruction == 30

    # The only requested record is this lane packet; no global graph/ledger is
    # changed.  Hash the script so the exact linear system is replayable.
    output = {
        "status": "BOUNDED_RECONSTRUCTION_OBSTRUCTED",
        "surface": "Y_1",
        "boundary": "q=w=0, r=1, E=A1_s",
        "boundary_path": {
            "y": "T",
            "x": "-T^-1 + T^-2 + t*T^-3",
            "limit_(q,w,r,s)": "(0,0,1,t)",
        },
        "candidate": {"P": str(P), "Q": str(Q), "jacobian": str(jacobian)},
        "candidate_generic_degree": generic_check["generic_degree"],
        "candidate_is_keller": generic_check["is_keller"],
        "full_pair_certifier": "REJECTED",
        "full_pair_certifier_message": certifier_rejection,
        "extension_ansatz": {
            "ring": "QQ[q,w,r,s] pulled back to QQ[x,y]",
            "coordinate_degree": "<=2",
            "fixed_P": "q=x",
            "monomial_count": len(monomials),
            "derivative_matrix_shape": list(matrix.shape),
            "rank_Qy_map": rank,
            "rank_augmented_for_Qy_eq_1": augmented_rank,
            "first_obstruction": "Q_y=1 has no solution in this ansatz",
            "left_null_vector_times_30": {
                str(mon): int(value)
                for mon, value in zip(derivative_monomials, obstruction_integer)
                if value != 0
            },
            "left_null_value_on_target_derivative_1": int(target_obstruction),
        },
        "scope": (
            "Exact bounded reconstruction/control only. The candidate is not a "
            "Keller pair and is not a JC2 counterexample; higher coordinate "
            "degree, a different boundary coordinate, and other surfaces remain open."
        ),
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
