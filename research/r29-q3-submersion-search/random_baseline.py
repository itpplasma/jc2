#!/usr/bin/env python3
"""Random-search control for the q=3 submersion pilot. Not a JC2 proof.

The point of the loop is that a model proposes better candidates than chance.
That claim is empty without this baseline: same space, same constraints, same
oracle, candidates drawn uniformly from small rationals.
"""
import random, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import harness as h

VALS = [str(v) for v in range(-6, 7)] + [f"{a}/{b}" for a in (-3,-1,1,3) for b in (2,3)]

def main(n=300, seed=0):
    rng = random.Random(seed)
    best, dist = None, Counter()
    for _ in range(n):
        while True:
            b = [rng.choice(VALS) for _ in range(3)]
            d0 = rng.choice(VALS)
            from fractions import Fraction as F
            if F(b[1]) + F(d0) != 0:
                break
        cand = dict(p=rng.choice(VALS),
                    quartic=[rng.choice(VALS) for _ in range(4)],
                    b=b, c=[rng.choice(VALS) for _ in range(3)], d0=d0)
        try:
            v = h.from_repeated_root(cand["p"], cand["quartic"], cand["b"], cand["c"], cand["d0"])
            r = h.score(v)
        except Exception:
            continue
        if not r["ok"]:
            continue
        dist[r["L"]] += 1
        if best is None or r["L"] < best[0]:
            best = (r["L"], cand)
    print(f"random baseline: n={n} scored={sum(dist.values())} "
          f"best L={best[0] if best else None}")
    print("  dist:", dict(sorted(dist.items())))
    if best:
        print("  best:", best[1])

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
