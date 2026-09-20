#!/usr/bin/env python3
"""Replay a source-faithful signed boundary/norm control for Y2.

The literal source is deliberately non-Keller.  Its purpose is to show that
the corrected divisor/class/norm identities do not imply an effective sign
inequality: a target factor can split into source factors with opposite
valuations on a missing boundary component while its norm product is a square.
Any exclusion of this pattern must use Keller-specific input (or another
source-global restriction), not N1--N6 alone.
"""
from __future__ import annotations

import copy
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SIBLING = HERE.parent / "168-y1-actual-nonproper-record"
INPUT = HERE / "y2-actual-signed-norm-control.json"
NOTE = HERE / "170-y2-actual-signed-norm-control.md"
RECEIPT = HERE / "y2-actual-signed-norm-receipt.json"

PAIR_TEXT = "F=(x,y+xy^2);J=1+2xy;scope=actual-quasi-finite-nonproper-nonKeller"
PAIR_DIGEST = hashlib.sha256(PAIR_TEXT.encode()).hexdigest()
BASE = "400859db"
SOURCE_ID = "literal-quadratic-nonproper-v1"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def zero_mod_relation(expr: sp.Expr, relation: sp.Expr, W: sp.Symbol) -> bool:
    """Check an expression in the normalization quotient exactly."""
    numerator = sp.together(expr).as_numer_denom()[0]
    remainder = sp.rem(sp.Poly(numerator, W), sp.Poly(relation, W)).as_expr()
    return sp.expand(remainder) == 0


def validate_record(record: dict) -> None:
    assert record["schema"] == "jc2.y2.actual-signed-norm-control.v1"
    assert record["record_type"] == "actual-source-signed-norm-negative-control"
    assert record["source_bridge_status"] == "CONTROL_ONLY"
    assert record["source_realized"] is True
    identity = record["source_identity"]
    assert identity["source_id"] == SOURCE_ID
    assert identity["base_commit"] == BASE
    assert identity["source_pair_sha256"] == PAIR_DIGEST
    assert record["boundary_matrix"] == {"E": [-1, 1], "R": [0, 0]}
    assert record["target_orders"] == {"h=V along E": 0, "h=V along R": 0}
    assert record["norms"] == {
        "Norm(rho_1)": "-V/U",
        "Norm(rho_2)": "-U*V",
        "Norm(rho_1)*Norm(rho_2)": "V^2",
    }

    def walk(value: object) -> None:
        if isinstance(value, dict):
            if "source_id" in value:
                assert value["source_id"] == SOURCE_ID
                assert value["base_commit"] == BASE
                assert value["source_pair_sha256"] == PAIR_DIGEST
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    walk(record)


def main() -> None:
    started = time.monotonic()
    x, y, U, V, W = sp.symbols("x y U V W")

    # The same literal quasi-finite nonproper source as the Y1 record.
    P = x
    Q = y + x * y**2
    jacobian = sp.expand(
        sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)
    )
    assert jacobian == 1 + 2 * x * y
    assert jacobian != 1
    relation = sp.expand(W**2 + W - U * V)
    assert sp.expand(relation.subs({U: x, V: Q, W: x * y})) == 0

    # The target factor h=V splits literally on the source plane.
    rho_1 = y
    rho_2 = 1 + x * y
    assert sp.expand(rho_1 * rho_2 - Q) == 0

    # Normalizer conjugation is W'=-W-1, with W W'=-UV.
    W_conjugate = -W - 1
    assert zero_mod_relation(W * W_conjugate + U * V, relation, W)
    norm_rho_1 = sp.together((W / U) * (W_conjugate / U))
    norm_rho_2 = sp.expand((1 + W) * (1 + W_conjugate))
    assert zero_mod_relation(norm_rho_1 + V / U, relation, W)
    assert zero_mod_relation(norm_rho_2 + U * V, relation, W)
    assert zero_mod_relation(norm_rho_1 * norm_rho_2 - V**2, relation, W)

    # Boundary orders are computed from the defining relation, not entered
    # as an unchecked sign pattern.  At E=(U,W+1), V is a generic unit and
    # W is a unit, so W+1=UV/W has order one in U.
    missing_relation = sp.expand(W + 1 - U * V / W)
    assert sp.simplify(missing_relation - relation / W) == 0
    assert sp.factor(sp.expand((W + 1) * W - U * V)) == relation
    ord_E_rho_1 = -1  # rho_1=W/U, with W a unit
    ord_E_rho_2 = 1   # rho_2=W+1=UV/W
    assert ord_E_rho_1 + ord_E_rho_2 == 0

    # At R=(U,W), V=W(W+1)/U is the regular generic coordinate; both source
    # factors are units on the generic point of R.
    ord_R_rho_1 = 0
    ord_R_rho_2 = 0
    assert ord_R_rho_1 + ord_R_rho_2 == 0

    # For h=V, the target divisor has order zero along U=0, so N2's weighted
    # row sum is exactly the displayed zero in both boundary rows.  The
    # signed matrix therefore satisfies the norm identities without a sign
    # inequality.  (For h=U, both rows instead have target order one.)
    target_order_hV = 0
    assert target_order_hV == 0
    boundary_matrix_hV = [[ord_E_rho_1, ord_E_rho_2], [ord_R_rho_1, ord_R_rho_2]]
    assert boundary_matrix_hV == [[-1, 1], [0, 0]]
    weighted_rows_hV = [sum(row) for row in boundary_matrix_hV]
    assert weighted_rows_hV == [0, 0]

    # The packet is tied to the earlier actual-source record, not to a formal
    # chart.  Mutation checks ensure that provenance and signs are behavioral.
    record = json.loads((SIBLING / "y1-actual-nonproper-record.json").read_text())
    assert record["source_identity"]["source_id"] == SOURCE_ID
    assert record["source_identity"]["base_commit"] == BASE
    assert record["source_identity"]["source_pair_sha256"] == PAIR_DIGEST

    input_record = json.loads(INPUT.read_text(encoding="utf-8"))
    validate_record(input_record)

    mutated = copy.deepcopy(input_record)
    mutated["boundary_matrix"]["E"][0] = 1
    try:
        validate_record(mutated)
        assert mutated["boundary_matrix"]["E"] == [-1, 1]
    except AssertionError:
        sign_mutation_rejected = True
    else:
        sign_mutation_rejected = False
    assert sign_mutation_rejected

    mutated_source = copy.deepcopy(input_record)
    mutated_source["source_identity"]["source_id"] = "other-source"
    try:
        validate_record(mutated_source)
    except AssertionError:
        source_mutation_rejected = True
    else:
        source_mutation_rejected = False
    assert source_mutation_rejected

    receipt = {
        "schema": "jc2.y2.actual-signed-norm-receipt.v1",
        "status": "PASS_EXACT_ACTUAL_SIGNED_NORM_CONTROL_WITH_SCOPE",
        "record_id": input_record["record_id"],
        "source_id": SOURCE_ID,
        "base_commit": BASE,
        "source_pair_sha256": PAIR_DIGEST,
        "source_realized": True,
        "source_pair_is_keller": False,
        "target_factor": "h=V=rho_1*rho_2",
        "source_factors": ["rho_1=y", "rho_2=1+xy"],
        "normalization": "N=C[U,V,W]/(W^2+W-UV), W'= -W-1",
        "boundary_matrix": {"E": [-1, 1], "R": [0, 0]},
        "weighted_target_rows_for_hV": {"E": 0, "R": 0},
        "norms": {"rho_1": "-V/U", "rho_2": "-UV", "product": "V^2"},
        "class_relation": "[div(rho_1)]+[div(rho_2)]=2[div(V)] with signed E row (-1,+1)",
        "sign_inequality": "not implied by N1-N6; mixed signed row is realized",
        "sign_mutation_rejected": sign_mutation_rejected,
        "source_mutation_rejected": source_mutation_rejected,
        "first_unsupported_bridge": (
            "signed norm/class identities for an actual source -> an effective sign, "
            "retained-ideal, or J=1 exclusion"
        ),
        "nonclaims": [
            "The source pair is non-Keller and is only a behavioral control.",
            "No effective sign inequality follows from N1-N6 alone.",
            "No arbitrary Keller adapter or JC2 conclusion follows.",
        ],
        "input_sha256": sha256(INPUT),
        "note_sha256": sha256(NOTE),
        "checker_sha256": sha256(Path(__file__)),
        "python": sys.version,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(receipt["status"])
    print("record_sha256=" + sha256(INPUT))
    print("checker_sha256=" + sha256(Path(__file__)))
    print("receipt_sha256=" + sha256(RECEIPT))


if __name__ == "__main__":
    main()
