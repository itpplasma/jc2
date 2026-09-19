#!/usr/bin/env python3
"""Validate the shared Y1 missing-divisor record interface.

The fixture is intentionally synthetic.  This checker validates provenance
and cross-lane identity; it does not establish that the record comes from a
Keller map or that any listed divisor is geometrically realized.
"""
from __future__ import annotations

import copy
import hashlib
import json
import platform
import sys
import time
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
INPUT = HERE / "y1-common-record.json"
NOTE = HERE / "155-y1-common-record.md"
RECEIPT = HERE / "y1-common-record-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message: str) -> None:
    raise AssertionError(message)


def validate(record: dict[str, Any]) -> None:
    assert record["schema"] == "jc2.y1.common-missing-record.v1"
    assert record["record_type"] == "synthetic-interface-control"
    assert record["source_bridge_status"] == "MISSING"
    assert record["realized_source"] is False

    identity = record["source_identity"]
    source_id = identity["source_id"]
    base_commit = identity["base_commit"]
    pair_digest = identity["source_pair_sha256"]
    assert source_id and base_commit and pair_digest
    assert identity["source_pair"]["Jacobian"] == "1"

    provenance = {
        "source_id": source_id,
        "base_commit": base_commit,
        "source_pair_sha256": pair_digest,
    }

    required_blocks = (
        "finite_algebra",
        "divisor_record",
        "normalization_graph",
        "filling_data",
        "hurwitz_data",
        "discriminant_data",
        "trace_codifferent",
        "source_cohomology",
    )
    assert all(block in record for block in required_blocks)
    for block_name in required_blocks:
        block = record[block_name]
        for field, expected in provenance.items():
            assert block[field] == expected, (block_name, field, block.get(field))

    divisor = record["divisor_record"]
    retained = divisor["retained_primes"]
    missing = divisor["missing_primes"]
    assert retained and missing
    ids = [item["id"] for item in retained + missing]
    assert len(ids) == len(set(ids))
    for item in retained + missing:
        assert item["source_id"] == source_id
        assert item["target_component"]
        assert int(item["valuation"]) > 0
        assert item["normalization_vertex"]
        assert item["based_meridian"]
    assert {item["id"] for item in retained} == {"R1"}
    assert {item["id"] for item in missing} == {"M1"}

    graph = record["normalization_graph"]
    vertex_ids = {vertex["id"] for vertex in graph["vertices"]}
    assert vertex_ids == {"v_R1", "v_M1", "v_inf"}
    for vertex in graph["vertices"]:
        assert vertex["source_id"] == source_id
    assert graph["infinity_vertices"] == ["v_inf"]
    for edge in graph["edges"]:
        assert edge["source_id"] == source_id
        assert edge["from"] in vertex_ids and edge["to"] in vertex_ids

    filling = record["filling_data"]
    assert filling["based_retained_meridians"] == ["m_R1"]
    assert filling["infinity_relations"]
    assert filling["Gamma"] and filling["H"] and filling["H_fill"]

    hurwitz = record["hurwitz_data"]
    assert hurwitz["basis"] and hurwitz["paths"]
    assert len(hurwitz["Q"]) == 1 and len(hurwitz["Q"][0]) == 2
    assert int(hurwitz["transport_rank"]) >= 0

    discriminant = record["discriminant_data"]
    assert discriminant["critical_values"]
    assert discriminant["same_value_groups"]
    assert set(discriminant["boundary_degree"]) == {"R1", "M1"}

    trace = record["trace_codifferent"]
    assert trace["trace_generators"]
    assert trace["codifferent_inclusion"]

    cohomology = record["source_cohomology"]
    assert cohomology["classes"] and cohomology["target_cycles"]
    assert cohomology["transfer_status"] == "OPEN"

    # Check every explicit nested source label, including future extensions.
    def walk(value: Any) -> None:
        if isinstance(value, dict):
            if "source_id" in value:
                for field, expected in provenance.items():
                    assert value[field] == expected, (field, value.get(field))
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    walk(record)
    assert base_commit == "15a44ffeafc34793bec6b034eb6fe3ecab99ff94"


def main() -> None:
    started = time.monotonic()
    record = json.loads(INPUT.read_text(encoding="utf-8"))
    validate(record)

    mutated = copy.deepcopy(record)
    mutated["normalization_graph"]["vertices"][0]["source_id"] = "other-source"
    try:
        validate(mutated)
    except AssertionError:
        mutation_rejected = True
    else:
        mutation_rejected = False
    assert mutation_rejected

    mutated_base = copy.deepcopy(record)
    mutated_base["hurwitz_data"]["base_commit"] = "other-base"
    try:
        validate(mutated_base)
    except AssertionError:
        base_mutation_rejected = True
    else:
        base_mutation_rejected = False
    assert base_mutation_rejected

    mutated_digest = copy.deepcopy(record)
    mutated_digest["trace_codifferent"]["source_pair_sha256"] = "other-digest"
    try:
        validate(mutated_digest)
    except AssertionError:
        digest_mutation_rejected = True
    else:
        digest_mutation_rejected = False
    assert digest_mutation_rejected

    receipt = {
        "schema": "jc2.y1.common-missing-record-receipt.v1",
        "status": "PASS_EXACT_Y1_COMMON_RECORD_INTERFACE_WITH_SCOPE",
        "record_id": record["record_id"],
        "record_type": record["record_type"],
        "source_bridge_status": record["source_bridge_status"],
        "realized_source": record["realized_source"],
        "source_id": record["source_identity"]["source_id"],
        "base_commit": record["source_identity"]["base_commit"],
        "required_blocks": [
            "finite_algebra",
            "divisor_record",
            "normalization_graph",
            "filling_data",
            "hurwitz_data",
            "discriminant_data",
            "trace_codifferent",
            "source_cohomology",
        ],
        "retained_prime_count": len(record["divisor_record"]["retained_primes"]),
        "missing_prime_count": len(record["divisor_record"]["missing_primes"]),
        "mutation_rejected": mutation_rejected,
        "base_mutation_rejected": base_mutation_rejected,
        "digest_mutation_rejected": digest_mutation_rejected,
        "first_unsupported_bridge": "actual hypothetical Keller source -> complete source-labelled common record",
        "nonclaims": [
            "The fixture is not an actual Keller source.",
            "The formal retained/missing labels are not geometric evidence.",
            "No filling, Hurwitz, trace, cohomology or JC2 contradiction follows.",
        ],
        "input_sha256": sha256(INPUT),
        "note_sha256": sha256(NOTE),
        "python": sys.version,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(receipt["status"])


if __name__ == "__main__":
    main()
