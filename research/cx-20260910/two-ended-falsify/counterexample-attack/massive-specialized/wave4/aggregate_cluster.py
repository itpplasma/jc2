"""Verify remote wave2/wave3 artifacts and emit a compact coverage ledger."""
import argparse
import collections
import gzip
import hashlib
import json
from pathlib import Path

def digest(path, compressed=False):
    result = hashlib.sha256()
    opener = gzip.open if compressed else open
    with opener(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()

def planes(root):
    records = []
    seen = set()
    locations = (root / "wave2/planes/runs", root / "wave3/plane-runs")
    for location in locations:
        for status_path in sorted(location.glob("*/status.json")):
            status = json.loads(status_path.read_text())
            spec_path = status_path.with_name("spec.json")
            bitmap = status_path.with_name("charts.bin.gz")
            spec = json.loads(spec_path.read_text())
            key = (spec["prime"], spec["config"], spec["plane"],
                   spec["start"], status["kernel"]["end"])
            if key in seen:
                raise AssertionError(("duplicate interval", key))
            seen.add(key)
            assert digest(bitmap, True) == status["bitmap_sha256_uncompressed"]
            assert status["kernel"]["visited"] == key[4] - key[3]
            records.append({
                "key": key, "status": status["status"],
                "visited": status["kernel"]["visited"],
                "counts": status["counts"],
                "status_sha256": digest(status_path),
                "bitmap_sha256_uncompressed": status["bitmap_sha256_uncompressed"],
            })
    return records

def lines(root):
    records = []
    for location in (root / "wave2/line-runs", root / "wave2/resume-runs",
                     root / "wave3/line-runs"):
        for receipt_path in sorted(location.glob("*.receipt.json")):
            receipt = json.loads(receipt_path.read_text())
            output_name = receipt_path.name.removesuffix(".receipt.json") + ".json"
            output_path = receipt_path.with_name(output_name)
            if receipt.get("output_sha256") and output_path.exists():
                assert digest(output_path) == receipt["output_sha256"]
            records.append({"receipt": receipt_path.name,
                            "status": receipt["status"],
                            "output_sha256": receipt.get("output_sha256")})
    return records

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    plane_records = planes(args.root)
    line_records = lines(args.root)
    result = {
        "schema": "jc2-wave-cluster-ledger/1", "status": "VERIFIED",
        "plane_records": plane_records,
        "plane_statuses": dict(collections.Counter(r["status"] for r in plane_records)),
        "finite_field_states_visited": sum(r["visited"] for r in plane_records),
        "plane_chart_counts": dict(sum((collections.Counter(r["counts"])
                                         for r in plane_records), collections.Counter())),
        "line_records": line_records,
        "line_statuses": dict(collections.Counter(r["status"] for r in line_records)),
        "scope": "Artifact-verified finite-field intervals and exact-process receipts; "
                 "finite-field states are not distinct characteristic-zero cases.",
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ("plane_records", "line_records")}))

if __name__ == "__main__":
    main()
