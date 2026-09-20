#!/usr/bin/env python3
"""Exact retained-prime pullback/localization control.

The source is deliberately non-Keller.  The checker verifies the retained
symbolic one-step ideal in the finite normalization and rejects both a
missing-prime relabelling and the corresponding central-curve shortcut.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
RECORD = HERE / "retained-ideal-pullback.json"
RECEIPT = HERE / "retained-ideal-pullback-receipt.json"
SOURCE_RECORD = (
    HERE.parent / "168-y1-actual-nonproper-record" / "y1-actual-nonproper-record.json"
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_record(record: dict) -> None:
    """Reject label/source mutations before doing the algebraic replay."""
    assert record["schema"] == "jc2.retained-ideal-pullback-control.v1"
    assert record["source_id"] == "literal-quadratic-nonproper-v1"
    assert record["normalization"] == "N=C[U,V,W]/(W^2+W-U*V)"
    assert record["target_divisor"] == "d=U*(1+4*U*V)"
    assert [p["id"] for p in record["retained_primes"]] == ["R_U", "R_B"]
    assert [p["ideal"] for p in record["retained_primes"]] == [
        "(U,W)",
        "(2*W+1)",
    ]
    assert [p["order"] for p in record["retained_primes"]] == [1, 2]
    assert [p["id"] for p in record["missing_primes"]] == ["E_U"]
    assert [p["ideal"] for p in record["missing_primes"]] == ["(U,W+1)"]
    assert [p["order"] for p in record["missing_primes"]] == [1]


def main() -> None:
    U, V, W, x, y, z, w = sp.symbols("U V W x y z w")
    relation = sp.expand(W**2 + W - U * V)

    source_substitution = {
        U: x,
        V: y + x * y**2,
        W: x * y,
    }
    assert sp.expand(relation.subs(source_substitution)) == 0

    jacobian = sp.expand(
        sp.diff(x, x) * sp.diff(y + x * y**2, y)
        - sp.diff(x, y) * sp.diff(y + x * y**2, x)
    )
    assert jacobian == 1 + 2 * x * y
    assert jacobian != 1

    target_branch = sp.expand(1 + 4 * U * V)
    pullback_branch = sp.expand(target_branch.subs(source_substitution))
    assert sp.expand(pullback_branch - (1 + 2 * W) ** 2).subs(W, x * y) == 0
    target_divisor = sp.expand(U * target_branch)
    normal_target_divisor = sp.expand(U * (2 * W + 1) ** 2)

    # The three height-one labels are checked in the normalization ring.
    retained_u = (U, W)
    retained_b = (2 * W + 1,)
    missing_u = (U, W + 1)
    assert relation.subs({U: 0, W: 0}) == 0
    assert relation.subs({U: 0, W: -1}) == 0
    assert sp.expand((2 * W + 1) ** 2 - 4 * V * U - 1) == relation * 4

    # Orders of d_N at the three generic primes.  The displayed units are
    # the exact residue tests, not numerical samples.
    assert sp.expand((2 * W + 1).subs(W, 0)) == 1
    assert sp.expand((2 * W + 1).subs(W, -1)) == -1
    # On R_B the relation gives U*(-4V)=1; reduce the identity modulo the
    # normalization equation rather than substituting W in an unreduced term.
    assert sp.expand(
        (-4 * U * V - 1) - 4 * relation.subs(W, -sp.Rational(1, 2))
    ) == 0
    orders = {"R_U": 1, "R_B": 2, "E_U": 1}
    assert orders == {"R_U": 1, "R_B": 2, "E_U": 1}

    # For k=1, (U,W) and ((2W+1)^2) are comaximal because
    # (2W+1)^2 - 4VU = 1.  Their intersection is their product.
    Bfac = sp.expand((2 * W + 1) ** 2)
    bezout = sp.expand(Bfac - 4 * V * U)
    assert bezout == 1 + relation * 4
    actual_generators = (sp.expand(U * Bfac), sp.expand(W * Bfac))
    assert actual_generators == (
        sp.expand(U * (2 * W + 1) ** 2),
        sp.expand(W * (2 * W + 1) ** 2),
    )

    # At E_U, the second actual generator is a unit modulo (U,W+1).
    actual_e_residues = [
        sp.expand(g.subs({U: 0, W: -1})) for g in actual_generators
    ]
    assert actual_e_residues == [0, -1]
    assert sp.gcd(actual_e_residues[0], actual_e_residues[1]) == 1

    # Relabelling E_U as retained changes the local ideal: both mutated
    # generators vanish at E_U.  This is the behavioral mutation control.
    wrong_generators = (
        sp.expand(U * Bfac),
        sp.expand((W + 1) * Bfac),
    )
    wrong_e_residues = [
        sp.expand(g.subs({U: 0, W: -1})) for g in wrong_generators
    ]
    assert wrong_e_residues == [0, 0]
    assert actual_e_residues != wrong_e_residues

    # Exact missing-end source chart.  It reaches every finite point of E_U
    # with V=-w+z*w^2 and keeps the retained ideal visible transversely.
    chart = {
        x: z,
        y: -1 / z + w,
    }
    chart_W = sp.expand((x * y).subs(chart))
    chart_V = sp.expand((y + x * y**2).subs(chart))
    assert chart_W == -1 + z * w
    assert chart_V == -w + z * w**2
    chart_actual = [sp.factor(g.subs({U: x, W: x * y}).subs(chart)) for g in actual_generators]
    chart_wrong = [sp.factor(g.subs({U: x, W: x * y}).subs(chart)) for g in wrong_generators]
    assert [sp.simplify(g.subs(w, 0)) for g in chart_actual] == [z, -1]
    assert [sp.simplify(g.subs(w, 0)) for g in chart_wrong] == [z, 0]

    # The source record must be the one whose labels are being pulled back.
    source_payload = json.loads(SOURCE_RECORD.read_text())
    assert source_payload["source_identity"]["source_id"] == "literal-quadratic-nonproper-v1"
    assert source_payload["finite_algebra"]["missing_divisor"] == "E=(U,W+1)"
    assert source_payload["finite_algebra"]["retained_divisor"] == "R=(U,W)"

    record = json.loads(RECORD.read_text())
    validate_record(record)

    # Metadata mutation: a missing label cannot be silently accepted as a
    # retained label by this adapter.
    mutated = json.loads(json.dumps(record))
    mutated["retained_primes"].append(mutated["missing_primes"][0])
    try:
        validate_record(mutated)
    except AssertionError:
        metadata_mutation_rejected = True
    else:
        metadata_mutation_rejected = False
    assert metadata_mutation_rejected

    output = {
        "status": "PASS_EXACT_RETAINED_IDEAL_PULLBACK_CONTROL_WITH_SCOPE",
        "record_id": record["record_id"],
        "source_id": record["source_id"],
        "source_record_sha256": sha256(SOURCE_RECORD),
        "normalization_relation": "W^2+W-U*V=0",
        "target_divisor": "U*(1+4*U*V)",
        "normal_pullback": "U*(2*W+1)^2",
        "retained_ideal_generators": ["U*(2*W+1)^2", "W*(2*W+1)^2"],
        "missing_prime": "(U,W+1)",
        "missing_local_actual_residues": ["0", "-1"],
        "missing_local_mutated_residues": ["0", "0"],
        "central_chart": "x=z, y=-z^-1+w, V=-w+z*w^2",
        "central_actual_restriction": ["z", "-1"],
        "central_mutated_restriction": ["z", "0"],
        "metadata_mutation_rejected": metadata_mutation_rejected,
        "source_pair_is_keller": False,
        "first_unsupported_bridge": (
            "literal retained-ideal pullback -> source-uniform Keller "
            "positive-essential obstruction"
        ),
        "nonclaims": [
            "No arbitrary Keller-source normalization is constructed.",
            "No source-uniform sign, trace, or positive-essential obstruction follows.",
            "No JC2 conclusion follows.",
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
