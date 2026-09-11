#!/usr/bin/env python3
"""Summarize remote tail-search artifacts without copying the raw corpus.

The summary keeps rank and first-nonzero-order profiles that are useful for
interpolating a p,q-independent block syzygy.  It verifies every output
against its sidecar receipt before using it.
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
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def histogram(values):
    return {str(k): v for k, v in sorted(Counter(values).items())}


def mode(values):
    counts = Counter(values)
    return min((key for key, value in counts.items()
                if value == max(counts.values())), default=None)


def order_profile(records):
    if not records:
        return []
    labels = records[0]["_unknown_indices"] + ["fixed"]
    width = max(len(r["first_nonzero_orders"]) for r in records)
    profile = []
    for column in range(width):
        values = [r["first_nonzero_orders"][column]
                  for r in records if column < len(r["first_nonzero_orders"])]
        profile.append({
            "column": column,
            "label": labels[column] if column < len(labels) else None,
            "min": min(values),
            "max": max(values),
            "mode": mode(values),
            "distinct": len(set(values)),
            "histogram": histogram(values),
        })
    return profile


def signature_top(records, limit=8):
    counts = Counter(tuple(r["first_nonzero_orders"]) for r in records)
    return [{"orders": list(signature), "count": count}
            for signature, count in sorted(
                counts.items(), key=lambda item: (-item[1], item[0]))[:limit]]


def profile(records):
    return {
        "records": len(records),
        "rank_histogram": histogram(r["rank"] for r in records),
        "rank_defect_histogram": histogram(r["rank_defect"] for r in records),
        "consistent_samples": sum(r["consistent_mod_prime"] for r in records),
        "inconsistent_row_histogram": histogram(r["inconsistent_rows"]
                                                 for r in records),
        "unknown_indices": records[0]["_unknown_indices"],
        "order_profile": order_profile(records),
        "top_order_signatures": signature_top(records),
        "case_sha256": hashlib.sha256("".join(sorted(
            r["case_sha256"] for r in records)).encode()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--host", required=True)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    outputs = sorted(p for p in args.root.iterdir()
                     if p.is_file() and
                     (p.name.endswith(".json") or p.name.endswith(".json.gz"))
                     and not p.name.endswith(".receipt.json"))
    records = []
    valid_outputs = []
    invalid_receipts = []
    for path in outputs:
        if path.name.endswith(".json.gz"):
            with gzip.open(path, "rt") as stream:
                data = json.load(stream)
        else:
            data = json.loads(path.read_text())
        receipt_file = receipt_path(path)
        valid = receipt_file.exists()
        if valid:
            receipt = json.loads(receipt_file.read_text())
            valid = (data.get("status") == "SEARCH_COMPLETE" and
                     receipt.get("status") == data.get("status") and
                     receipt.get("output_sha256") == artifact_hash(path))
        if not valid:
            invalid_receipts.append(path.name)
            continue
        valid_outputs.append(path)
        data_params = data["parameters"]
        family = (data_params["p"], data_params["q"])
        for record in data["records"]:
            record = dict(record)
            record["_family"] = family
            record["_task"] = path.name
            record["_unknown_indices"] = data["unknown_indices"]
            records.append(record)

    families = defaultdict(list)
    settings = defaultdict(list)
    for record in records:
        family_key = "p{}q{}".format(*record["_family"])
        families[family_key].append(record)
        setting_key = "p{}q{}-b{}-s{}-{}".format(
            record["p"], record["q"], record["beta"], record["s"],
            record["mode"])
        settings[setting_key].append(record)

    setting_profiles = {}
    for key, values in sorted(settings.items()):
        setting_profiles[key] = {
            "records": len(values),
            "rank_histogram": histogram(r["rank"] for r in values),
            "consistent_samples": sum(r["consistent_mod_prime"]
                                       for r in values),
            "top_order_signatures": signature_top(values, limit=3),
        }

    manifest_sha256 = None
    if args.manifest and args.manifest.exists():
        manifest = json.loads(args.manifest.read_text())
        manifest_sha256 = hashlib.sha256(json.dumps(
            manifest, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    summary = {
        "schema": "jc2-general-pq-tail-search-summary/1",
        "host": args.host,
        "manifest_sha256": manifest_sha256,
        "output_count": len(outputs),
        "valid_output_count": len(valid_outputs),
        "sample_count": len(records),
        "integrity": {"invalid_receipts": invalid_receipts},
        "consistent_mod_prime_total": sum(
            r["consistent_mod_prime"] for r in records),
        "global_rank_histogram": histogram(r["rank"] for r in records),
        "global_rank_defect_histogram": histogram(
            r["rank_defect"] for r in records),
        "families": {key: profile(values)
                     for key, values in sorted(families.items())},
        "settings": setting_profiles,
    }
    args.output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: summary[key] for key in (
        "host", "output_count", "valid_output_count", "sample_count",
        "consistent_mod_prime_total")}))


if __name__ == "__main__":
    main()
