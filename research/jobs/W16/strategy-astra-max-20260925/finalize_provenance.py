"""Record this capsule's artifacts and concurrent shared-state drift.

This read-only audit outside the capsule does not validate mathematical proofs.
Run after the artifacts are final; its own manifest is excluded from its hashes.
"""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import subprocess

import matplotlib
from PIL import Image
import sympy

CAPSULE = Path(__file__).resolve().parent
ROOT = CAPSULE.parents[3]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def command(*args):
    return subprocess.check_output(args, cwd=ROOT)


intake = json.loads((CAPSULE / "freeze.json").read_text())
inputs = json.loads((CAPSULE / "sources/input-hashes.json").read_text())
drift = []
for name, expected in inputs.items():
    path = ROOT / name
    observed = sha(path) if path.is_file() else None
    if expected != observed:
        drift.append({"path": name, "frozen_sha256": expected,
                      "observed_sha256": observed})

children = {}
for child in sorted((CAPSULE / "children").iterdir()):
    freeze = json.loads((child / "freeze.json").read_text())
    result_hash = sha(child / "result.md")
    expected = freeze.get("result_sha256", freeze.get("output_sha256"))
    if expected is None and isinstance(freeze.get("result"), dict):
        expected = freeze["result"]["sha256"]
    assert expected == result_hash, (child.name, expected, result_hash)
    frozen_inputs = freeze.get("inputs", freeze.get("input_hashes", {}))
    if isinstance(frozen_inputs, list):
        frozen_inputs = {item["path"]: item["sha256"] for item in frozen_inputs}
    child_drift = []
    for name, expected_input in frozen_inputs.items():
        path = ROOT / name
        observed = sha(path) if path.is_file() else None
        if expected_input != observed:
            child_drift.append({"path": name, "frozen_sha256": expected_input,
                                "observed_sha256": observed})
    children[child.name] = {
        "result_sha256": result_hash, "freeze_sha256": sha(child / "freeze.json"),
        "result_matches_child_freeze": True, "shared_input_drift": child_drift,
        "status": "author packet; fresh independent review required",
    }

files = {}
for path in sorted(CAPSULE.rglob("*")):
    if path.is_file() and path.name != "final-provenance.json" and "__pycache__" not in path.parts:
        files[str(path.relative_to(CAPSULE))] = {"sha256": sha(path), "bytes": path.stat().st_size}

figures = {}
for path in sorted((CAPSULE / "figures").glob("*.png")):
    with Image.open(path) as im:
        figures[path.name] = {"width_px": im.width, "height_px": im.height,
                             "sha256": sha(path), "mode": im.mode}

live_head_before = command("git", "rev-parse", "HEAD").decode().strip()
live_patch = command("git", "diff", "--binary", "HEAD")
live_head_after = command("git", "rev-parse", "HEAD").decode().strip()
out = {
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "scope": str(CAPSULE.relative_to(ROOT)),
    "status": "JC2 and W16 consumers OPEN; no promotion",
    "intake": {key: intake[key] for key in ("head", "worktree_diff_sha256", "diff_bytes")},
    "observed_shared_state_at_finish": {
        "head_before": live_head_before, "head_after": live_head_after,
        "head_stable_during_read": live_head_before == live_head_after,
        "tracked_diff_sha256": hashlib.sha256(live_patch).hexdigest(),
        "tracked_diff_bytes": len(live_patch),
        "note": "Concurrent controller/other-worker changes are recorded, not attributed to this capsule. Intake remains the review base.",
    },
    "input_manifest_sha256": sha(CAPSULE / "sources/input-hashes.json"),
    "shared_input_drift": drift,
    "children": children,
    "figures": figures,
    "verification": {
        "exactness_trials": "29 specified degree-1..6 polynomials; 8 rational ODE witnesses; exact QQ ranks; root positions fixed",
        "coefficient_controls": "m=2..6 exact resultants, direct source Jacobian and eliminant substitution; not an all-m proof",
        "fixed_membership": "32 P unknowns minus rank 10, 72 Q unknowns minus rank 21; 73 free parameters; direct source substitution oracle",
        "full_nonzero_j_system": "not solved; no nonlinear elimination or saturation performed",
        "visual_inspection": "All five color and grayscale outputs opened; revised 1,2,5 and final color 4 reinspected",
        "independent_review": "Four new child packets unreviewed; no author result promoted",
        "authority_actions": "No authority edits, commit, push, OpenCode run, or protected-host operation by this capsule",
    },
    "versions": {"python": platform.python_version(), "sympy": sympy.__version__,
                 "matplotlib": matplotlib.__version__},
    "artifact_hashes": files,
}
(CAPSULE / "final-provenance.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({"artifacts": len(files), "pngs": len(figures),
                  "child_freezes_match": len(children), "shared_inputs_changed": len(drift),
                  "head": live_head_after, "manifest": str(CAPSULE / "final-provenance.json")}, indent=2))
