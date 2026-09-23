"""w11r3 consumer. (1) LC tables from the orbifold equation + Euler lemma.
(2) mu=27 (N)-leaf/(1,9) configurations of w11r2 (structural list quoted from
w11r2 check_system.log) under LC. (3) first integer tuple of the uniform k=2
statement in the w11r2 D-model (no infinity-piece or o constraints).
Path A = reduced rules (delta=1+sum a, a=0 off unibranch singular points,
n_p formulas); Path B = raw (E1) Euler recomputation, as in w11r2."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
def short_patterns(P, Q, extra):   # short-cycle cone lists, at most 2-extra cones
    cp = [P // l for l in range(1, P) if P % l == 0]; cq = [Q // l for l in range(1, Q) if Q % l == 0]
    out = [((), ())]
    for k in range(1, 3 - extra):
        for sp in product([None] + cp, repeat=k):
            for sq in product([None] + cq, repeat=k):
                A = tuple(sorted(x for x in sp if x)); B = tuple(sorted(x for x in sq if x))
                if len(A) + len(B) == k: out.append((A, B))
    return set(out)
def lc(P, Q, e, smooth, cmax=None):
    """allowed (a,c,cones) at a (P,Q) point with M_j ramification e."""
    res = set()
    for c in range(1, (cmax or e) + 1):
        if e % c: continue
        for A, B in short_patterns(P, Q, 1 if c > 1 else 0):
            cones = list(A) + list(B) + ([c] if c > 1 else [])
            D = sum(1 - F(1, al) for al in A + B)
            a = (e * (P * Q - P - Q) + c * P * Q * (1 - D)) / F(P + Q)
            if a.denominator != 1 or a < 1 or a > (P - 1) * (e - 1) or a % c: continue   # Milnor: chi=n-P(e-1)<=1
            a = int(a); N = (e + a) // c
            # feasibility of short cycle lengths on N h-orbits
            if (N - sum(P // al for al in A)) % P or N < sum(P // al for al in A): continue
            if (N - sum(Q // al for al in B)) % Q or N < sum(Q // al for al in B): continue
            order = F(N * prod(cones), c * P * Q)       # |H_1| (Euler lemma)
            if order.denominator != 1: continue
            if smooth and (order != 1 or any(gcd(u, v) > 1 for i, u in enumerate(cones) for v in cones[i+1:])):
                continue
            res.add((a, c, tuple(sorted(cones)), int(order)))
    return res
print('(1) smooth-Y LC solutions (e,a,c,cones), e<=40:')
for P, Q in ((2, 3), (2, 5), (2, 7), (3, 4), (3, 5)):
    sol = sorted((e, a, c, cn) for e in range(2, 41) for a, c, cn, o in lc(P, Q, e, True))
    print('  (%d,%d):' % (P, Q), sol[:12], '... total', len(sol),
          '| a/e values', sorted({str(F(a, e)) for e, a, c, cn in sol}))
print('  trefoil smooth: every solution has e=2a:', all(e == 2 * a for e in range(2, 41) for a, *_ in lc(2, 3, e, True)))
# (2) mu=27
MU, L = 27, 9
struct = [(8, (3, 8, 8), 9, (18,)), (24, (3,), 9, (18,))]   # w11r2 check_system.log line 2
def e1_raw(d, sing, N_int, npt, nsing):
    chiC = [0 if s == 'node' else 1 for s in sing]; chiD = sum(chiC) - N_int
    return MU * (1 - chiD) + sum(d[i] * (chiC[i] - N_int - 1) for i in range(2)) + sum(npt) + sum(nsing)
def run27(smooth):
    out = []; mism = 0
    for d1, e1, d2, e2 in struct:
        delta = d1 + d2 - MU
        if delta < 1: continue
        for s1, s2 in product(('node', 'cusp'), repeat=2):
            opts = []
            for s, d, es in ((s1, d1, e1), (s2, d2, e2)):
                if s == 'node': opts.append([()] if 2 * d - MU >= 0 else [])
                else: opts.append([t for t in product(*[sorted({a for a, *_ in lc(2, 3, e, smooth)}) for e in es]) if sum(t) <= d])
            for t1, t2 in product(*opts):
                if sum(t1) + sum(t2) != delta - 1: continue          # (E1') path A
                nsing = [2 * d1 - MU if s1 == 'node' else d1 - sum(t1), 2 * d2 - MU if s2 == 'node' else d2 - sum(t2)]
                for Nint in range(1, L + 1):                          # any tangency pattern: n_p = delta
                    if e1_raw((d1, d2), (s1, s2), Nint, [delta] * Nint, nsing) != 1: mism += 1
                out.append((d1, e1, d2, e2, s1, s2, t1, t2, nsing))
    return out, mism
for sm in (True, False):
    o, mm = run27(sm)
    print('(2) mu=27 %s: feasible %d, pathB mismatches %d' % ('smooth Y' if sm else 'lens allowed', len(o), mm), o[:4])
print('    lens LC sets: e=3', sorted(lc(2, 3, 3, False)), ' e=18', sorted(lc(2, 3, 18, False)))
# (3) uniform k=2 statement in the w11r2 D-model (two polynomial (2,3) curves, L=9,
#     singular point node/cusp off the other curve), e_j>=2, smooth-Y LC at cusps.
def parts(n, mn=2):
    if n == 0: yield (); return
    for k in range(mn, n + 1):
        for p in parts(n - k, k): yield (k,) + p
first = {}
for mu in range(2, 31):
    for d1 in range(1, mu):
        for d2 in range(1, mu):
            delta = d1 + d2 - mu
            if delta < 1: continue
            for es1, es2 in product(list(parts(mu - d1)), list(parts(mu - d2))):
                for s1, s2 in product(('node', 'cusp'), repeat=2):
                    ok = True; asum = 0; nsing = []
                    for s, d, es in ((s1, d1, es1), (s2, d2, es2)):
                        if s == 'node':
                            ok &= 2 * d - mu >= 0; nsing.append(2 * d - mu)
                        else:
                            al = [sorted({a for a, *_ in lc(2, 3, e, True)}) for e in es]
                            if any(not x for x in al): ok = False; break
                            aa = sum(x[0] for x in al); asum += aa; nsing.append(d - aa); ok &= d - aa >= 0
                    if not ok or asum != delta - 1: continue
                    if e1_raw.__defaults__ is None and False: pass
                    raw = MU_ = None
                    # path B raw (E1) with this mu (9 transverse points, n_p=delta)
                    chiC = [0 if s == 'node' else 1 for s in (s1, s2)]
                    val = mu * (1 - (sum(chiC) - 9)) + sum((d1, d2)[i] * (chiC[i] - 10) for i in range(2)) + 9 * delta + sum(nsing)
                    key = 'cusp' if 'cusp' in (s1, s2) else 'nodal'
                    if key not in first: first[key] = (mu, d1, d2, es1, es2, s1, s2, delta, nsing, 'rawE1=%d' % val)
    if len(first) == 2: break
print('(3) first integer tuples (mu,d1,d2,e/C1,e/C2,sing,delta,n_sing,raw E1):', first)
