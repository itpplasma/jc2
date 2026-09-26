#!/usr/bin/env python3
"""Freeze the exact base, source hashes, and continuation patch digest."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
OUT = Path(__file__).resolve().parent
EXPECTED_BASE = "770d870f66b58c6869f3ddec12554760425113af"
INPUTS = [
    "research/jobs/W16/strategy-astra-max-20260925/data/fixed-profile-membership.json",
    "research/jobs/W16/strategy-astra-max-20260925/membership_parameterization.py",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/review-independent-v2/review.md",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system.py",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system.sing",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/result.md",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/freeze.json",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/review-independent-luna-low-20260925/review.md",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/freeze.json",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/unit_eliminated_modstd.sing",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/unit_elimination.json",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/nilpotent_quotient.py",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/nilpotent_reduction.json",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/iterative_linear_reduction.json",
    "research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/linear_reduction.json",
]

base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
if base != EXPECTED_BASE:
    raise SystemExit(f"base changed during continuation: {base}")
input_hashes = {}
for relative in INPUTS:
    path = ROOT / relative
    input_hashes[relative] = hashlib.sha256(path.read_bytes()).hexdigest()

candidate_paths = sorted(path for path in OUT.rglob("*")
                         if path.is_file() and path.name != "freeze.json"
                         and "__pycache__" not in path.parts)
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
    "packet": "W16/strict-delayed/nonpower-rigidity/nilpotence-membership-20260925",
    "base_commit": base,
    "worktree_patch_digest": "sha256:" + patch_digest,
    "patch_digest_method": "SHA-256 of concatenated sorted git diff --no-index --binary /dev/null <candidate> patches; freeze.json excluded.",
    "candidate_files": candidate_files,
    "input_hashes": input_hashes,
    "status": "two bounded exact unsaturated power-membership computations timed out; no power or unit certificate",
}
(OUT / "freeze.json").write_text(json.dumps(freeze, indent=2) + "\n")
print(f"base_commit={base}")
print(f"candidate_files={len(candidate_files)}")
print(f"worktree_patch_digest=sha256:{patch_digest}")
print(f"wrote {OUT / 'freeze.json'}")
