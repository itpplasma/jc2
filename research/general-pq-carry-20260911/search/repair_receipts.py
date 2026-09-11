#!/usr/bin/env python3
"""Repair sidecar receipts for artifacts from the pre-receipt worker."""
import argparse
import hashlib
import json
import os
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    repaired = 0
    for path in sorted(args.root.glob("*.json")):
        if path.name.endswith(".receipt.json"):
            continue
        data = json.loads(path.read_text())
        if data.get("status") != "SEARCH_COMPLETE":
            continue
        receipt = path.with_suffix(".receipt.json")
        temporary = receipt.with_suffix(receipt.suffix + ".tmp")
        temporary.write_text(json.dumps({
            "status": data["status"],
            "output_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }, indent=2) + "\n")
        os.replace(temporary, receipt)
        repaired += 1
    print(json.dumps({"repaired": repaired}))


if __name__ == "__main__":
    main()
