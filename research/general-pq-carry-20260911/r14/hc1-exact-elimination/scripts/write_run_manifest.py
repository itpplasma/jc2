#!/usr/bin/env python3
"""Write an immutable run manifest for a staged cluster computation."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import subprocess
import time
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--phase", required=True)
    ap.add_argument("--commands", nargs="*", default=[])
    args = ap.parse_args()
    files = {}
    for path in sorted(args.root.rglob("*")):
        if path.is_file() and path.name != args.out.name:
            files[str(path.relative_to(args.root))] = {"bytes": path.stat().st_size, "sha256": digest(path)}
    def version(command):
        try:
            return subprocess.run([command, "--version"], capture_output=True, text=True, check=False).stdout.splitlines()[0]
        except Exception as exc:
            return f"unavailable: {exc}"
    manifest = {
        "schema": "r14-hc1-run-manifest-v1",
        "phase": args.phase,
        "created_unix": time.time(),
        "host": platform.node(),
        "user": os.environ.get("USER"),
        "slurm_job_id": os.environ.get("SLURM_JOB_ID"),
        "slurm_array_task_id": os.environ.get("SLURM_ARRAY_TASK_ID"),
        "python": version("python3"),
        "commands": args.commands,
        "files": files,
    }
    args.out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"phase": args.phase, "files": len(files), "out": str(args.out)}, indent=2))


if __name__ == "__main__":
    main()
