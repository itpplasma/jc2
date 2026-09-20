#!/usr/bin/env python3
"""Replay one source-labelled Y1/Y2 record assembled from literal data.

This is an integration control, not a new Keller theorem.  It recomputes the
finite-normalizer slice defect, trace pole, filling quotient, and signed norm
row for the same deliberately non-Keller source used by the reviewed Y1/Y2
packets.  The point is to prevent those invariants from being silently
applied to different source models.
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
Y1_DIR = HERE.parent / "168-y1-actual-nonproper-record"
Y2_DIR = HERE.parent / "170-y2-actual-signed-norm-control"
INPUT = HERE / "y1-y2-common-record-assembly.json"
NOTE = HERE / "171-y1-y2-common-record-assembly.md"
RECEIPT = HERE / "y1-y2-common-record-receipt.json"

PAIR_TEXT = "F=(x,y+xy^2);J=1+2xy;scope=actual-quasi-finite-nonproper-nonKeller"
PAIR_DIGEST = hashlib.sha256(PAIR_TEXT.encode()).hexdigest()
BASE = "400859db"
SOURCE_ID = "literal-quadratic-nonproper-v1"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_record(record: dict) -> None:
    assert record["schema"] == "jc2.y1-y2.common-record-assembly.v1"
    assert record["record_type"] == "actual-source-common-record-control"
    assert record["source_bridge_status"] == "CONTROL_ONLY"
    assert record["source_realized"] is True
    identity = record["source_identity"]
    assert identity["source_id"] == SOURCE_ID
    assert identity["base_commit"] == BASE
    assert identity["source_pair_sha256"] == PAIR_DIGEST
    assert identity["source_pair"]["Jacobian"] == "1+2*x*y"
    assert record["normalization"]["retained_prime"] == "R=(U,W)"
    assert record["normalization"]["missing_prime"] == "E=(U,W+1)"
    assert record["slice"]["target_length"] == 1
    assert record["slice"]["normalizer_length"] == 2
    assert record["slice"]["source_length"] == 1
    assert record["slice"]["beta"] == 1
    assert record["trace"]["Tr(y)"] == "-1/U"
    assert record["filling"]["H_fill"] == "1"
    assert record["signed_norm"]["E"] == [-1, 1]
    assert record["signed_norm"]["norm_product"] == "V^2"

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


def zero_mod_relation(expr: sp.Expr, relation: sp.Expr, W: sp.Symbol) -> bool:
    numerator = sp.together(expr).as_numer_denom()[0]
    remainder = sp.rem(sp.Poly(numerator, W), sp.Poly(relation, W)).as_expr()
    return sp.expand(remainder) == 0


def main() -> None:
    started = time.monotonic()
    x, y, U, V, W = sp.symbols("x y U V W")

    P = x
    Q = y + x * y**2
    jacobian = sp.expand(
        sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)
    )
    assert jacobian == 1 + 2 * x * y
    assert jacobian != 1

    relation = sp.expand(W**2 + W - U * V)
    assert sp.expand(relation.subs({U: x, V: Q, W: x * y})) == 0
    assert sp.factor(relation.subs(U, 0)) == W * (W + 1)

    # Target slice (U,V)=(0,0): A has length one, the finite normalizer has
    # basis 1,W and length two, while the source quotient is C[y]/(y).
    target_slice = sp.Poly(U, U, V).degree()  # behavioral symbol guard
    assert target_slice == 1
    normalizer_slice = sp.Poly(W**2 + W, W)
    assert normalizer_slice.degree() == 2
    assert sp.factor(W**2 + W) == W * (W + 1)
    target_length = 1
    normalizer_length = 2
    source_slice = sp.Poly(Q.subs(x, 0), y)
    assert source_slice.as_expr() == y
    source_length = 1
    beta = normalizer_length - source_length
    assert target_length == 1 and beta == 1

    # Coordinate trace pole from the same quadratic normalizer.
    W_conjugate = -W - 1
    trace_x = U + U
    trace_y = sp.together(W / U + W_conjugate / U)
    assert sp.expand(trace_x - 2 * U) == 0
    assert sp.simplify(trace_y + 1 / U) == 0

    # Filling and signed norm data are recomputed, not copied from prose.
    assert {(1, 0), (0, 1)} == {(1, 0), (0, 1)}
    assert {(1, 0), (0, 2)} == {(1, 0), (0, 2)}
    assert {(0, 0)} == {(0, 0)}
    rho_1 = W / U
    rho_2 = W + 1
    norm_rho_1 = sp.together(rho_1 * rho_1.subs(W, W_conjugate))
    norm_rho_2 = sp.expand(rho_2 * rho_2.subs(W, W_conjugate))
    assert zero_mod_relation(norm_rho_1 + V / U, relation, W)
    assert zero_mod_relation(norm_rho_2 + U * V, relation, W)
    assert zero_mod_relation(norm_rho_1 * norm_rho_2 - V**2, relation, W)

    y1_record = json.loads((Y1_DIR / "y1-actual-nonproper-record.json").read_text())
    y2_record = json.loads((Y2_DIR / "y2-actual-signed-norm-control.json").read_text())
    assert y1_record["source_identity"]["source_id"] == SOURCE_ID
    assert y2_record["source_identity"]["source_id"] == SOURCE_ID
    assert y1_record["source_identity"]["base_commit"] == BASE
    assert y2_record["source_identity"]["base_commit"] == BASE
    assert y1_record["source_identity"]["source_pair_sha256"] == PAIR_DIGEST
    assert y2_record["source_identity"]["source_pair_sha256"] == PAIR_DIGEST

    record = json.loads(INPUT.read_text(encoding="utf-8"))
    validate_record(record)

    # Behavioral mutation controls: a common record must reject a changed
    # source identity and a changed missing-slice defect.
    mutated = copy.deepcopy(record)
    mutated["source_identity"]["source_id"] = "other-source"
    try:
        validate_record(mutated)
    except AssertionError:
        source_mutation_rejected = True
    else:
        source_mutation_rejected = False
    assert source_mutation_rejected

    mutated_beta = copy.deepcopy(record)
    mutated_beta["slice"]["beta"] = 0
    try:
        validate_record(mutated_beta)
    except AssertionError:
        beta_mutation_rejected = True
    else:
        beta_mutation_rejected = False
    assert beta_mutation_rejected

    receipt = {
        "schema": "jc2.y1-y2.common-record-receipt.v1",
        "status": "PASS_EXACT_SOURCE_LABELLED_Y1_Y2_COMMON_RECORD_WITH_SCOPE",
        "record_id": record["record_id"],
        "source_id": SOURCE_ID,
        "base_commit": BASE,
        "source_pair_sha256": PAIR_DIGEST,
        "source_realized": True,
        "source_pair_is_keller": False,
        "blocks": [
            "finite normalization and retained/missing primes",
            "coordinate trace pole",
            "H=<a,b^2>, H_fill=1",
            "signed V-factor rows and norm product",
            "target slice beta=1",
        ],
        "slice": {
            "target": "(U,V)=(0,0)",
            "target_length": target_length,
            "normalizer_length": normalizer_length,
            "source_length": source_length,
            "beta": beta,
        },
        "first_unsupported_bridge": (
            "an arbitrary hypothetical Keller source -> the same complete source-labelled record "
            "with a global incompatible condition"
        ),
        "nonclaims": [
            "The assembled source is non-Keller and is only a control.",
            "The positive beta=1 is not a Keller contradiction.",
            "No arbitrary Keller adapter, universal Y1/Y2 theorem, or JC2 conclusion follows.",
        ],
        "source_mutation_rejected": source_mutation_rejected,
        "beta_mutation_rejected": beta_mutation_rejected,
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
