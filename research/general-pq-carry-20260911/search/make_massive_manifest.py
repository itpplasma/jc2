#!/usr/bin/env python3
"""Build the >=100x sample campaign manifest.

The parameter grid keeps the original placements and adds the odd beta chain
values 3,15,17,19.  Every task records 2,400 samples, and output is gzip
compressed so all order vectors can be retained rather than reduced on-worker.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REMOTE = "/home/ert/jc2-runs/20260911-general-pq-massive"
SEARCH = f"{REMOTE}/search/tail_search.py"
OUT = f"{REMOTE}/results"
SAMPLES = 2400

tasks = []
task_no = 0


def add_family(p, q, beta, s, mode):
    global task_no
    task_no += 1
    task_id = f"m{task_no:06d}-p{p}q{q}-b{beta}-s{s}-{mode}"
    output = f"{OUT}/{task_id}.json.gz"
    argv = ["python3", SEARCH, "--p", str(p), "--q", str(q),
            "--beta", str(beta), "--s", str(s), "--mode", mode,
            "--samples", str(SAMPLES), "--seed", str(202609110000 + task_no),
            "--prime", "1009", "--output", output]
    tasks.append({
        "id": task_id,
        "argv": argv,
        "timeout_seconds": 3600,
        "completion": {
            "json": output[:-8] + ".receipt.json",
            "statuses": ["SEARCH_COMPLETE"],
            "hashes": [{"path": output, "field": "output_sha256",
                        "gzip": True}],
        },
    })


for d in range(3, 9):
    p, q = 2 * d, 3 * d
    for beta in (3, 5, 7, 9, 11, 13, 15, 17, 19):
        placements = {(beta + 1) // 2, (3 * beta + 2) // 5,
                      (2 * beta + 2) // 3, beta - 1}
        for s in sorted(placements):
            for mode in ("dense", "sparse", "zeroE", "sparseE"):
                add_family(p, q, beta, s, mode)

for p in range(4, 18, 2):
    for q in range(p + 1, 2 * p):
        if q % p == 0:
            continue
        for beta in (5, 7, 9, 11):
            for s in sorted({(beta + 1) // 2, beta - 1}):
                for mode in ("dense", "sparse"):
                    add_family(p, q, beta, s, mode)

manifest = {
    "schema": "jc2-general-pq-search-manifest/2-massive",
    "tasks": tasks,
    "task_count": len(tasks),
    "samples_per_task": SAMPLES,
    "source_sha256": hashlib.sha256(
        (HERE / "tail_search.py").read_bytes()).hexdigest(),
    "scope": "Finite-field conjecture mining; compressed raw order vectors retained.",
}
(HERE / "massive-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(json.dumps({"task_count": len(tasks),
                  "sample_count": len(tasks) * SAMPLES,
                  "source_sha256": manifest["source_sha256"]}))
