#!/usr/bin/env python3
"""Exact second-chart adapter for the SC-3 quadratic-net trace packet.

The dense trace replay uses a=x-1 != 0 and t=(y-1)/a.  This checker
homogenizes the cubic slope equation, identifies its t=infinity root over
L=4U+2V-1=0, and computes the limiting source sections on the a=0 chart.
It is an instance-level fiber adapter; it is not a source-uniform theorem.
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
RECORD = HERE / "sc3-second-chart.json"
NOTE = HERE / "174-sc3-second-chart-adapter.md"
RECEIPT = HERE / "sc3-second-chart-receipt.json"
TRACE_JSON = HERE.parent / "08-sc3-trace-replay" / "sc3-trace-replay.json"
PACKET_REL = (
    "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/"
    "07-strong-global-control-and-second-cohomology.md"
)
PACKET_SHA256 = "7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def zero(expr: sp.Expr, label: str) -> None:
    if sp.expand(expr) != 0:
        raise AssertionError(f"{label}: expected zero, got {sp.factor(expr)}")


def validate(record: dict[str, Any], trace: dict[str, Any]) -> None:
    assert record["schema"] == "jc2.sc3.second-chart-adapter.v1"
    assert record["status"] == "PASS_EXACT_SC3_SECOND_CHART_ADAPTER_WITH_SCOPE"
    assert record["packet_sha256"] == PACKET_SHA256
    assert trace["schema"] == "jc2.sc3.field-trace-replay.v1"
    assert trace["status"] == "PASS_EXACT_FIELD_TRACES_WITH_TARGET_POLE"
    assert trace["packet_sha256"] == PACKET_SHA256
    assert record["source_scope"] == "displayed quadratic-net/Kulikov instance"
    assert record["source_A2_status"] == "NOT_ESTABLISHED"
    assert record["source_uniform_status"] == "OPEN"

    U, V, A, B, t, z = sp.symbols("U V A B t z")
    q = 3 * A * (2 * A * t**2 - 2 * A * t + A - 2)
    r = A**2 * (A * t**2 + A * t + 2 * t**2 - 2 * t + 2)
    q_ab = sp.expand(q.subs(t, B / A))
    r_ab = sp.expand(r.subs(t, B / A))
    zero(q_ab - 3 * (A**2 - 2 * A * B - 2 * A + 2 * B**2), "q on a=0 chart")
    zero(r_ab - (A**2 * B + 2 * A**2 + A * B**2 - 2 * A * B + 2 * B**2), "r on a=0 chart")

    q1_ab = 3 * A**2 - A * B + 4 * A - 2 * B
    q2_ab = -A * B - 2 * A + 3 * B**2 + 4 * B
    q_affine_ab = 3 * (A**2 - 2 * A * B - 2 * A + 2 * B**2)
    zero(q_ab - q_affine_ab, "affine q reconstruction")
    zero(sp.cancel(sp.limit(q1_ab / q_affine_ab, A, 0)) - (-1 / (3 * B)), "U on a=0 chart")
    zero(sp.cancel(sp.limit(q2_ab / q_affine_ab, A, 0)) - ((3 * B + 4) / (6 * B)), "V on a=0 chart")

    U_b = -sp.Rational(1, 3) / B
    V_b = (3 * B + 4) / (6 * B)
    L = 4 * U + 2 * V - 1
    zero(L.subs({U: U_b, V: V_b}), "boundary target line")
    zero(V_b - (sp.Rational(1, 2) - 2 * U_b), "boundary target parametrization")

    c6 = (
        4 * U * t**3 - 3 * U * t**2 + 3 * U * t - U
        + 2 * V * t**3 - 6 * V * t**2 + 6 * V * t - 5 * V
        - t**3 + 3 * t**2 - 3 * t + 1
    )
    c_h = sp.expand(z**3 * c6.subs(t, 1 / z))
    expected_h = (
        -U * z**3 + 3 * U * z**2 - 3 * U * z + 4 * U
        - 5 * V * z**3 + 6 * V * z**2 - 6 * V * z + 2 * V
        + z**3 - 3 * z**2 + 3 * z - 1
    )
    zero(c_h - expected_h, "homogenized slope cubic")
    zero(c_h.subs(z, 0) - L, "infinity coefficient")
    c_h_on_line = sp.factor(c_h.subs(V, (1 - 4 * U) / 2))
    residual = sp.factor((sp.Rational(2, 3) * c_h_on_line / z))
    expected_residual = sp.expand((6 * U - 1) * z**2 - 6 * U * z + 6 * U)
    zero(residual - expected_residual, "finite residual quadratic")
    assert sp.factor(c_h_on_line) == sp.factor(sp.Rational(3, 2) * z * expected_residual)

    b1 = A**2 * q_ab**2 / r_ab**2
    b2 = A * B * q_ab**2 / r_ab**2
    b3 = B**2 * q_ab**2 / r_ab**2
    limits = [sp.factor(sp.limit(item, A, 0)) for item in (b1, b2, b3)]
    expected_limits = [sp.Integer(0), sp.Integer(0), 9 * B**2]
    for index, (actual, expected) in enumerate(zip(limits, expected_limits), start=1):
        zero(actual - expected, f"b_{index} a=0 limit")
    zero(expected_limits[2].subs(B, -1 / (3 * U)) - 1 / U**2, "b_3 target form")

    assert record["boundary_target_line"] == "4U+2V-1=0"
    assert record["infinity_root"] == "z=0 (t=infinity)"
    assert record["section_limits"] == ["b_1=0", "b_2=0", "b_3=9B^2=U^{-2}"]


def main() -> None:
    started = time.monotonic()
    record = json.loads(RECORD.read_text(encoding="utf-8"))
    trace = json.loads(TRACE_JSON.read_text(encoding="utf-8"))
    validate(record, trace)

    mutated = copy.deepcopy(record)
    mutated["boundary_target_line"] = "4U+2V=0"
    try:
        validate(mutated, trace)
    except AssertionError:
        line_mutation_rejected = True
    else:
        line_mutation_rejected = False
    assert line_mutation_rejected

    mutated_section = copy.deepcopy(record)
    mutated_section["section_limits"][2] = "b_3=0"
    try:
        validate(mutated_section, trace)
    except AssertionError:
        section_mutation_rejected = True
    else:
        section_mutation_rejected = False
    assert section_mutation_rejected

    receipt = {
        "schema": "jc2.sc3.second-chart-adapter-receipt.v1",
        "status": "PASS_EXACT_SC3_SECOND_CHART_ADAPTER_WITH_SCOPE",
        "record_id": record["record_id"],
        "packet_sha256": record["packet_sha256"],
        "trace_json_sha256": sha256(TRACE_JSON),
        "record_sha256": sha256(RECORD),
        "note_sha256": sha256(NOTE),
        "line_mutation_rejected": line_mutation_rejected,
        "section_mutation_rejected": section_mutation_rejected,
        "first_unsupported_bridge": "instance second-chart adapter -> source-uniform trace/cohomology transfer for an actual polynomial A2 Keller source",
        "nonclaims": record["nonclaims"],
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
