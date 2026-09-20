#!/usr/bin/env python3
"""Replay the reviewed SC-3 source/target cohomology chain.

This is an integration checker, not a new source-uniform theorem.  It joins
the exact quadratic-net, field-trace, normalized-residue, and tube-period
receipts and independently reconstructs the displayed rational identities.
The final source-labelled transfer is deliberately recorded as open.
"""

from __future__ import annotations

import copy
import hashlib
import json
import platform
import time
from pathlib import Path
from typing import Any

import sympy as sp


HERE = Path(__file__).resolve().parent
RECORD = HERE / "sc3-cohomology-record.json"
NOTE = HERE / "172-sc3-cohomology-record.md"
RECEIPT = HERE / "sc3-cohomology-record-receipt.json"

INPUTS = {
    "quadratic_net": HERE.parent / "07-sc3-quadratic-net-replay" / "sc3-quadratic-net-replay.json",
    "field_trace": HERE.parent / "08-sc3-trace-replay" / "sc3-trace-replay.json",
    "residue": HERE.parent / "09-sc3-target-residue-audit" / "sc3-target-residue-audit.json",
    "tube": HERE.parent / "10-sc3-target-tube-period" / "sc3-target-tube-period.json",
}
EXPECTED_PACKET = "7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def zero(expr: sp.Expr, label: str) -> None:
    if sp.expand(expr) != 0:
        raise AssertionError(f"{label}: expected zero, got {sp.factor(expr)}")


def parse(expr: str, symbols: dict[str, sp.Symbol]) -> sp.Expr:
    return sp.sympify(expr.replace("^", "**"), locals=symbols)


def validate(record: dict[str, Any], inputs: dict[str, dict[str, Any]]) -> None:
    assert record["schema"] == "jc2.sc3.cohomology-record.v1"
    assert record["status"] == "PASS_EXACT_SC3_SOURCE_TARGET_COHOMOLOGY_RECORD_WITH_SCOPE"
    assert record["source_scope"] == "Kulikov quadratic-net control only"
    assert record["source_A2_status"] == "NOT_ESTABLISHED"
    assert record["source_to_target_transfer_status"] == "OPEN"
    assert record["second_chart_status"] == "OPEN"

    for name, data in inputs.items():
        assert data["packet_sha256"] == EXPECTED_PACKET, name
        assert data["packet_sha256"] == record["packet_sha256"], name
    assert inputs["quadratic_net"]["schema"] == "jc2.sc3.quadratic-net-replay.v1"
    assert inputs["field_trace"]["schema"] == "jc2.sc3.field-trace-replay.v1"
    assert inputs["residue"]["schema"] == "jc2.sc3.target-residue-audit.v1"
    assert inputs["tube"]["schema"] == "jc2.sc3.target-tube-period.v1"
    assert inputs["quadratic_net"]["status"] == "PASS_EXACT_SC3_REPLAY"
    assert inputs["field_trace"]["status"] == "PASS_EXACT_FIELD_TRACES_WITH_TARGET_POLE"
    assert inputs["residue"]["status"] == "PASS_EXACT_NORMALIZED_RESIDUES_WITH_SCOPE"
    assert inputs["tube"]["status"] == "PASS_EXACT_TUBE_PERIOD_CERTIFICATE"

    U, V, t = sp.symbols("U V t")
    symbols = {"U": U, "V": V, "t": t}
    delta = sp.expand(
        U**4 + 8 * U**3 * V - 2 * U**3 + 24 * U**2 * V**2
        - 6 * U**2 * V + U**2 + 8 * U * V**3 - 2 * U * V
        + 4 * V**4 - 4 * V**3 + V**2
    )
    E = sp.expand(2 * t**4 - 4 * t**3 + 6 * t**2 - 2 * t + 1)
    U_t = sp.cancel((t - 1) ** 2 / E)
    V_t = sp.cancel(t**2 * (t - 1) ** 2 / E)
    zero(sp.together(delta.subs({U: U_t, V: V_t})), "Delta normalization")
    assert sp.gcd(sp.Poly(E, t), sp.Poly(sp.diff(E, t), t)).degree() == 0
    for power in range(3):
        assert sp.gcd(sp.Poly(E, t), sp.Poly(t**power, t)).degree() == 0

    traces = inputs["field_trace"]["traces"]
    numerators = [
        18 * U * (U + 2 * V - 1),
        9 * (U**2 + 6 * U * V - U + 2 * V**2 - V),
        18 * V * (U + 2 * V - 1),
    ]
    assert len(traces) == 3
    assert inputs["field_trace"]["trace_numerator_gcds"] == ["1", "1", "1"]
    for index, (text, numerator) in enumerate(zip(traces, numerators)):
        actual = parse(text, symbols)
        expected = sp.cancel(numerator / delta)
        zero(sp.together(actual - expected), f"trace_{index + 1}")
        assert sp.gcd(sp.Poly(numerator, U, V), sp.Poly(delta, U, V)).is_ground

    normalization = inputs["residue"]["normalization"]
    assert normalization["E"] == str(E)
    assert sp.cancel(parse(normalization["U"], symbols) - U_t) == 0
    assert sp.cancel(parse(normalization["V"], symbols) - V_t) == 0
    expected_residues = [sp.cancel(-9 * t**index / E) for index in range(3)]
    assert inputs["residue"]["residues"] == [str(item) for item in expected_residues]
    assert inputs["tube"]["normalized_residues"] == [str(item) for item in expected_residues]

    period_denominator = sp.factor(sp.diff(E, t))
    expected_periods = [sp.factor(-9 * t**index / period_denominator) for index in range(3)]
    actual_periods = [parse(value, symbols) for value in inputs["tube"]["tube_period_coefficients"]]
    for index, (actual, expected) in enumerate(zip(actual_periods, expected_periods)):
        zero(sp.together(actual - expected), f"tube_period_{index + 1}")
        assert sp.gcd(sp.Poly(t**index, t), sp.Poly(E, t)).degree() == 0

    scope = inputs["quadratic_net"]["scope"]
    assert scope["lambda"] == "-54"
    assert inputs["quadratic_net"]["checks"]["b_omega_equals_lambda_beta"] == ["0", "0", "0"]
    assert record["source_class_count"] == 3
    assert record["target_period_count"] == 3
    assert record["target_end_count"] == 4
    assert record["source_classes"] == ["b_1", "b_2", "b_3"]
    assert record["target_classes"] == ["omega_1", "omega_2", "omega_3"]


def main() -> None:
    started = time.monotonic()
    record = json.loads(RECORD.read_text(encoding="utf-8"))
    inputs = {name: json.loads(path.read_text(encoding="utf-8")) for name, path in INPUTS.items()}
    validate(record, inputs)

    mutated = copy.deepcopy(record)
    mutated["source_to_target_transfer_status"] = "CLOSED"
    try:
        validate(mutated, inputs)
    except AssertionError:
        transfer_mutation_rejected = True
    else:
        transfer_mutation_rejected = False
    assert transfer_mutation_rejected

    mutated_input = copy.deepcopy(inputs["tube"])
    mutated_input["tube_period_coefficients"][0] = "0"
    mutated_inputs = dict(inputs)
    mutated_inputs["tube"] = mutated_input
    try:
        validate(record, mutated_inputs)
    except (AssertionError, sp.SympifyError):
        period_mutation_rejected = True
    else:
        period_mutation_rejected = False
    assert period_mutation_rejected

    receipt = {
        "schema": "jc2.sc3.cohomology-record-receipt.v1",
        "status": "PASS_EXACT_SC3_SOURCE_TARGET_COHOMOLOGY_RECORD_WITH_SCOPE",
        "record_id": record["record_id"],
        "packet_sha256": record["packet_sha256"],
        "input_sha256": {name: sha256(path) for name, path in INPUTS.items()},
        "record_sha256": sha256(RECORD),
        "note_sha256": sha256(NOTE),
        "source_class_count": record["source_class_count"],
        "target_period_count": record["target_period_count"],
        "target_end_count": record["target_end_count"],
        "transfer_mutation_rejected": transfer_mutation_rejected,
        "period_mutation_rejected": period_mutation_rejected,
        "first_unsupported_bridge": "Kulikov source H2 class -> source-labelled class surviving a general Keller target transfer",
        "nonclaims": record["nonclaims"],
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
