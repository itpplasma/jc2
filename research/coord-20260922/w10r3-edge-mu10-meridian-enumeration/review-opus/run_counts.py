import sys, re; sys.path.insert(0, '.')
from oracle import *
D = R + 'w10r3-edge-mu10-meridian-enumeration/'
txt = open(D + 'reps_L4_g2.g').read()
reps = []
for cyc in re.findall(r'\(([^()]*)\)', txt):
    c = [int(x) - 1 for x in cyc.replace(' ', '').split(',')]; p = list(range(10))
    for i in range(len(c)): p[c[i]] = c[(i + 1) % len(c)]
    reps.append(np.array(p, dtype=np.int8))
log = open(D + 'orbits_L4.log').read()
sizes = [int(x) for x in re.findall(r'\d+', log[log.index('orbit sizes'):log.index('wrote')])]
print('reps', len(reps), 'sizes', len(sizes), 'sum', sum(sizes))
C = cycle_class(10, 5); Ci = np.argsort(C, axis=1).astype(np.int8)
g1 = np.array([1, 2, 3, 4, 0, 5, 6, 7, 8, 9], dtype=np.int8)
# orbit check: conjugation orbit of each rep under centralizer, independent recompute of sizes
def ev(w, a1, a2, G3, G3i):
    W = np.tile(np.arange(10, dtype=np.int8), (len(G3), 1))
    for g, s in w:
        if g == 3: W = np.take_along_axis(G3 if s > 0 else G3i, W.astype(np.int64), axis=1)
        else:
            a = (a1 if g == 1 else a2); a = a if s > 0 else np.argsort(a); W = a[W]
    return np.all(W == np.arange(10), axis=1)
L4 = [free_reduce(w) for w in load_ext(R + 'w10r2-edge-r2-census/pres_L4.g')]
L7 = [free_reduce(w) for w in load_ext(R + 'w10r2-edge-r2-census/pres_L7.g')]
L5 = [free_reduce(w) for w in load_L5()]
c4 = [int(ev(L4[0], g1, r, C, Ci).sum()) for r in reps]
print('L4 rel1 pairs over reps x class =', sum(c4), ' weighted by orbit size =', sum(a * b for a, b in zip(c4, sizes)))
c7 = [bool(ev(L7[1], g1, r, C[:1], Ci[:1])[0]) for r in reps]
print('L7 reps passing rel2 =', sum(c7), ' weighted =', sum(s for s, ok in zip(sizes, c7) if ok))
ok5 = [r for r in reps if ev(L5[6], g1, r, C[:1], Ci[:1])[0] and ev(L5[7], g1, r, C[:1], Ci[:1])[0]]
cnt = 0
for r in ok5:
    m = ev(L5[1], g1, r, C, Ci) & ev(L5[2], g1, r, C, Ci); cnt += int(m.sum())
print('L5 reps passing (g1,g2) rels =', len(ok5), ' (g2,g3)-rel survivors =', cnt)
