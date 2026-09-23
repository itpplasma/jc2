#!/usr/bin/env python3
"""Calibrate oracle_glemma's enumerator on the reviewed T(2,5) (4,10) model:
bm2 oracle_a/control logs report (without slope) j5e8:5, j13e5:0, j13e6:4,
j7e6:5, j3e5:0, j1e9:2. Same enumerator, cone order 5, B=13-j."""
from fractions import Fraction as F
from math import gcd
from itertools import product
import sys
s = int(sys.argv[1]) if len(sys.argv) > 1 else 5
chi = 1 - F(1, 2) - F(s - 1, s)
QR = set()
for q in range(1, 300):
    for r in range(0, 300):
        for a2, a7 in product((0, 1), repeat=2):
            if (q + r)*chi == 1 - F(a2, 2) - F((s - 1)*a7, s) - r:
                QR.add((q, r))
def comps(total, parts):
    if parts == 1:
        yield (total,); return
    for x in range(1, total - parts + 2):
        for rest in comps(total - x, parts - 1): yield (x,) + rest
def cands(L, D):
    out = []
    for n in range(1, L + 1):
        if L % n or D % n: continue
        q = L//n; r = D//n - q
        if r < 0 or (q, r) not in QR: continue
        if r == 0 and gcd(D, 2*s) != 1: continue
        out.append((L, D, n, q, r))
    return out
def survivors(e, B):
    G = gcd(e, B) if B else e
    N = e//G; out = []
    for k in range(0, G + 1):
        for t in range(1, G + 2):
            for v in ((0,) if B == 0 else (0, 1)):
                if 2*(t - 1) + v != G - k: continue
                for Ls in comps(N*(G + k), t):
                    for Ds in comps(2*e, t):
                        cs = [cands(L, D) for L, D in zip(Ls, Ds)]
                        if all(cs):
                            for choice in product(*cs):
                                key = (k, t, v, tuple(sorted(choice)))
                                if key not in out: out.append(key)
    return out
cells = [(5, 8), (13, 5), (13, 6), (7, 6), (3, 5), (1, 9)] if s == 5 else \
        [(5, 3), (11, 3), (17, 3), (3, 7), (5, 9), (1, 4)]
for j, e in cells:
    B = (13 - j) if s == 5 else (17 - j)
    sv = survivors(e, B)
    print('s=%d j=%d e=%d B=%d: %d records' % (s, j, e, B, len(sv)), sv[:6])
