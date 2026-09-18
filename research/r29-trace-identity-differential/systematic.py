#!/usr/bin/env python3
"""Parametrization-first systematic sweep. Not a JC2 proof.

Validity is guaranteed by construction: choose x(t), y(t) first, then set
P = x + x^k * y so that P(x(t), y(t)) = c holds identically. This covers the
higher-order-escape direction the banked controls stop at (order 2) without
relying on any proposer.
"""
import itertools, json, sys
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).parent))
import differential as D

x, y, c, t = D.x, D.y, D.c, D.t


def cases():
    out = []
    for k in (1, 2, 3, 4, 5):                     # escape order at t -> 0
        P = x + x**k * y
        param = (t, (c - t) / t**k)
        for Q in (y, x, x + y, x * y, P, P**2, x**2, y**2):
            for f in (x, y, x**2, x * y, y**2, x**3, x**2 * y, y**3):
                out.append((f"k={k} Q={Q} f={f}", P, Q, f, param, [0, sp.oo]))
    for m in (2, 3, 4):                           # pure power fibres
        P = x + y**m
        param = (c - t**m, t)
        for Q in (y, x, x * y, P, y**2):
            for f in (x, y, x**2, x * y, y**3):
                out.append((f"m={m} Q={Q} f={f}", P, Q, f, param, [sp.oo]))
    return out


def main(limit=None):
    from collections import Counter
    tally, dis = Counter(), []
    cs = cases()[:limit]
    for name, P, Q, f, param, punct in cs:
        v, det = D.compare(P, Q, f, param, punct)
        tally[v] += 1
        if v == "DISAGREE":
            dis.append((name, P, Q, f, param, det))
    print(f"systematic sweep: {len(cs)} cases  {dict(tally)}")
    for name, P, Q, f, param, det in dis[:6]:
        print(f"  DISAGREE {name}: P={P} Q={Q} f={f} param={param}")
        print(f"    lhs={det['lhs']}  rhs={det['rhs']}  diff={det['diff']}")
    return dis


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
