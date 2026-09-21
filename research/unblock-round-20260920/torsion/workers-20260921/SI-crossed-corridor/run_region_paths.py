#!/usr/bin/env python3
"""Extract grid paths from si_region's BFS to x0 = 0 and to other targets and verify them with the independent tracker."""
import sys, numpy as np
from si_region import *
from si_explore import roots_at
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
qc = qcoef(lam); h = 0.1
xs, X, roots, Y, ok = build_grid(h=h, qc=qc)
i0 = j0 = int(round(7.0 / h))
targets = {'origin': (i0, j0)}
for j in range(3):
    parent, start = reachable(j, X, Y, ok, qc)
    for name, node in targets.items():
        for p in [PAIR0[j]] + [q_ for q_ in map(frozenset, itertools.combinations(range(4), 2)) if q_ != PAIR0[j]]:
            st = (node[0], node[1], p)
            if st not in parent: continue
            chain = extract_path(parent, st)
            poly = [X[i, jj] for (i, jj, _) in chain]
            pair, fin, cr, labs = verify_polyline(j, poly, qc)
            r0 = roots_at(X[node])
            idx = tuple(sorted(int(np.argmin(abs(r0 - fin[i]))) for i in pair))
            print(f"c_{j} -> {name} carrying {tuple(sorted(p))}: grid path length {len(chain)}, tracker pair at target (root idx) {idx}, crossings {len(cr)}")
            if len(cr) == 0 and p == PAIR0[j]:
                np.save(f'path_c{j}_{name}.npy', np.array(poly))
                # print a coarse version of the path
                print("   vertices:", [complex(round(z.real, 2), round(z.imag, 2)) for z in poly[::max(1, len(poly)//12)]] + [poly[-1]])
