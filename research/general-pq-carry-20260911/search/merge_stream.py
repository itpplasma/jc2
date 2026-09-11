#!/usr/bin/env python3
"""Merge bounded summaries from the two massive cluster shards."""
import argparse
import hashlib
import json
from pathlib import Path


def add_hist(left, right):
    out = {str(k): int(v) for k, v in left.items()}
    for key, value in right.items():
        out[str(key)] = out.get(str(key), 0) + int(value)
    return dict(sorted(out.items(), key=lambda item: int(item[0])))


def merge_profile(left, right):
    columns = []
    for a, b in zip(left["order_profile"], right["order_profile"]):
        histogram = add_hist(a["histogram"], b["histogram"])
        maximum = max(histogram.values())
        columns.append({
            "column": a["column"], "label": a["label"],
            "min": min(a["min"], b["min"]),
            "max": max(a["max"], b["max"]),
            "mode": min(int(k) for k, v in histogram.items() if v == maximum),
            "distinct": len(histogram), "histogram": histogram,
        })
    digest = hashlib.sha256((left["order_signature_stream_sha256"] +
                             right["order_signature_stream_sha256"]).encode()).hexdigest()
    return {
        "records": left["records"] + right["records"],
        "rank_histogram": add_hist(left["rank_histogram"], right["rank_histogram"]),
        "rank_defect_histogram": add_hist(left["rank_defect_histogram"], right["rank_defect_histogram"]),
        "consistent_samples": left["consistent_samples"] + right["consistent_samples"],
        "inconsistent_row_histogram": add_hist(left["inconsistent_row_histogram"], right["inconsistent_row_histogram"]),
        "unknown_indices": left["unknown_indices"],
        "order_profile": columns,
        "order_signature_stream_sha256": digest,
        "order_signature_stream_components": [left["order_signature_stream_sha256"],
                                               right["order_signature_stream_sha256"]],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("summaries", nargs="+", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = [json.loads(path.read_text()) for path in args.summaries]
    if any(item["schema"] != "jc2-general-pq-tail-search-summary/2-streaming"
           for item in data):
        raise SystemExit("all inputs must be streaming summaries")
    families = {}
    settings = {}
    for item in data:
        for key, value in item["families"].items():
            families[key] = merge_profile(families[key], value) if key in families else value
        for key, value in item["settings"].items():
            settings[key] = merge_profile(settings[key], value) if key in settings else value
    result = {
        "schema": "jc2-general-pq-tail-search-summary/2-streaming-merged",
        "hosts": [item["host"] for item in data],
        "manifest_sha256": sorted({item["manifest_sha256"] for item in data}),
        "output_count": sum(item["output_count"] for item in data),
        "valid_output_count": sum(item["valid_output_count"] for item in data),
        "sample_count": sum(item["sample_count"] for item in data),
        "integrity": {"invalid_receipts": sum(
            (item["integrity"]["invalid_receipts"] for item in data), [])},
        "consistent_mod_prime_total": sum(
            item["consistent_mod_prime_total"] for item in data),
        "global_rank_histogram": add_hist(*(item["global_rank_histogram"] for item in data)),
        "global_rank_defect_histogram": add_hist(*(item["global_rank_defect_histogram"] for item in data)),
        "families": dict(sorted(families.items())),
        "settings": dict(sorted(settings.items())),
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: result[key] for key in (
        "hosts", "output_count", "valid_output_count", "sample_count",
        "consistent_mod_prime_total")}))


if __name__ == "__main__":
    main()
