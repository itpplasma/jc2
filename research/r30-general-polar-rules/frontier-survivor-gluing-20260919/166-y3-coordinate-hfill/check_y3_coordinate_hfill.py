#!/usr/bin/env python3
"""Exact bounded H_fill computation for the coordinate-Kummer source.

This is a source-labelled control for H=<a^3,b>, expressed in its own
free-abelian basis (alpha,beta).  It computes relation ranks/invariants and
checks which relations kill two explicit finite cyclic quotients.  It is not
a Keller-source or universal filling solver.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
from pathlib import Path


HERE = Path(__file__).resolve().parent
NOTE = HERE / "166-y3-coordinate-hfill.md"
RECEIPT = HERE / "y3-coordinate-hfill-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


RELATIONS = {
    "E_P": (1, 0),
    "E_Q": (0, 1),
    "infinity": (-1, -1),
}


def smith_invariants(rows: list[tuple[int, int]]) -> tuple[int, int, int]:
    """Return (free_rank, d1, d2) for Z^2 / span(rows)."""
    if not rows:
        return (2, 1, 1)
    gcd_entries = 0
    for row in rows:
        for entry in row:
            gcd_entries = math.gcd(gcd_entries, abs(entry))
    rank = 0
    determinant = 0
    if any(row != (0, 0) for row in rows):
        rank = 1
    if len(rows) >= 2:
        for i in range(len(rows)):
            for j in range(i + 1, len(rows)):
                determinant = max(
                    determinant,
                    abs(rows[i][0] * rows[j][1] - rows[i][1] * rows[j][0]),
                )
        if determinant:
            rank = 2
    if rank == 1:
        return (1, gcd_entries or 1, 1)
    if rank == 2:
        d1 = gcd_entries or 1
        return (0, d1, determinant // d1)
    return (2, 1, 1)


def quotient_description(rows: list[tuple[int, int]]) -> dict[str, object]:
    free_rank, d1, d2 = smith_invariants(rows)
    torsion = []
    for value in (d1, d2):
        if value > 1:
            torsion.append(value)
    return {
        "free_rank": free_rank,
        "smith_nonunit_invariants": torsion,
        "trivial": free_rank == 0 and not torsion,
    }


def cyclic_value(vector: tuple[int, int], image: tuple[int, int], modulus: int) -> int:
    return (vector[0] * image[0] + vector[1] * image[1]) % modulus


def main() -> None:
    # The supplied cover is (x,y)->(x^3,y), so H has basis alpha=a^3,beta=b.
    source_pair = {"P": "x^3", "Q": "y", "jacobian": "3*x^2", "keller": False}
    assert source_pair["jacobian"] != "1"
    assert RELATIONS["E_P"] == (1, 0)
    assert RELATIONS["E_Q"] == (0, 1)
    assert RELATIONS["infinity"] == (-1, -1)

    subsets = [
        (),
        ("E_P",),
        ("E_Q",),
        ("E_P", "E_Q"),
        ("E_P", "infinity"),
        ("E_Q", "infinity"),
        ("E_P", "E_Q", "infinity"),
    ]
    table = []
    for subset in subsets:
        rows = [RELATIONS[name] for name in subset]
        description = quotient_description(rows)
        if subset == ():
            assert description == {"free_rank": 2, "smith_nonunit_invariants": [], "trivial": False}
        elif subset in (("E_P",), ("E_Q",)):
            assert description["free_rank"] == 1
            assert not description["trivial"]
        else:
            assert description["trivial"]
        table.append({"retained_relations": list(subset), "rows": [list(row) for row in rows], **description})

    # Two independent cyclic quotient controls in the H basis.
    quotient_controls = []
    for name, image, killer in (
        ("alpha_mod_3", (1, 0), "E_P"),
        ("beta_mod_3", (0, 1), "E_Q"),
    ):
        modulus = 3
        assert cyclic_value(RELATIONS[killer], image, modulus) == 1
        survivor = "E_Q" if killer == "E_P" else "E_P"
        assert cyclic_value(RELATIONS[survivor], image, modulus) == 0
        quotient_controls.append(
            {
                "name": name,
                "modulus": modulus,
                "image_of_alpha_beta": list(image),
                "killer_relation": killer,
                "surviving_relation": survivor,
                "killer_value": 1,
            }
        )

    receipt = {
        "schema": "jc2.y3.coordinate-hfill.v1",
        "status": "PASS_EXACT_SOURCE_HFILL_COORDINATE_KUMMER_CONTROL",
        "source_pair": source_pair,
        "target_group": "<a,b | [a,b]=1>",
        "source_subgroup": {"basis": ["alpha=a^3", "beta=b"], "index": 3},
        "relation_vectors_in_H_basis": {name: list(vector) for name, vector in RELATIONS.items()},
        "h_fill_table": table,
        "finite_quotient_killer_controls": quotient_controls,
        "first_unsupported_bridge": (
            "construct the same certified Gamma,H,paths and retained/missing "
            "words for an actual hypothetical Keller normalization"
        ),
        "nonclaims": [
            "The supplied source pair is non-Keller.",
            "The table is not a universal H_fill computation.",
            "No JC2 conclusion follows.",
        ],
        "note_sha256": sha256(NOTE),
        "checker_sha256": sha256(Path(__file__).resolve()),
        "python": platform.python_version(),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
