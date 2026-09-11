#!/usr/bin/env python3
"""Streaming reducer for the compressed massive campaign.

It retains every raw order vector in the cluster artifacts while keeping the
controller summary bounded by the number of (p,q) families and columns.
"""
import argparse
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


def receipt_path(path):
    if path.suffix == ".gz":
        path = path.with_suffix("")
    return path.with_suffix(".receipt.json")


def artifact_hash(path):
    digest = hashlib.sha256()
    with gzip.open(path, "rb") if path.suffix == ".gz" else open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


class Stats:
    def __init__(self):
        self.records = 0
        self.ranks = Counter()
        self.defects = Counter()
        self.inconsistent_rows = Counter()
        self.consistent = 0
        self.unknown_indices = None
        self.columns = []
        self.signature_digest = hashlib.sha256()

    def add(self, record, unknown_indices):
        self.records += 1
        self.ranks[str(record["rank"])] += 1
        self.defects[str(record["rank_defect"])] += 1
        self.inconsistent_rows[str(record["inconsistent_rows"])] += 1
        self.consistent += int(record["consistent_mod_prime"])
        if self.unknown_indices is None:
            self.unknown_indices = list(unknown_indices)
        orders = record["first_nonzero_orders"]
        self.signature_digest.update(
            (json.dumps(orders, separators=(",", ":")) + "\n").encode())
        while len(self.columns) < len(orders):
            self.columns.append({"histogram": Counter(), "min": None, "max": None})
        for index, value in enumerate(orders):
            column = self.columns[index]
            column["histogram"][str(value)] += 1
            column["min"] = value if column["min"] is None else min(column["min"], value)
            column["max"] = value if column["max"] is None else max(column["max"], value)

    def json(self):
        labels = (self.unknown_indices or []) + ["fixed"]
        columns = []
        for index, column in enumerate(self.columns):
            histogram = dict(sorted(column["histogram"].items(), key=lambda item: int(item[0])))
            maximum = max(histogram.values())
            modal = min(int(key) for key, value in histogram.items() if value == maximum)
            columns.append({"column": index,
                            "label": labels[index] if index < len(labels) else None,
                            "min": column["min"], "max": column["max"],
                            "mode": modal, "distinct": len(histogram),
                            "histogram": histogram})
        return {"records": self.records,
                "rank_histogram": dict(sorted(self.ranks.items(), key=lambda item: int(item[0]))),
                "rank_defect_histogram": dict(sorted(self.defects.items(), key=lambda item: int(item[0]))),
                "consistent_samples": self.consistent,
                "inconsistent_row_histogram": dict(sorted(self.inconsistent_rows.items(), key=lambda item: int(item[0]))),
                "unknown_indices": self.unknown_indices or [],
                "order_profile": columns,
                "order_signature_stream_sha256": self.signature_digest.hexdigest()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--host", required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    outputs = sorted(p for p in args.root.glob("*.json.gz"))
    families = defaultdict(Stats)
    settings = defaultdict(Stats)
    global_ranks = Counter()
    global_defects = Counter()
    invalid = []
    samples = 0
    valid = 0
    for path in outputs:
        receipt_file = receipt_path(path)
        good = receipt_file.exists()
        if good:
            receipt = json.loads(receipt_file.read_text())
            good = (receipt.get("status") == "SEARCH_COMPLETE" and
                    receipt.get("output_sha256") == artifact_hash(path))
        if not good:
            invalid.append(path.name)
            continue
        valid += 1
        with gzip.open(path, "rt") as stream:
            data = json.load(stream)
        for record in data["records"]:
            p, q = record["p"], record["q"]
            family = families[f"p{p}q{q}"]
            setting = settings[f"p{p}q{q}-b{record['beta']}-s{record['s']}-{record['mode']}"]
            family.add(record, data["unknown_indices"])
            setting.add(record, data["unknown_indices"])
            samples += 1
            global_ranks[str(record["rank"])] += 1
            global_defects[str(record["rank_defect"])] += 1
    manifest = json.loads(args.manifest.read_text())
    manifest_sha = hashlib.sha256(json.dumps(
        manifest, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    result = {"schema": "jc2-general-pq-tail-search-summary/2-streaming",
              "host": args.host, "manifest_sha256": manifest_sha,
              "output_count": len(outputs), "valid_output_count": valid,
              "sample_count": samples, "integrity": {"invalid_receipts": invalid},
              "consistent_mod_prime_total": sum(s.consistent for s in families.values()),
              "global_rank_histogram": dict(sorted(global_ranks.items(), key=lambda item: int(item[0]))),
              "global_rank_defect_histogram": dict(sorted(global_defects.items(), key=lambda item: int(item[0]))),
              "families": {key: value.json() for key, value in sorted(families.items())},
              "settings": {key: value.json() for key, value in sorted(settings.items())}}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: result[key] for key in (
        "host", "output_count", "valid_output_count", "sample_count",
        "consistent_mod_prime_total")}))


if __name__ == "__main__":
    main()
