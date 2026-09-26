"""Freeze strategy inputs and outputs without rewriting historical reviews."""
from pathlib import Path
import csv
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
PACKET = Path(__file__).resolve().parent
BASE = "061ec7d2c27abf19288bc585be142a29ab13d451"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(args):
    return subprocess.run(args, cwd=ROOT, capture_output=True, check=False)


paths = {
    "AGENTS.md", "PLAN.md", "docs/target.md", "docs/frontier-index.md",
    "docs/repo-atlas.md", "docs/results-registry.md", "docs/proof-graph.yaml",
    "docs/route-ledger.md", "docs/literature-statements.yaml",
    "docs/strategy-review-20260924-coordinator.md",
    "docs/agent/mathematical-contract.md", "docs/control-normalization.md",
    "literature/chau-2004.pdf",
}
for name, field in [("source-survivor-matrix.csv", "primary_evidence"),
                    ("result-applicability.csv", "scope_source")]:
    with (PACKET / name).open(newline="") as f:
        for row in csv.DictReader(f):
            paths.update(row[field].split("; "))
for f in PACKET.glob("S*/*"):
    if f.name in {"audit.md", "handoff.md", "source-manifest.json"}:
        paths.add(str(f.relative_to(ROOT)))
for name in ["chau-frame-gate.md", "chau-frame-gate-freeze.json",
             "review-luna-max/review.md"]:
    paths.add(str((PACKET / name).relative_to(ROOT)))

source_rows = []
for path in sorted(paths):
    committed = run(["git", "show", f"{BASE}:{path}"])
    data = committed.stdout if committed.returncode == 0 else (ROOT / path).read_bytes()
    current = (ROOT / path).read_bytes()
    source_rows.append({
        "path": path,
        "revision": f"git:{BASE}" if committed.returncode == 0 else "uncommitted snapshot",
        "sha256": digest(data),
        "worktree_matches_recorded_revision": digest(current) == digest(data),
    })

inputs = {
    "purpose": "Strategy evidence freeze; proof/review scopes remain separate",
    "round_start_base": "de4c2a107186eeec260021c83740fa3a409a2290",
    "base_commit": BASE,
    "snapshot_date": "2026-09-24",
    "canonical_input_policy": "Use recorded base bytes; controller integration may modify current worktree",
    "author_only_snapshots": ["G14-quartic-profile-admission", "G16-coincident-images"],
    "sources": source_rows,
}
(PACKET / "input-freeze.json").write_text(json.dumps(inputs, indent=2) + "\n")

core = [
    "README.md", "strategy-audit.md", "source-survivor-matrix.csv",
    "result-applicability.csv", "shortlist.md", "PLAN-draft.md",
    "idea-triage-draft.md", "integration-map.md", "provenance-notes.md",
    "handoff.md", "freeze_packet.py", "input-freeze.json",
    "plots/build_plots.py", "plots/specification.md", "plots/inspection-notes.md",
]
patch = bytearray()
for name in core:
    rel = str((PACKET / name).relative_to(ROOT))
    result = run(["git", "diff", "--no-index", "--binary", "/dev/null", rel])
    if result.returncode != 1:
        raise RuntimeError(f"Unexpected diff exit {result.returncode}: {rel}")
    patch.extend(result.stdout)
(PACKET / "strategy-draft.patch").write_bytes(patch)

candidate_freeze = json.loads((PACKET / "chau-frame-gate-freeze.json").read_text())
candidate = digest((PACKET / "chau-frame-gate.md").read_bytes())
theorem_patch = digest((PACKET / "chau-frame-gate.patch").read_bytes())
if candidate != candidate_freeze["candidate_sha256"]:
    raise RuntimeError("Frozen theorem changed")
if theorem_patch != candidate_freeze["patch_sha256"]:
    raise RuntimeError("Frozen theorem patch changed")

artifacts = {
    "base_commit": BASE,
    "snapshot_date": "2026-09-24",
    "strategy_patch_convention": "Concatenated git diff --no-index --binary /dev/null RELATIVE_PATH for core_files, in listed order",
    "strategy_patch_sha256": digest(patch),
    "core_files": core,
    "frozen_theorem_unchanged": True,
    "artifact_sha256": {
        str(f.relative_to(ROOT)): digest(f.read_bytes())
        for f in sorted(PACKET.rglob("*"))
        if f.is_file() and f.name != "artifact-freeze.json"
    },
}
(PACKET / "artifact-freeze.json").write_text(json.dumps(artifacts, indent=2) + "\n")
print(json.dumps({
    "source_files": len(source_rows),
    "controller_modified_base_inputs": [r["path"] for r in source_rows
                                        if not r["worktree_matches_recorded_revision"]],
    "artifact_files": len(artifacts["artifact_sha256"]),
    "strategy_patch_sha256": artifacts["strategy_patch_sha256"],
    "frozen_theorem_unchanged": True,
}, indent=2))
