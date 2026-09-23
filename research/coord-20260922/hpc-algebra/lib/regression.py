"""Regression: the HPC code path (hstep.step + dump/load, no split, no msolve) must give
exactly the branch counts of the original in-memory engine (cex-shape-search/tree.py)
on cell88 with the same context (fixed Lstop).  Branch counts of these disjoint
decompositions depend on the variable context (factor order), so the per-layer
context counts are informational only.  usage: python3 regression.py LSTOP
"""
import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tree, target, hstep, families
from solver2 import State, solve_layer
LS = int(sys.argv[1])
# (1) original engine, in memory, fixed Lstop
rows, verdict, states = tree.run('cell88', Lstop=LS, tlimit=1000)
print('orig in-memory Lstop=%d' % LS, [r['branches'] for r in rows])
# (2) my dump/load path with FIXED Lstop context
mk = lambda L: target.mk88(Lstop=LS)()
o = {'msolve': False, 'sq_q': None}
st = hstep.new_stats(); ds = [None]; cnt = []
for L in range(LS + 1):
    new = []
    for d in ds:
        C = mk(L)
        S = hstep.fresh(C, False) if d is None else hstep.load(d, C)
        new += [hstep.dump(K, L) for K in hstep.step(S, L, o, st)]
    ds = new; cnt.append(len(ds))
print('hpc path fixed Lstop=%d' % LS, cnt)
fixed = cnt
# (3) my path with per-layer context mk(Lstop=L)
ds = [None]; cnt = []
for L in range(LS + 1):
    new = []
    for d in ds:
        C = target.mk88(Lstop=L)()
        S = hstep.fresh(C, False) if d is None else hstep.load(d, C)
        new += [hstep.dump(K, L) for K in hstep.step(S, L, o, st)]
    ds = new; cnt.append(len(ds))
print('hpc path per-layer ctx', cnt)

ok = fixed == [r['branches'] for r in rows]
print('REGRESSION', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
