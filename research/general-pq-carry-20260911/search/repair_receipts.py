#!/usr/bin/env python3
"""Repair sidecar receipts for artifacts from the pre-receipt worker."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path


def receipt_path(path):
    if path.suffix == ".gz":
        path = path.with_suffix("")
    return path.with_suffix(".receipt.json")


def artifact_hash(path):
    digest = hashlib.sha256()
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    repaired = 0
    for path in sorted(args.root.iterdir()):
        if not (path.name.endswith(".json") or path.name.endswith(".json.gz")):
            continue
        if path.name.endswith(".receipt.json"):
            continue
        if path.suffix == ".gz":
            with gzip.open(path, "rt") as stream:
                data = json.load(stream)
        else:
            data = json.loads(path.read_text())
        if data.get("status") != "SEARCH_COMPLETE":
            continue
        receipt = receipt_path(path)
        temporary = receipt.with_suffix(receipt.suffix + ".tmp")
        temporary.write_text(json.dumps({
            "status": data["status"],
            "output_sha256": artifact_hash(path),
        }, indent=2) + "\n")
        os.replace(temporary, receipt)
        repaired += 1
    print(json.dumps({"repaired": repaired}))


if __name__ == "__main__":
    main()
