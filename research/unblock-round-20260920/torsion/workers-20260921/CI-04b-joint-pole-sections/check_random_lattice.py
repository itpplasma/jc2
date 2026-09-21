#!/usr/bin/env python3
"""Mutation control for the lattice observation: random trees satisfying only
(F_A), (F_B), (Sec) (fibre-consistent corner multiplicities, section weights
-n_c/n_i, -m_c/n'_k) with FREE D-type weights (adjunction dropped).  Reports
how often mu | det(M); a counterexample shows the observation of section 4
is not a fibre/section lattice identity alone."""
import random
from fractions import Fraction
import abstract_search as A
random.seed(1)
A.W = 6
stats = {'tested': 0, 'div': 0, 'nondiv': 0}
examples = []
for trial in range(400000):
    c = random.randint(1, 4)
    cedges = random.choice(A.unlabeled_trees(c))
    cw = [random.randint(-6, -1) for _ in range(c)]
    WC = [[0] * c for _ in range(c)]
    for i in range(c):
        WC[i][i] = cw[i]
    for a, b in cedges:
        WC[a][b] = WC[b][a] = 1
    if not A.neg_def(WC):
        continue
    WCf = [[Fraction(x) for x in row] for row in WC]
    bp, bq = random.randint(1, 3), random.randint(1, 3)
    pd = [(random.randrange(c), random.randint(1, 4)) for _ in range(bp)]
    qd = [(random.randrange(c), random.randint(1, 4)) for _ in range(bq)]
    mu = sum(n for _, n in pd)
    if mu != sum(n for _, n in qd):
        continue
    rhs = [Fraction(0)] * c
    for a, nk in qd:
        rhs[a] -= nk
    mC = A.solve_frac(WCf, rhs)
    if mC is None or any(x <= 0 or x.denominator != 1 for x in mC):
        continue
    rhs = [Fraction(0)] * c
    for a, ni in pd:
        rhs[a] -= ni
    nC = A.solve_frac(WCf, rhs)
    if nC is None or any(x <= 0 or x.denominator != 1 for x in nC):
        continue
    mC = [int(x) for x in mC]
    nC = [int(x) for x in nC]
    if any(mC[a] != 1 for a, _ in pd) or any(nC[a] != 1 for a, _ in qd):
        continue
    if any(nC[a] % ni for a, ni in pd) or any(mC[a] % nk for a, nk in qd):
        continue
    j = random.randint(0, 2)
    dd = [(random.randrange(c), random.randint(-6, 4)) for _ in range(j)]
    wts = list(cw)
    edges = list(cedges)
    for a, ni in pd:
        edges.append((a, len(wts)))
        wts.append(-nC[a] // ni)
    for a, nk in qd:
        edges.append((a, len(wts)))
        wts.append(-mC[a] // nk)
    for a, w in dd:
        edges.append((a, len(wts)))
        wts.append(w)
    r = len(wts)
    M = [[0] * r for _ in range(r)]
    for i in range(r):
        M[i][i] = wts[i]
    for a, b in edges:
        M[a][b] = M[b][a] = 1
    d = A.det_int(M)
    stats['tested'] += 1
    if d % mu == 0:
        stats['div'] += 1
    else:
        stats['nondiv'] += 1
        if len(examples) < 5:
            examples.append((mu, d, c, cedges, cw, mC, nC, pd, qd, dd))
print(stats)
for e in examples:
    print('counterexample (mu, det, c, edges, corner w, m_C, n_C, Ps, Qs, Dd(corner,weight)):', e)
