# 2-adic tropical prevariety of the Keller conditions u_k(b, 1) = 0, 2n+2 <= k <= 4n+2, in the coefficients b_1..b_n of beta.
# For each subset Z of {1..n-1} with b_i = 0 (i in Z) and b_i != 0 otherwise (b_n != 0): MILP with x_i = v_2(b_i);
# every condition needs its minimal term (v_2(coefficient) + e.x) attained at least twice (or the condition is identically 0).
import sys, time, itertools
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'higher-n'))
from common import conditions_beta
from sage.all import QQ
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
def v2(q):
    q = QQ(q); return q.valuation(2)
def check(n, polys, nonzero, B=60.0, tl=60, thmB=True, eps=1e-4):
    idx = sorted(nonzero); nx = len(idx)
    eqs = []
    for f in polys:
        terms = {}
        for c, m in zip(f.coefficients(), f.monomials()):
            e = m.exponents()[0]
            if any(e[i - 1] > 0 for i in range(1, n + 1) if i not in nonzero): continue
            terms[tuple(e[i - 1] for i in idx)] = terms.get(tuple(e[i - 1] for i in idx), 0) + c
        terms = [(v2(c), np.array(e, float)) for e, c in terms.items() if c != 0]
        if len(terms) == 0: continue          # identically zero on this stratum
        if len(terms) == 1: return 'INFEASIBLE (monomial condition)'
        eqs.append(terms)
    nz = sum(len(t) for t in eqs); ns = nx if thmB else 0; nv = nx + len(eqs) + nz + ns; M = 50 * B
    rows, lo, hi = [], [], []; zoff = nx + len(eqs); zi = 0
    for qi, T in enumerate(eqs):
        zrow = np.zeros(nv)
        for c, e in T:
            r = np.zeros(nv); r[:nx] = e; r[nx + qi] = -1; rows.append(r); lo.append(-c); hi.append(np.inf)
            r = np.zeros(nv); r[:nx] = e; r[nx + qi] = -1; r[zoff + zi] = M; rows.append(r); lo.append(-np.inf); hi.append(M - c)
            zrow[zoff + zi] = 1; zi += 1
        rows.append(zrow); lo.append(2); hi.append(np.inf)
    soff = zoff + nz
    if thmB:
        srow = np.zeros(nv)
        for i in range(nx):
            r = np.zeros(nv); r[i] = 1; r[soff + i] = 2 * B; rows.append(r); lo.append(-np.inf); hi.append(-0.5 - eps + 2 * B)
            srow[soff + i] = 1
        rows.append(srow); lo.append(1); hi.append(np.inf)
    lb = np.concatenate([np.full(nx, -B), np.full(len(eqs), -40 * B), np.zeros(nz + ns)])
    ub = np.concatenate([np.full(nx, B), np.full(len(eqs), 40 * B), np.ones(nz + ns)])
    integ = np.concatenate([np.zeros(nx + len(eqs)), np.ones(nz + ns)])
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(np.array(rows), lo, hi), integrality=integ,
               bounds=Bounds(lb, ub), options={'time_limit': tl})
    if res.status == 0: return 'FEASIBLE v=' + str([round(float(t), 3) for t in res.x[:nx]])
    return {2: 'INFEASIBLE', 1: 'TIME LIMIT'}.get(res.status, 'status %d' % res.status)
if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1].split(',')]:
        t0 = time.time()
        R, w, u, conds = conditions_beta(n, QQ, homog=False)
        print('n=%d: %d conditions, monomials per condition %s (%.1fs)' % (n, len(conds), [len(f.monomials()) for f in conds], time.time() - t0))
        for zs in itertools.chain.from_iterable(itertools.combinations(range(1, n), s) for s in range(n)):
            nonzero = set(range(1, n + 1)) - set(zs)
            print('   zero coords %s: %s' % (list(zs) or '-', check(n, conds, nonzero)))
            sys.stdout.flush()
