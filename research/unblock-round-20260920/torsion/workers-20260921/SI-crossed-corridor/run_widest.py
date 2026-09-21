#!/usr/bin/env python3
"""Widest (max-min-margin) grid paths from each critical value to x0 = 0 carrying the ray pair; verify with the tracker."""
import sys, numpy as np
from si_region import *
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
h = float(sys.argv[2]) if len(sys.argv) > 2 else 0.1
qc = qcoef(lam)
xs, X, roots, Y, ok = build_grid(h=h, qc=qc)
i0 = j0 = int(round(7.0 / h))
for j in range(3):
    w, chain = widest_path(j, X, Y, roots, ok, (i0, j0), PAIR0[j])
    print(f"c_{j}: widest margin {w}")
    if chain is None: continue
    poly = [X[i, jj] for (i, jj, _) in chain]
    pair, fin, cr, labs = verify_polyline(j, poly, qc)
    print(f"   tracker crossings {len(cr)}; path nodes {len(chain)}")
    print("   vertices:", [complex(round(z.real, 2), round(z.imag, 2)) for z in poly[::max(1, len(poly)//14)]] + [complex(round(poly[-1].real,2), round(poly[-1].imag,2))])
    np.save(f'widest_c{j}.npy', np.array(poly))
