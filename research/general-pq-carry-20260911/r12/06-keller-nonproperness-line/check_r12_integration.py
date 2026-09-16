#!/usr/bin/env python3
"""Validate the R12-06 files and compact graph; not the repository-wide gate."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import yaml


def main() -> int:
    packet = Path(__file__).resolve().parent
    root = packet.parents[3]
    manifest = json.loads((packet / "verification-manifest.json").read_text())
    for name, expected in manifest["files"].items():
        path = (root / name).resolve()
        path.relative_to(root.resolve())
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == expected["sha256"], name
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        assert blob == expected["git_blob"], name
    graph = yaml.safe_load((root / "docs/proof-graph.yaml").read_text())
    nodes = graph["nodes"]
    assert isinstance(nodes, dict)
    assert graph["metadata"]["repository_status"] == "OPEN"
    for name in ("H9_FULL_SOURCE", "H10_ALL_STRATA", "NONPROPERNESS_LINE",
                 "RETAINED_SHEET_PRODUCER", "PENCIL_CERTIFICATE_PRODUCER"):
        assert nodes[name]["status"] == "OPEN", name
    for name in ("INVERSE_THEOREM", "LEAN_FULL_JC2"):
        assert nodes[name]["status"] == "BLOCKED", name
    candidates = ("KELLER_COMPONENTWISE_LINE_INCIDENCE",
                  "RETAINED_SHEET_IMPLIES_AUTOMORPHY",
                  "CENTRAL_PENCIL_IRREDUCIBILITY", "PENCIL_EULER_AND_LOSS")
    for name in candidates:
        assert nodes[name]["status"] == "author_proof_review_candidate", name
        assert (root / nodes[name]["source"]).is_file(), name
    for name, node in nodes.items():
        for dep in node.get("depends_on", []):
            assert dep in nodes, (name, dep)
    for path in graph["critical_paths"].values():
        assert all(name in nodes for name in path)
    for edge in graph["candidate_bypass_edges"]:
        for field in ("from", "via", "to"):
            values = edge.get(field, [])
            if not isinstance(values, list):
                values = [values]
            assert all(name in nodes for name in values), (field, values)
    report = json.loads((packet / "check-results.json").read_text())
    assert report["result"] == "PASS"
    assert report["assertions"] == sum(report["groups"].values()) == 230683
    assert "unrestricted JC2" in report["does_not_prove"]
    print("R12-06 INTEGRATION PASS (scoped validation; not the global gate)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
