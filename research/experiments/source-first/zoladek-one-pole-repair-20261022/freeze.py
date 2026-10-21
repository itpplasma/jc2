#!/usr/bin/env python3
"""Freeze author evidence without changing shared repository files."""
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = "45f449f9d8132cbdf5debaeb76c99956172a2455"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


inputs = [
    "docs/target.md", "docs/agent/mathematical-contract.md",
    "docs/agent/rules.md", "docs/restriction-library.md",
    "docs/proof-graph.yaml", "docs/literature-statements.yaml",
    "literature/heitmann-1990-jacobian-conjecture-two-variables-jpaa64.pdf",
    "literature/external/heitmann-1990.txt",
    "literature/zoladek-2008-newton-puiseux-jacobian-topology47.pdf",
    "literature/external/zoladek-2008.txt",
    "research/experiments/source-first/zoladek-612-audit-20261021/full-text-20261022/result.md",
    "research/experiments/source-first/target-infinity-source-gap-20261007/result.md",
]
artifacts = ["result.md", "handoff.md", "check.py", "freeze.py", "checks.json"]
archive = subprocess.check_output(["git","show","c63b7036:docs/proof-graph.yaml"],cwd=ROOT)
record = {
    "read_base_revision": BASE,
    "head_at_freeze": subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
    "status": "AUTHOR-ONLY; no mu=5 exclusion",
    "verdict": "NOT REPAIRABLE BY THESE TOOLS (first gap)",
    "exact_checks": json.loads((HERE/"checks.json").read_text())["checks"],
    "scripts_sha256": {f:sha(HERE/f) for f in ("check.py","freeze.py")},
    "artifacts_sha256": {f:sha(HERE/f) for f in artifacts},
    "inputs_sha256": {f:sha(ROOT/f) for f in inputs},
    "archive_graph_sha256": hashlib.sha256(archive).hexdigest(),
    "quote_checked": "Heitmann Proposition 1.10, pp.42-43, all four parts including exception",
    "self_hash": "Not stored; avoids a recursive manifest hash.",
}
(HERE/"freeze.json").write_text(json.dumps(record,indent=2)+"\n")
print(json.dumps({"status":"FROZEN","artifacts":len(artifacts),"checks":record["exact_checks"]}))
