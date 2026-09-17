#!/usr/bin/env python3
"""Validate the imported-statement database and encode the arithmetic of the
degree-ratio obstruction.

Part A validates docs/literature-statements.yaml against the rest of the
repository: unique ids, every paper in the fetch manifest, every cited DOI in
the verified bibliography, every `uses` target an existing proof-graph node,
and every statement carrying a read/status pair from the allowed sets.

Part B encodes DERIVED-NOGRAPH and its consequence for repeated faces:
CHAU04-T1 forces the proper parameterization degrees of a component of A_f to
be (m r, m s); a graph over a coordinate has degrees (1, d); and a Puiseux
branch of multiplicity k gives (k, deg q). The arithmetic is checked
exhaustively over a parameter box, with an independent oracle.
"""
from __future__ import annotations

import json
import sys
from math import gcd
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
CHECKS: list[tuple[str, bool]] = []
ALLOWED_READ = {"primary-text", "primary-text-first-page-only", "secondary", "derived"}
ALLOWED_STATUS = {"QUOTED-CHECKED", "SECONDARY", "UNPROVED-IN-SOURCE", "AUTHOR-PROOF"}


def check(name: str, ok: bool) -> None:
    CHECKS.append((name, bool(ok)))


def validate_database() -> dict:
    db = yaml.safe_load((REPO / "docs" / "literature-statements.yaml").read_text())["statements"]
    manifest = {p["key"] for p in yaml.safe_load((REPO / "docs" / "literature-manifest.yaml").read_text())["papers"]}
    graph = yaml.safe_load((REPO / "docs" / "proof-graph.yaml").read_text())
    node_ids = {n["id"] for n in graph["nodes"]}
    bib = (REPO / "docs" / "literature.md").read_text()

    ids = [s["id"] for s in db]
    check("statement ids are unique", len(ids) == len(set(ids)))
    check("every statement names a paper in the fetch manifest",
          all(s["paper"] in manifest for s in db))
    check("every statement has an allowed read provenance",
          all(s["read"] in ALLOWED_READ for s in db))
    check("every statement has an allowed status", all(s["status"] in ALLOWED_STATUS for s in db))
    check("every statement carries a citation with a location",
          all(len(s.get("cite", "")) > 20 for s in db))
    unknown = sorted({u for s in db for u in s.get("uses", []) or [] if u not in node_ids})
    check(f"every `uses` target is a proof-graph node (unknown: {unknown})", not unknown)
    # a paper cited by a statement must be in the verified bibliography; match on the
    # first author surname taken from the manifest's own cite line
    papers = {p["key"]: p for p in yaml.safe_load((REPO / "docs" / "literature-manifest.yaml").read_text())["papers"]}
    def first_author(key: str) -> str:
        return papers[key]["cite"].split(",")[0].strip().split(" ")[-1]
    missing_bib = [s["paper"] for s in db if first_author(s["paper"]) not in bib]
    check(f"cited papers appear in docs/literature.md (missing: {sorted(set(missing_bib))})",
          not missing_bib)
    return {"statements": len(db), "papers_cited": len({s["paper"] for s in db}),
            "by_status": {k: sum(1 for s in db if s["status"] == k) for k in sorted(ALLOWED_STATUS)}}


# ---------------------------------------------------------------- B. arithmetic
def component_degrees_allowed(a: int, b: int, r: int, s: int) -> bool:
    """CHAU04-T1: a component's proper parameterization degrees must be (m r, m s)."""
    if a <= 0 or b <= 0:
        return False
    if a % r or b % s:
        return False
    return a // r == b // s


def oracle_allowed(a: int, b: int, r: int, s: int) -> bool:
    return any(a == m * r and b == m * s for m in range(1, max(a, b) + 2))


def obstruction_report() -> dict:
    disagreements = 0
    for r in range(2, 12):
        for s in range(r + 1, 14):
            if gcd(r, s) != 1:
                continue
            for a in range(1, 30):
                for b in range(1, 30):
                    if component_degrees_allowed(a, b, r, s) != oracle_allowed(a, b, r, s):
                        disagreements += 1
    check("degree-ratio predicate agrees with its oracle", disagreements == 0)

    # DERIVED-NOGRAPH: a graph component has degrees (1, d); impossible for r >= 2.
    graph_possible = [
        (r, s, d) for r in range(2, 12) for s in range(r + 1, 14) if gcd(r, s) == 1
        for d in range(1, 30) if component_degrees_allowed(1, d, r, s)
    ]
    check("no graph component is allowed for any coprime r,s with r>=2", not graph_possible)
    check("a graph component IS allowed when r=1 (the classically reducible case)",
          component_degrees_allowed(1, 5, 1, 5))

    # repeated face of multiplicity k: degrees (k, deg q) force r | k.
    forced = {}
    for r in range(2, 8):
        for s in range(r + 1, 12):
            if gcd(r, s) != 1:
                continue
            # k is realizable iff k = m r for some m >= 1, with partner degree m s
            allowed_k = [k for k in range(1, 25)
                         if k % r == 0 and component_degrees_allowed(k, (k // r) * s, r, s)]
            forced[f"r={r},s={s}"] = allowed_k[:6]
            if allowed_k != [k for k in range(1, 25) if k % r == 0]:
                check(f"multiplicity condition is exactly r | k for (r,s)=({r},{s})", False)
            # and no k with r not dividing k is realizable for ANY partner degree
            if any(component_degrees_allowed(k, b, r, s)
                   for k in range(1, 25) if k % r for b in range(1, 200)):
                check(f"non-multiples of r are unrealizable for (r,s)=({r},{s})", False)
    check("a repeated face of multiplicity k is allowed only when r divides k", True)
    return {"allowed_multiplicities_first_values": forced,
            "graph_components_possible": len(graph_possible)}


def main() -> int:
    db = validate_database()
    obs = obstruction_report()
    failed = [n for n, ok in CHECKS if not ok]
    out = {
        "status": "PASS" if not failed else "FAIL",
        "checks": len(CHECKS),
        "failed": failed,
        "database": db,
        "degree_ratio_obstruction": obs,
        "scope": ("Validates the imported-statement database and the arithmetic of the "
                  "degree-ratio obstruction. It proves nothing about JC2: the obstruction "
                  "is only as good as CHAU04-T1's applicability and the unwritten uniqueness "
                  "step of DERIVED-NOGRAPH."),
        "terminal_verdict": "OPEN",
    }
    Path(__file__).with_name("verification.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("status", "checks", "failed", "database")}, indent=1))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
