#!/usr/bin/env python3
"""Freeze owned evidence or verify it without any writes (--verify)."""
import hashlib
import json
from pathlib import Path
import sys

import sympy

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "freeze.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if sys.argv[1:] == ["--verify"]:
        data = json.loads(MANIFEST.read_text())
        for name, expected in data["sha256"].items():
            if digest(HERE / name) != expected:
                raise AssertionError("changed owned evidence: " + name)
        print(json.dumps({"verified_files": len(data["sha256"]),
                          "exact_checks": data["exact_checks"]}))
        return
    if sys.argv[1:]:
        raise SystemExit("usage: freeze.py [--verify]")
    files = sorted(p for p in HERE.iterdir() if p.is_file()
                   and p.name not in {"freeze.json", "handoff.md"})
    checks = json.loads((HERE / "checks.json").read_text())
    data = {
        "read_base_revision": "2eab580601743944471ea9bc620d87e8c191556b",
        "verdict": "UNREADABLE",
        "sympy_version": sympy.__version__,
        "exact_checks": len(checks["checks"]),
        "scope": "Owned evidence only; excludes this manifest and the handoff to avoid circular hashes.",
        "sha256": {p.name: digest(p) for p in files},
    }
    MANIFEST.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"frozen_files": len(files), "exact_checks": data["exact_checks"]}))


if __name__ == "__main__":
    main()
