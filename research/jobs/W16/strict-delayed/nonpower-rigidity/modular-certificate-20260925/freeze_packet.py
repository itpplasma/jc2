#!/usr/bin/env python3
"""Freeze the exact base, inputs, and assigned packet patch digest."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
OUT = Path(__file__).resolve().parent
EXPECTED_BASE = "4d0c752042d81e814ab46f76bf0948bb2481c0e7"
INPUTS = [
    "research/jobs/W16/strategy-astra-max-20260925/data/fixed-profile-membership.json",
    "research/jobs/W16/strategy-astra-max-20260925/membership_parameterization.py",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system.py",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system.sing",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system_reduced.sing",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/result.md",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/freeze.json",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/review-independent-luna-low-20260925/review.md",
]

base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
if base != EXPECTED_BASE:
    raise SystemExit(f"base changed during packet preparation: {base}")
input_hashes = {}
for relative in INPUTS:
    path = ROOT / relative
    input_hashes[relative] = hashlib.sha256(path.read_bytes()).hexdigest()

candidate_paths = sorted(p for p in OUT.iterdir()
                         if p.is_file() and p.name != "freeze.json")
candidate_files = {str(path.relative_to(ROOT)):
                   hashlib.sha256(path.read_bytes()).hexdigest()
                   for path in candidate_paths}
patches = []
for relative in candidate_files:
    result = subprocess.run(
        ["git", "diff", "--no-index", "--binary", "/dev/null", relative],
        cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if result.returncode not in (0, 1):
        raise SystemExit(result.stderr.decode(errors="replace"))
    patches.append(result.stdout)
patch_digest = hashlib.sha256(b"".join(patches)).hexdigest()
freeze = {
    "packet": "W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925",
    "task_anchor_commit": "6f8ca69e26999ebcb016c442c5de96afbaf3fb96",
    "base_commit": base,
    "worktree_patch_digest": "sha256:" + patch_digest,
    "patch_digest_method": "SHA-256 of concatenated sorted git diff --no-index --binary /dev/null <candidate> patches; freeze.json excluded.",
    "candidate_files": candidate_files,
    "input_hashes": input_hashes,
    "status": "exact 51-variable, 178-generator Rabinowitsch ideal; characteristic-zero runs timed out; no verdict",
}
(OUT / "freeze.json").write_text(json.dumps(freeze, indent=2) + "\n")
print(f"base_commit={base}")
print(f"candidate_files={len(candidate_files)}")
print(f"worktree_patch_digest=sha256:{patch_digest}")
print(f"wrote {OUT / 'freeze.json'}")
