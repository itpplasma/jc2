#!/usr/bin/env python3
"""Per-action cross-check: MV b1 (mv.py) vs reviewed global-Fox oracle (review-opus/oracle.py)."""
import sys, random, time
sys.path.insert(0, '../w3r1-l1-stable-letter-adapter/review-opus')
import oracle, mv
d = int(sys.argv[1]); u = int(sys.argv[2]); k = int(sys.argv[3]); N = d; n = d + 2
t = time.time(); acts, *_ = mv.admissible(d, u); print('enum', len(acts), round(time.time()-t, 1), 's')
random.seed(1); samp = random.sample(acts, min(k, len(acts))); bad = 0
R, A, B, Lc = oracle.rels(d, N, -2*N)
for (m, U, V, X, Y, S) in samp:
    P = {'m': m, 'U': U, 'V': V, 'X': X, 'Y': Y}
    for j, s in enumerate(S): P['s%d' % j] = s
    assert all(oracle.act(r, P, n) == tuple(range(n)) for r in R)
    bo, _ = oracle.b1_cover(P, list(P), R, n)
    bm, _ = mv.mv_b1(d, N, n, m, U, V, X, Y, S)
    bad += (bo != bm)
print(f'd={d} u={u}: {len(samp)} sampled actions, MV == oracle on {len(samp)-bad}, mismatches {bad}; {round(time.time()-t,1)} s')
