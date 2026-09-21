#!/usr/bin/env python3
"""Global bottleneck search: base point x0 and carried pairs (tree) maximizing the minimum
margin over the three widest paths and the tree geometry at x0.  Exploratory."""
import sys, numpy as np, itertools, collections
from si_region import *
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
h = float(sys.argv[2]) if len(sys.argv) > 2 else 0.1
qc = qcoef(lam)
xs, X, roots, Y, ok = build_grid(h=h, qc=qc)
B = {}; P = {}
for j in range(3):
    B[j], P[j] = widest_path(j, X, Y, roots, ok, None, None, all_states=True)
    print(f"c_{j}: states {len(B[j])}")
def tree_margin(pairs, Y0):
    edges = [tuple(sorted(p)) for p in pairs]
    if not tree_ok(pairs, Y0): return 0.0
    m = 1.0
    for e, f in itertools.combinations(edges, 2):
        common = set(e) & set(f)
        if common:
            c = common.pop(); u = Y0[[v for v in e if v != c][0]] - Y0[c]; v = Y0[[v for v in f if v != c][0]] - Y0[c]
            m = min(m, abs(np.imag(u * np.conj(v))) / (abs(u) * abs(v)))
        else:
            # disjoint chords: min distance between segments relative to length
            for (s1, s2) in ((e, f), (f, e)):
                a, b = Y0[s1[0]], Y0[s1[1]]
                for pnt in (Y0[s2[0]], Y0[s2[1]]):
                    z = (pnt - a) * np.conj(b - a); l = np.real(z) / abs(b - a) ** 2
                    d = abs(np.imag(z)) / abs(b - a) if 0 <= l <= 1 else min(abs(pnt - a), abs(pnt - b))
                    m = min(m, d / abs(b - a))
    return m
bynode = {j: collections.defaultdict(dict) for j in range(3)}
for j in range(3):
    for (i, jj, p), w in B[j].items(): bynode[j][(i, jj)][p] = w
best = []
for node in set(bynode[0]) & set(bynode[1]) & set(bynode[2]):
    i, jj = node
    for p0, w0 in bynode[0][node].items():
        for p1, w1 in bynode[1][node].items():
            for p2, w2 in bynode[2][node].items():
                tm = tree_margin((p0, p1, p2), Y[i, jj])
                if tm == 0: continue
                best.append((min(w0, w1, w2, tm), X[i, jj], tuple(sorted(p0)), tuple(sorted(p1)), tuple(sorted(p2)), w0, w1, w2, tm))
best.sort(key=lambda r: -r[0])
print("top configurations (bottleneck, x0, pairs, w0, w1, w2, tree margin):")
for r in best[:15]:
    print("  ", round(r[0], 4), np.round(r[1], 2), r[2:5], [round(v, 4) for v in r[5:]])
# save the best few
import pickle
pickle.dump((best[:50], {j: P[j] for j in range(3)}), open('global_best.pkl', 'wb'))
