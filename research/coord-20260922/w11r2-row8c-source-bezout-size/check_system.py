"""(N) leaf + partner (1,9) at mu=27: combined integer system (w11r2).
Path A: enumerate pieces (RH g=0, L4, L2 rules) and D-configurations, impose
 reduced (E1): delta=1+sum a_q, Bezout local i_p(delta-n_p)=I_Z>=0, n_p formulas.
Path B: for every surviving configuration recompute (E1) directly from Euler
 characteristics (no reduction) and check it equals 1.  Compact output."""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr
MU, L, R_S1 = 27, 9, 4          # r+s-1 = 4 for (2,3)
def o_miss(e):
    from math import gcd; return e // gcd(e, R_S1)
def rh_ok(B, b, cones):         # base orbifold of cable-space lift, genus 0
    # chi_orb(P_i base)=-2/3 ; upstairs = B*(-2/3) = 2 - b - sum(1-1/c)
    return Fr(-2, 3) * B == 2 - b - sum(1 - Fr(1, c) for c in cones)
def core_lifts(B):              # local base degrees delta|3 summing to B -> cones 3/delta
    out = []
    for k3 in range(B // 3 + 1):
        out.append([1] * k3 + [3] * (B - 3 * k3))
    return out
def inner_options(o, deg):      # multisets of inner tori (kind, e_or_t, degree)
    kinds = [('R', o, o)] + [('M', e, e) for e in range(1, MU + 1) if o_miss(e) == o]
    res = []
    def rec(i, left, cur):
        if left == 0: res.append(tuple(cur)); return
        for j in range(i, len(kinds)):
            if kinds[j][2] <= left: rec(j, left - kinds[j][2], cur + [kinds[j]])
    rec(0, deg, []); return res
# ---- P2 side: single piece Q of degree 27, o=9 (review-opus repair), base degree 3
Qs = []
for inner in inner_options(9, 27):
    for outer_rest in ([2], [1, 1]):          # base degrees of the other lifts of T
        outer = [1] + outer_rest              # T~ has d_2=1
        b = len(inner) + len(outer)
        for cl in core_lifts(3):
            if rh_ok(3, b, cl): Qs.append((inner, tuple(outer_rest)))
print('Q pieces (inner, other outer base degrees):', sorted(set(Qs)))
# ---- P1 side: leaf (deg 9) + pieces glued to Q's other outer tori
sols = set()
for innerQ, orest in set(Qs):
    d2 = sum(t for k, t, _ in innerQ if k == 'R'); eQ = [e for k, e, _ in innerQ if k == 'M']
    # L4 across each other torus: degree 9*d2t, (d1t,o1): d1t*o1=9*d2t, d1t|5*9, d2t|5*o1
    tori = [[(a, 9 * dt // a) for a in range(1, 9 * dt + 1) if 9 * dt % a == 0
             and 45 % a == 0 and (5 * (9 * dt // a)) % dt == 0] for dt in orest]
    # pieces: either one piece per torus or one piece with both (same o)
    groupings = [[[0], [1]], [[0, 1]]] if len(orest) == 2 else [[[0]]]
    for grp in groupings:
        def rec(gi, acc):
            if gi == len(grp):
                sols.add((d2, tuple(sorted(eQ)), tuple(sorted(acc)))); return
            idx = grp[gi]
            from itertools import product
            for ch in product(*[tori[i] for i in idx]):
                if len({o for _, o in ch}) != 1: continue
                o = ch[0][1]; deg = sum(9 * orest[i] for i in idx); B = deg // o
                for inner in inner_options(o, deg):
                    b = len(inner) + len(idx)
                    if any(rh_ok(B, b, cl) for cl in core_lifts(B)):
                        rec(gi + 1, acc + list(inner))
        rec(0, [])
glob = set()
for d2, eQ, inner in sols:
    d1 = 6 + sum(t for k, t, _ in inner if k == 'R'); e1 = tuple(sorted([3] + [e for k, e, _ in inner if k == 'M']))
    if d2 >= 1: glob.add((d1, e1, d2, eQ))     # d2>=1: M over C1 meets closure(A2) with L=9
print('structural solutions (d1,e over C1,d2,e over C2):', sorted(glob))
# ---- D level.  C_i polynomial (2,3) curves: one singular point, node or cusp.
# Placement: sing point off the other curve (placements on the other curve are
# listed separately with a free a>=0, i.e. weaker constraints).
def parts(n, mx=None):
    mx = mx or n
    if n == 0: yield (); return
    for k in range(min(n, mx), 0, -1):
        for p in parts(n - k, k): yield (k,) + p
def e1_direct(d, sing, ip, npt, nsing):
    """Path B: 1 = mu chi(A2-D) + sum d_i chi(C_i - P) + sum n_p, raw Euler."""
    chiC = [0 if s == 'node' else 1 for s in sing]          # nodal cubic chi 0, cuspidal 1
    N = len(ip); chiD = chiC[0] + chiC[1] - N
    chiCP = [chiC[i] - N - 1 for i in range(2)]             # sing point off other curve
    return MU * (1 - chiD) + d[0] * chiCP[0] + d[1] * chiCP[1] + sum(npt) + sum(nsing)
feas = []; mism = 0; tried = 0
for d1, e1, d2, e2 in sorted(glob):
    delta = d1 + d2 - MU
    if delta < 1: continue                                   # (E1): delta = 1 + sum a >= 1
    for s1 in ('node', 'cusp'):
        for s2 in ('node', 'cusp'):
            for ip in parts(L):
                tried += 1
                budget = delta - 1                            # sum of all a_q
                # singular points: node a=0 ; cusp: each M_j over C_i has 1<=a<=e_j-1
                need = 0; nsing = []; ok = True; free_tan = sum(1 for i in ip if i >= 2)
                cusp_a = []
                for s, d, es in ((s1, d1, e1), (s2, d2, e2)):
                    if s == 'node':
                        nsing.append(2 * d - MU)
                        if 2 * d - MU < 0: ok = False
                    else:
                        need += len(es); cusp_a.append((d, es))
                if not ok or need > budget: continue
                # choose: cusp a's minimal (=1 each), put remaining budget where n>=0 allows
                rem = budget - need
                cap_cusp = sum(min(e - 1, d) - 1 for d, es in cusp_a for e in es)
                cap_tan = free_tan * delta                     # n_p = delta - sum a >= 0
                if rem > cap_cusp + cap_tan: continue
                # build one explicit assignment: fill cusps first, then tangencies
                a_c = []; r = rem
                for d, es in cusp_a:
                    aa = []
                    for e in es:
                        x = min(r, min(e - 1, d) - 1); aa.append(1 + x); r -= x
                    if sum(aa) > d: ok = False
                    a_c.append((d, aa))
                if not ok: continue
                npt = []
                for i in ip:
                    if i >= 2: x = min(r, delta); r -= x; npt.append(delta - x)
                    else: npt.append(delta)
                if r: continue
                it = iter(a_c)
                nsing = [2 * d1 - MU if s1 == 'node' else None, 2 * d2 - MU if s2 == 'node' else None]
                for k, s in enumerate((s1, s2)):
                    if s == 'cusp':
                        d, aa = next(it); nsing[k] = d - sum(aa)
                bez = sum(i * n for i, n in zip(ip, npt)); IZ = L * delta - bez
                val = e1_direct((d1, d2), (s1, s2), ip, npt, nsing)
                if val != 1: mism += 1
                feas.append((d1, e1, d2, e2, s1, s2, ip, tuple(npt), tuple(nsing), IZ, a_c))
print('D-configs tried', tried, 'feasible', len(feas), 'pathB (E1) mismatches', mism)
for f in feas[:3]: print('  survivor', f)
print('distinct (d1,d2,sing types) feasible:', sorted({(f[0], f[2], f[4], f[5]) for f in feas}))
