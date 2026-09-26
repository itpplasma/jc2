#!/usr/bin/env python3
"""Calibration + orbit bookkeeping for oracle.py (reviewer).
(a) mu=6 (3-cycle + 1^3) on the same puiseux=False presentations: positive control.
(b) mu=10 raw solutions: number of Centralizer(g1)-orbits (compare GAP raw counts 3/1/3)."""
import sys, itertools
import numpy as np
sys.path.insert(0, "review-opus")
from oracle import main

def closure(gens, n):
    idt = tuple(range(n)); G = {idt}; fr = [idt]
    while fr:
        nf = []
        for p in fr:
            for g in gens:
                q = tuple(int(g[p[i]]) for i in range(n))
                if q not in G:
                    G.add(q); nf.append(q)
        fr = nf
    return len(G)

for L in (5, 7, 8):
    raw, trans = main(f"pres_L{L}_x.g", 6, 3)
    orders = sorted({closure([np.array([1,2,0,3,4,5])] + [a, b], 6) for a, b in trans})
    print(f"  L{L} mu=6 transitive image orders: {orders}")

# centralizer of (0 1 2 3 4) in S_10 = <g1> x Sym{5..9}
g1 = [1,2,3,4,0,5,6,7,8,9]
cent = []
for k in range(5):
    for s in itertools.permutations(range(5, 10)):
        z = [(i + k) % 5 for i in range(5)] + list(s)
        cent.append(z)
def conj(p, z):  # z^-1 p z in GAP convention: i -> z(p(z^-1(i)))
    zi = [0]*10
    for i, zz in enumerate(z): zi[zz] = i
    return tuple(z[p[zi[i]]] for i in range(10))
for L in (5, 7, 8):
    raw, _ = main(f"pres_L{L}_x.g", 10, 5)
    S = {(tuple(int(v) for v in a), tuple(int(v) for v in b)) for a, b in raw}
    orbs = 0
    while S:
        a, b = S.pop(); orbs += 1
        for z in cent:
            S.discard((conj(a, z), conj(b, z)))
    print(f"  L{L} mu=10 raw Centralizer-orbits: {orbs}")
