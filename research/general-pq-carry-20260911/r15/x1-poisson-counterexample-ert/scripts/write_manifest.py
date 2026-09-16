#!/usr/bin/env python3
"""Write a reproducible hash/version manifest for an R15 worker run."""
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
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def version(command):
    try:
        run = subprocess.run([command, "--version"], check=False, capture_output=True, text=True)
        text = (run.stdout or run.stderr).splitlines()
        return text[0] if text else "unreported"
    except OSError as exc:
        return f"unavailable: {exc}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--phase", required=True)
    parser.add_argument("--commands", nargs="*", default=[])
    args = parser.parse_args()
    files = {}
    for path in sorted(args.root.rglob("*")):
        if path.is_file() and path != args.out and path.name != "SHA256SUMS":
            files[str(path.relative_to(args.root))] = {"bytes": path.stat().st_size, "sha256": digest(path)}
    manifest = {
        "schema": "r15-x1-run-manifest-v1",
        "phase": args.phase,
        "created_unix": time.time(),
        "host": platform.node(),
        "user": os.environ.get("USER"),
        "slurm_job_id": os.environ.get("SLURM_JOB_ID"),
        "slurm_array_task_id": os.environ.get("SLURM_ARRAY_TASK_ID"),
        "python": version("python3"),
        "singular": version("Singular"),
        "commands": args.commands,
        "files": files,
    }
    args.out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"phase": args.phase, "files": len(files), "out": str(args.out)}, indent=2))


if __name__ == "__main__":
    main()
