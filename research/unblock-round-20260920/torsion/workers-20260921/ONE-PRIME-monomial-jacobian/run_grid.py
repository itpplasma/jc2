#!/usr/bin/env python3
"""Grid driver for keller_search.run: full-mode target system plus solver controls.
Usage: python3 run_grid.py <tag>   (tag selects a predefined grid; see below)
Every case is bounded by --timeout (default 300 s); results are printed one per line.
"""
import sys
from fractions import Fraction
from keller_search import run

WD = "/mnt/storage/claude-scratch/jc2/one-prime"
T = 300

def F(d):
    return {k: Fraction(v) for k, v in d.items()}

grids = {
    # (q, n, beta, a, b, mode, char)
    "controls": [
        (1, 3, F({1: 1}), 1, 1, "none", "32003"),
        (1, 3, F({1: 1}), 2, 1, "Ponly", "32003"),
        (1, 3, F({1: 1}), 2, 1, "Qonly", "32003"),
        (1, 4, F({1: 1, 2: -2}), 3, 1, "Ponly", "32003"),
        (2, 5, F({2: 1}), 2, 1, "Ponly", "32003"),
        (2, 5, F({2: 1}), 2, 1, "Qonly", "32003"),
    ],
    "e2": [  # e = 2 (n = q+2), several torsors
        (1, 3, F({1: 1}), a, b, "full", "32003") for a in (2, 3, 4, 5) for b in range(1, a)
    ] + [
        (1, 3, F({1: 1}), a, b, "full", "0") for a in (2, 3) for b in range(1, a)
    ] + [
        (1, 3, F({2: 1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (1, 3, F({1: 1, 2: 3}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (2, 4, F({1: 1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (2, 4, F({3: 1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ],
    "e3": [
        (1, 4, F({1: 1}), a, b, "full", "32003") for a in (2, 3, 4, 5) for b in range(1, a)
    ] + [
        (1, 4, F({2: 1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (1, 4, F({3: 1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (1, 4, F({1: 2, 3: -1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (2, 5, F({2: 1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (2, 5, F({1: 1, 2: 1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (3, 6, F({1: 1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ],
    "degenerate": [  # e = 1 and trivial torsor beta = 0: Lemma 1 predicts EMPTY as well
        (1, 2, F({1: -1}), a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (2, 3, F({1: 1}), a, b, "full", "32003") for a in (2, 3) for b in range(1, a)
    ] + [
        (1, 3, {}, a, b, "full", "32003") for a in (2, 3, 4) for b in range(1, a)
    ] + [
        (2, 5, {}, a, b, "full", "32003") for a in (2, 3) for b in range(1, a)
    ],
    "bigger": [
        (1, 3, F({1: 1}), 6, b, "full", "32003") for b in (1, 2, 3, 4, 5)
    ] + [
        (1, 4, F({1: 1}), 6, b, "full", "32003") for b in (1, 2, 3, 4, 5)
    ] + [
        (1, 5, F({1: 1, 3: 1}), a, b, "full", "32003") for a in (3, 4, 5) for b in range(1, a)
    ] + [
        (1, 3, F({1: 1}), 8, b, "full", "32003") for b in (2, 3, 5, 7)
    ],
}

def _one(args):
    q, n, beta, a, b, mode, ch = args
    return run(q, n, beta, a, b, mode, ch, T, WD)

if __name__ == "__main__":
    # parallel driver: python3 run_grid.py <tag> [nproc]; each case bounded by T seconds
    from multiprocessing import Pool
    tag = sys.argv[1]
    npr = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    with Pool(npr) as pool:
        list(pool.imap_unordered(_one, grids[tag]))
