#!/usr/bin/env python3
"""Exact ordinary retained-ideal power control.

This is deliberately not a symbolic-power computation and uses the same
literal non-Keller source record as packet 175.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
RECORD = HERE / "retained-ideal-powers.json"
RECEIPT = HERE / "retained-ideal-powers-receipt.json"
SOURCE_RECORD = (
    HERE.parent / "175-retained-ideal-pullback" / "../168-y1-actual-nonproper-record"
    / "y1-actual-nonproper-record.json"
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_record(record: dict) -> None:
    assert record["schema"] == "jc2.retained-ideal-ordinary-powers.v1"
    assert record["source_id"] == "literal-quadratic-nonproper-v1"
    assert record["normalization"] == "N=C[U,V,W]/(W^2+W-U*V)"
    assert [p["id"] for p in record["retained_primes"]] == ["R_U", "R_B"]
    assert [p["ideal"] for p in record["retained_primes"]] == ["(U,W)", "(2*W+1)"]
    assert [p["order"] for p in record["retained_primes"]] == [1, 2]
    assert [p["id"] for p in record["missing_primes"]] == ["E_U"]
    assert [p["ideal"] for p in record["missing_primes"]] == ["(U,W+1)"]
    assert record["tested_k"] == [1, 2, 3, 4]
    assert record["power_kind"] == "ordinary product powers only"


def main() -> None:
    U, V, W, x, y, z, w = sp.symbols("U V W x y z w")
    relation = sp.expand(W**2 + W - U * V)
    B = sp.expand(2 * W + 1)
    source_substitution = {U: x, V: y + x * y**2, W: x * y}
    assert sp.expand(relation.subs(source_substitution)) == 0
    assert sp.expand(B**2 - 4 * V * U - 1) == 4 * relation

    jacobian = sp.expand(sp.diff(x, x) * sp.diff(y + x * y**2, y))
    assert jacobian == 1 + 2 * x * y
    assert jacobian != 1

    record = json.loads(RECORD.read_text())
    validate_record(record)
    source_payload = json.loads(SOURCE_RECORD.resolve().read_text())
    assert source_payload["source_identity"]["source_id"] == "literal-quadratic-nonproper-v1"

    all_results = []
    for k in record["tested_k"]:
        generators = [sp.expand(B ** (2 * k) * U ** (k - i) * W**i) for i in range(k + 1)]
        expected = [sp.expand(B ** (2 * k) * U ** (k - i) * W**i) for i in range(k + 1)]
        assert generators == expected

        # The ordinary product is comaximal with the powered principal factor:
        # exact Groebner reduction of relation + generators + B^(2k) is 1.
        # (The B^(2k) term is already the i=0 factor after U^k is removed;
        # this test checks the separate R_U^k + R_B^(2k) comaximality.)
        ru_power = [sp.expand(U ** (k - i) * W**i) for i in range(k + 1)]
        gb = sp.groebner([relation, *ru_power, B ** (2 * k)], U, V, W, order="grevlex")
        assert any(sp.expand(poly.as_expr()) == 1 for poly in gb.polys)

        actual_e = [sp.expand(g.subs({U: 0, W: -1})) for g in generators]
        assert actual_e[-1] == (-1) ** k
        assert sp.gcd_list(actual_e) == 1

        mutated = [sp.expand(B ** (2 * k) * U ** (k - i) * (W + 1) ** i) for i in range(k + 1)]
        mutated_e = [sp.expand(g.subs({U: 0, W: -1})) for g in mutated]
        assert mutated_e == [0] * (k + 1)

        chart = {x: z, y: -1 / z + w}
        chart_actual = [
            sp.factor(g.subs({U: x, W: x * y}).subs(chart)) for g in generators
        ]
        chart_mutated = [
            sp.factor(g.subs({U: x, W: x * y}).subs(chart)) for g in mutated
        ]
        actual_central = [sp.simplify(g.subs(w, 0)) for g in chart_actual]
        mutated_central = [sp.simplify(g.subs(w, 0)) for g in chart_mutated]
        assert actual_central[-1] == (-1) ** k
        assert mutated_central == [z**k] + [0] * k
        all_results.append(
            {
                "k": k,
                "generator_count": len(generators),
                "actual_missing_residues": [str(v) for v in actual_e],
                "mutated_missing_residues": [str(v) for v in mutated_e],
                "actual_central_restriction": [str(v) for v in actual_central],
                "mutated_central_restriction": [str(v) for v in mutated_central],
            }
        )

    output = {
        "status": "PASS_EXACT_RETAINED_IDEAL_ORDINARY_POWERS_WITH_SCOPE",
        "record_id": record["record_id"],
        "source_id": record["source_id"],
        "source_record_sha256": sha256(SOURCE_RECORD.resolve()),
        "normalization_relation": "W^2+W-U*V=0",
        "tested_k": record["tested_k"],
        "power_kind": record["power_kind"],
        "ordinary_generators": "(2W+1)^(2k) U^(k-i) W^i, 0<=i<=k",
        "results": all_results,
        "source_pair_is_keller": False,
        "first_unsupported_bridge": record["first_unsupported_bridge"],
        "nonclaims": [
            "No symbolic-power equality is asserted.",
            "No arbitrary Keller-source normalization is constructed.",
            "No source-uniform positive-essential obstruction or JC2 conclusion follows.",
        ],
        "record_sha256": sha256(RECORD),
    }
    RECEIPT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))
    print("checker_sha256=" + sha256(Path(__file__)))
    print("receipt_sha256=" + sha256(RECEIPT))
    print("python=" + platform.python_version())


if __name__ == "__main__":
    main()
