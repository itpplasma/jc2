#!/usr/bin/env python3
"""Replay the exact supporting controls for the reviewed M1 scope.

This checker does not re-prove the valuation theorem.  It runs the two
independent trace controls consumed by review 153 and checks the repaired note
advertises the required N>=2 and codimension-two scope.  The mathematical
equivalence remains a reviewed proof, not a finite computation.
"""
from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
NOTE = REPO / "research/r30-general-polar-rules/151-quasi-finite-trace-dichotomy-author.md"
FIBER = REPO / "research/r30-general-polar-rules/frontier-native-fiber-trace-20260919/check_fiber_trace.py"
SHARP = REPO / "research/r30-general-polar-rules/112-positive-trace-lane/check_sharp_coordinate_trace_cutoff.py"


def run(path: Path) -> str:
    proc = subprocess.run(
        [sys.executable, str(path)],
        cwd=REPO,
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise AssertionError(f"{path} failed:\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout.strip()


def main() -> None:
    note_text = NOTE.read_text(encoding="utf-8")
    for marker in ("N>=2", "q_0=S'", "A=\\bigcap", "codimension-two"):
        assert marker in note_text, f"repaired M1 scope marker missing: {marker}"

    fiber_raw = run(FIBER)
    fiber = json.loads(fiber_raw)
    assert fiber["status"] == "PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW"
    sharp_raw = run(SHARP)
    assert "sharp coordinate-trace cutoff: PASS; N=2,...,8" in sharp_raw

    receipt = {
        "status": "PASS_EXACT_M1_SUPPORTING_CONTROLS_WITH_SCOPE",
        "python": platform.python_version(),
        "note_sha256": hashlib.sha256(NOTE.read_bytes()).hexdigest(),
        "fiber_control": fiber["status"],
        "sharp_control": sharp_raw,
        "scope": "Reviewed M1 valuation equivalence for N>=2; controls only, not a theorem verifier",
        "nonclaims": [
            "does not prove Keller-specific trace regularity",
            "does not handle the empty N=1 trace range",
            "does not prove unrestricted JC2",
        ],
    }
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
