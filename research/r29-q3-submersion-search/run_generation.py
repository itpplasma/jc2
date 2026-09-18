#!/usr/bin/env python3
"""Score one proposed generation. Not a JC2 proof.

Reads a JSON array of candidate parameter objects, certifies each one with
harness.score, and prints a compact summary plus the survivors. The model
that produced the JSON never sees the source construction or the oracle.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import harness as h


def main(path: str, show: int = 5) -> int:
    cands = json.loads(Path(path).read_text())
    rows, rejected = [], Counter()
    for i, cd in enumerate(cands):
        try:
            vals = h.from_repeated_root(cd["p"], cd["quartic"], cd["b"], cd["c"], cd["d0"])
            res = h.score(vals)
        except Exception as exc:                      # malformed proposal
            rejected[f"malformed: {type(exc).__name__}"] += 1
            continue
        if not res["ok"]:
            rejected[res["why"]] += 1
            continue
        rows.append((res["L"], i, cd))
    rows.sort(key=lambda r: r[0])
    print(f"proposed {len(cands)}, scored {len(rows)}, rejected {sum(rejected.values())}")
    for why, n in rejected.most_common():
        print(f"  rejected {n:3d}  {why}")
    if rows:
        dist = Counter(L for L, _, _ in rows)
        print("  L distribution:", dict(sorted(dist.items())))
        print(f"  best L = {rows[0][0]} (reference sample 24; critical-point-free is 0)")
        for L, i, cd in rows[:show]:
            print(f"    L={L:3d}  #{i}  p={cd['p']} quartic={cd['quartic']} "
                  f"b={cd['b']} c={cd['c']} d0={cd['d0']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "gen.json"))
