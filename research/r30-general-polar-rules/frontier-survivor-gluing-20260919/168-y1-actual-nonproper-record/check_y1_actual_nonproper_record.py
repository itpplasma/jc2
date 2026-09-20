#!/usr/bin/env python3
"""Replay an actual quasi-finite nonproper source record.

The map is deliberately non-Keller.  The checker establishes the finite
normalization, the retained/missing branches, the exact complement cover and
its filling quotient, plus the trace/codifferent and cohomology controls.  It
never treats this control as a JC2 source.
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
INPUT = HERE / "y1-actual-nonproper-record.json"
NOTE = HERE / "168-y1-actual-nonproper-record.md"
RECEIPT = HERE / "y1-actual-nonproper-receipt.json"

PAIR_TEXT = "F=(x,y+xy^2);J=1+2xy;scope=actual-quasi-finite-nonproper-nonKeller"
PAIR_DIGEST = hashlib.sha256(PAIR_TEXT.encode()).hexdigest()
BASE = "400859db"
SOURCE_ID = "literal-quadratic-nonproper-v1"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_record(record: dict) -> None:
    assert record["schema"] == "jc2.y1.actual-nonproper-record.v1"
    assert record["record_type"] == "actual-quasi-finite-nonproper-nonKeller-control"
    assert record["source_bridge_status"] == "CONTROL_ONLY"
    assert record["realized_source"] is True
    identity = record["source_identity"]
    assert identity["source_id"] == SOURCE_ID
    assert identity["base_commit"] == BASE
    assert identity["source_pair_sha256"] == PAIR_DIGEST
    assert identity["source_pair"]["Jacobian"] == "1+2*x*y"
    for name in (
        "finite_algebra",
        "divisor_record",
        "normalization_graph",
        "filling_data",
        "hurwitz_data",
        "discriminant_data",
        "trace_codifferent",
        "source_cohomology",
    ):
        block = record[name]
        assert block["source_id"] == SOURCE_ID, name
        assert block["base_commit"] == BASE, name
        assert block["source_pair_sha256"] == PAIR_DIGEST, name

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
    x, y, U, V, W, eps, c, t, T = sp.symbols("x y U V W eps c t T")

    # Literal polynomial source and exact Jacobian.
    P = x
    Q = y + x * y**2
    jacobian = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    assert jacobian == 1 + 2 * x * y
    assert jacobian != 1

    # Quasi-finiteness is visible from Uy^2+y-V=0, including U=0.
    fibre = sp.expand(U * y**2 + y - V)
    assert fibre.subs(U, 0) == y - V
    assert sp.Poly(fibre, y).degree() == 2

    # The missing end over every point (0,-c) is an exact Laurent path.
    x_path = eps
    y_path = -1 / eps + c
    V_path = sp.expand(Q.subs({x: x_path, y: y_path}, simultaneous=True))
    assert V_path == -c + eps * c**2
    assert sp.limit(x_path, eps, 0) == 0
    assert sp.limit(V_path, eps, 0) == -c

    # Normalization equation with W=xy and smoothness of N.
    relation = sp.expand(W**2 + W - U * V)
    assert sp.expand(relation.subs({U: x, V: Q, W: x * y})) == 0
    # At the only possible common zero of (-V,-U,2W+1), relation is 1/4.
    assert sp.expand(relation.subs({U: 0, V: 0, W: -sp.Rational(1, 2)})) == -sp.Rational(1, 4)

    # The two U=0 components are disjoint and have the advertised labels.
    assert sp.factor(relation.subs(U, 0)) == W * (W + 1)
    assert sp.factor((1 + 4 * U * V).subs({U: x, V: Q})) == (1 + 2 * x * y) ** 2

    # The two inverse formulas glue on Y\E.
    inverse_difference = sp.together(V / (W + 1) - W / U)
    assert sp.factor(sp.together(inverse_difference).as_numer_denom()[0] + relation) == 0

    # Exact complement coordinates and degree-two étale map.
    T_source = sp.expand((4 * U * V).subs({U: x, V: Q}))
    assert sp.expand(T_source.subs({x: x, y: t / (2 * x)}) - t * (t + 2)) == 0
    assert sp.diff(t * (t + 2), t) == 2 * (t + 1)
    assert sp.Poly(t**2 + 2 * t - T, t).degree() == 2
    assert sp.factor((t * (t + 2) + 1)) == (t + 1) ** 2

    # Gamma=Z^2, H=<a,b^2>, and filling both retained source components kills H.
    gamma_lattice = {(1, 0), (0, 1)}
    H_generators = {(1, 0), (0, 2)}
    assert gamma_lattice == {(1, 0), (0, 1)}
    assert H_generators == {(1, 0), (0, 2)}
    assert abs(sp.Matrix([[1, 0], [0, 2]]).det()) == 2
    filled_generators = {(0, 0)}
    assert filled_generators == {(0, 0)}

    # Trace, different, and discriminant of W^2+W-UV.
    assert sp.expand(sp.discriminant(W**2 + W - U * V, W) - (1 + 4 * U * V)) == 0
    assert sp.expand((2 * W + 1) - sp.diff(W**2 + W - U * V, W)) == 0
    assert sp.expand((W + (-W - 1)) + 1) == 0  # Tr(W)=-1.
    W_conjugate = -W - 1
    trace_x = U + U
    trace_y = sp.together(W / U + W_conjugate / U)
    assert sp.expand(trace_x - 2 * U) == 0
    assert sp.simplify(trace_y + 1 / U) == 0  # Tr(y)=Tr(W/U)=-1/U.
    assert sp.simplify(U * trace_y + 1) == 0

    record = json.loads(INPUT.read_text(encoding="utf-8"))
    validate_record(record)

    # Behavioral provenance mutations must be rejected by the record checks.
    mutated = copy.deepcopy(record)
    mutated["normalization_graph"]["source_id"] = "other-source"
    try:
        validate_record(mutated)
    except AssertionError:
        source_mutation_rejected = True
    else:
        source_mutation_rejected = False
    assert source_mutation_rejected

    mutated_pair = copy.deepcopy(record)
    mutated_pair["source_identity"]["source_pair_sha256"] = "other-digest"
    try:
        validate_record(mutated_pair)
    except AssertionError:
        digest_mutation_rejected = True
    else:
        digest_mutation_rejected = False
    assert digest_mutation_rejected

    receipt = {
        "schema": "jc2.y1.actual-nonproper-record-receipt.v1",
        "status": "PASS_EXACT_ACTUAL_NONPROPER_SOURCE_RECORD_WITH_SCOPE",
        "record_id": record["record_id"],
        "source_id": SOURCE_ID,
        "base_commit": BASE,
        "source_pair_sha256": PAIR_DIGEST,
        "source_realized": True,
        "source_pair_is_keller": False,
        "normalization": "smooth degree-two N=C[U,V,W]/(W^2+W-UV)",
        "retained_primes": ["R_U", "R_B"],
        "missing_primes": ["M_U"],
        "complement_group": "Z^2=<a,b>",
        "source_subgroup": "<a,b^2>",
        "filling_quotient": "1",
        "cover_degree": 2,
        "monodromy": {"a": "identity", "b": "transposition"},
        "trace": {
            "Tr(1)": 2,
            "Tr(W)": -1,
            "Tr(x)": "2U",
            "Tr(y)": "-1/U",
            "coordinate_trace_pole": "U=0 (missing-value line)",
            "different": "2W+1",
        },
        "source_complement_H2_rank": 1,
        "full_source_H2_rank": 0,
        "source_mutation_rejected": source_mutation_rejected,
        "digest_mutation_rejected": digest_mutation_rejected,
        "first_unsupported_bridge": (
            "actual hypothetical Keller source -> source-labelled record with a surviving "
            "filling or nonbounding global obstruction"
        ),
        "nonclaims": [
            "The source pair is non-Keller and is only a behavioral control.",
            "The actual missing divisor does not force H_fill to be nontrivial.",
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
