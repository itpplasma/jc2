"""Post-125 repeated-face search in three distinct degree-84 configurations."""

import gzip
import json
import os
import signal
import time
from itertools import product
from pathlib import Path

from flint import fmpq as F
import search

CONFIGS = [(36, 48), (40, 44), (34, 50)]
global_task = int(os.environ["SLURM_ARRAY_TASK_ID"]) + int(os.environ["TASK_OFFSET"])
config_id, shard = divmod(global_task, 32)
A, B = CONFIGS[config_id]
QA, QB = 3 * A // 2, 3 * B // 2
strip = 3 * (B - A) // 2
search.SUPPORT = [(i, j) for i in range(QA) for j in range(i + strip + 1) if i or j] + [(QA, QB)]

root = Path("general-runs") / f"A{A}-B{B}" / str(shard)
root.mkdir(parents=True, exist_ok=True)
start = time.monotonic()
counts = {"excluded": 0, "candidate": 0, "unresolved": 0}


def alarm(*_):
    raise TimeoutError("20-second case bound")


signal.signal(signal.SIGALRM, alarm)
case_id = -1
with gzip.open(root / "certificates.jsonl.gz", "wt") as out:
    for r in range(2, A, 2):
        for s in range(2, B - A + 1):
            for u in range(r + 1):
                for sigma, d, e in product([-1, 1], repeat=3):
                    case_id += 1
                    if case_id % 32 != shard:
                        continue
                    p = [[1, 0, 1], [A, B, 1], [r, 0, 1],
                         [(A + r) // 2, B // 2, 2 * sigma], [0, s, d], [u, 1, e]]
                    signal.alarm(20)
                    try:
                        result = search.solve({(i, j): F(v) for i, j, v in p})
                    except TimeoutError:
                        result = {"status": "unresolved", "reason": "case deadline"}
                    finally:
                        signal.alarm(0)
                    counts[result["status"]] += 1
                    out.write(json.dumps({"id": case_id, "p": p, **result}, sort_keys=True) + "\n")

summary = {
    "domain": f"post125-repeated-face-A{A}-B{B}-v1",
    "config": [A, B],
    "companion_top": [QA, QB],
    "q_support_size": len(search.SUPPORT),
    "shard": shard,
    "enumeration_complete": True,
    "counts": counts,
    "last_id": case_id,
    "seconds": time.monotonic() - start,
    "results_status": "pending independent replay",
}
(root / "status.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary), flush=True)

