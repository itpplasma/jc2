# Reviewer oracle (independent of wk_enum.py / xcheck_t.py; no imports from them).
# Different code path: covering complex of the FREE-BY-CYCLIC presentation <a0,a1,a2,t | t^-1 a_k t = a_{k+1}>
# (bb1 s.1), x = a0^-1 a1^-1 t and y = a2 a1 a0 are WORDS lifted in that complex; H_1 via spanning tree + own SNF.
# t enumerated structurally: tau (order | 3) on h_1-cycles, bijections commuting with h_1.
import sys, itertools
from fractions import Fraction
H1V, H2V = (3, 2), (2, 3)
SIGN = int(sys.argv[2]) if __name__ == "__main__" and len(sys.argv) > 2 else -1   # -1: sigma = h^-1 m^4 (reviewed); +1: control h m^4
def lattices(N):
    for A in range(1, N + 1):
        if N % A: continue
        C = N // A
        for B in range(C): yield (A, B, C)
def red(L, u, v):
    A, B, C = L; k = u // A; u -= k * A; v -= k * B; return (u, v % C)
def order(L, w):
    k, p = 1, red(L, *w)
    while p != (0, 0): k += 1; p = red(L, k * w[0], k * w[1])
    return k
def snf_diag(M, ncols):
    M = [r[:] for r in M if any(r)]; diag = []; c0 = 0
    while M:
        piv = min(((abs(x), i, j) for i, r in enumerate(M) for j, x in enumerate(r) if x), default=None)
        if piv is None: break
        _, i, j = piv; done = False
        while not done:
            done = True; p = M[i][j]
            for k in range(len(M)):
                if k != i and M[k][j]:
                    q = M[k][j] // p; M[k] = [a - q * b for a, b in zip(M[k], M[i])]
                    if M[k][j]: done = False
            for k in range(ncols):
                if k != j and M[i][k]:
                    q = M[i][k] // p
                    for r in M: r[k] -= q * r[j]
                    if M[i][k]: done = False
            if not done:
                _, i, j = min(((abs(x), a, b) for a, r in enumerate(M) for b, x in enumerate(r) if x))
        diag.append(abs(M[i][j])); M.pop(i); M = [r for r in M if any(r)]
    return diag
def qrank(rows):
    rows = [[Fraction(x) for x in r] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c] / rows[rk][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def analyse(L, t):
    pts = [(i, j) for i in range(L[0]) for j in range(L[2])]; idx = {p: n for n, p in enumerate(pts)}; N = len(pts)
    T = [idx[t[p]] for p in pts]; Ti = [0] * N
    for s in range(N): Ti[T[s]] = s
    XY = [idx[red(L, p[0] + 1, p[1] + 1)] for p in pts]
    a = [[0] * N for _ in range(3)]
    a[0] = [XY[Ti[s]] for s in range(N)]                     # s.a0 = ((s.t^-1).x).y
    for k in (1, 2): a[k] = [T[a[k - 1][Ti[s]]] for s in range(N)]   # a_k = t^-1 a_{k-1} t
    G = {'a0': a[0], 'a1': a[1], 'a2': a[2], 't': T}
    Ginv = {g: [0] * N for g in G}
    for g in G:
        for s in range(N): Ginv[g][G[g][s]] = s
    gens = ['a0', 'a1', 'a2', 't']; E = {(s, g): n for n, (s, g) in enumerate((s, g) for s in range(N) for g in gens)}
    def lift(word, s):
        v = [0] * len(E)
        for g, e in word:
            if e == 1: v[E[(s, g)]] += 1; s = G[g][s]
            else: s = Ginv[g][s]; v[E[(s, g)]] -= 1
        return v, s
    X = [('a0', -1), ('a1', -1), ('t', 1)]; Y = [('a2', 1), ('a1', 1), ('a0', 1)]
    for s in range(N):   # Lemma P consistency: words x, y act as translations
        assert lift(X, s)[1] == idx[red(L, pts[s][0] + 1, pts[s][1])]
        assert lift(Y, s)[1] == idx[red(L, pts[s][0], pts[s][1] + 1)]
    rel = []
    for s in range(N):
        for k in range(3):
            v, e = lift([('t', -1), ('a%d' % k, 1), ('t', 1), ('a%d' % ((k + 1) % 3), -1)], s); assert e == s; rel.append(v)
    h = [('t', 1)] * 3; m = [('a0', 1)]
    seen, orbs = set(), []
    for s in range(N):
        if s in seen: continue
        orb, st = {s}, [s]
        while st:
            u = st.pop()
            for w in (lift(m, u)[1], lift(h, u)[1]):
                if w not in orb: orb.add(w); st.append(w)
        seen |= orb; orbs.append(sorted(orb))
    sig = ([('t', -1)] * 3 if SIGN == -1 else [('t', 1)] * 3) + m * 4
    opts = []
    for O in orbs:
        o_ = []
        if all(lift(m, u)[1] == u for u in O): o_.append(('R', m))
        if all(lift(sig, u)[1] == u for u in O): o_.append(('M', sig))
        if not o_: return []
        opts.append((O, o_))
    # spanning tree of 1-skeleton
    parent = {0: None}; st = [0]; tree = set()
    while st:
        u = st.pop()
        for g in gens:
            for w, e in ((G[g][u], E[(u, g)]), (Ginv[g][u], E[(Ginv[g][u], g)])):
                if w not in parent: parent[w] = u; tree.add(e); st.append(w)
    keep = [e for e in range(len(E)) if e not in tree]
    proj = lambda v: [v[e] for e in keep]
    out = []
    import math
    hc = []  # h-cycles and tau-fixed count (cone-3 fibres)
    sn = set()
    for s in range(N):
        if s in sn: continue
        c = {s}; u = lift(h, s)[1]
        while u != s: c.add(u); u = lift(h, u)[1]
        sn |= c; hc.append(c)
    n3 = sum(1 for c in hc if lift([('t', 1)], min(c))[1] in c)
    for choice in itertools.product(*[o_ for _, o_ in opts]):
        R = [proj(v) for v in rel]; cones = [3] * n3; types = []
        for (O, _), (typ, w) in zip(opts, choice):
            for u in O: R.append(proj(lift(w, u)[0]))
            e = len(O); types.append((typ, e))
            if typ == 'M' and 4 // math.gcd(e, 4) > 1: cones.append(4 // math.gcd(e, 4))
        diag = snf_diag(R, len(keep)); rk = len(keep) - len(diag); tors = [d for d in diag if d > 1]
        b1 = (L[0], L[1]); b2 = (0, L[2])
        z1 = proj(lift(X * b1[0] + Y * b1[1], 0)[0]); z2 = proj(lift(Y * b2[1], 0)[0])
        lam = None
        if rk == 1 and not tors:
            basis = rref(R)
            r1 = reduce_mod(basis, z1); r2 = reduce_mod(basis, z2)
            # kernel of (p,q) -> p r1 + q r2 (rank-1 by H_1 = Z)
            i = next((i for i in range(len(r1)) if r1[i] or r2[i]), None)
            p, q = r2[i], -r1[i]
            assert all(p * a_ + q * b_ == 0 for a_, b_ in zip(r1, r2))
            den = math.lcm(p.denominator, q.denominator); p, q = int(p * den), int(q * den)
            g = math.gcd(p, q); p, q = p // g, q // g
            lam = (p * b1[0], p * b1[1] + q * b2[1])
        out.append((tuple(sorted(types)), tuple(sorted(cones)), rk, tuple(tors), lam))
    return out
def rref(rows):
    rows = [[Fraction(x) for x in r] for r in rows if any(r)]; piv = []; rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]; f = rows[rk][c]; rows[rk] = [x / f for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                g = rows[i][c]; rows[i] = [a - g * b for a, b in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    return list(zip(piv, rows[:rk]))
def reduce_mod(basis, v):
    v = [Fraction(x) for x in v]
    for c, r in basis:
        if v[c]: g = v[c]; v = [a - g * b for a, b in zip(v, r)]
    return v
def hcycles(L):
    pts = [(i, j) for i in range(L[0]) for j in range(L[2])]; seen = set(); cyc = []
    for p in pts:
        if p in seen: continue
        c = [p]; u = red(L, p[0] + 3, p[1] + 2)
        while u != p: c.append(u); u = red(L, u[0] + 3, u[1] + 2)
        seen |= set(c); cyc.append(c)
    return cyc
def taus(items):   # permutations of order dividing 3, as (fixed list, list of ordered triples)
    if not items: yield [], []; return
    f, rest = items[0], items[1:]
    for fx, tr in taus(rest): yield [f] + fx, tr
    for i, j in itertools.combinations(range(len(rest)), 2):
        others = [r for k, r in enumerate(rest) if k not in (i, j)]
        for fx, tr in taus(others):
            yield fx, tr + [(f, rest[i], rest[j])]; yield fx, tr + [(f, rest[j], rest[i])]
def all_t(L, cap):
    cyc = hcycles(L); o = len(cyc[0]); hs = lambda p, k: red(L, p[0] + 3 * k, p[1] + 2 * k)
    k1 = next((k for k in range(o) if (3 * k) % o == 1 % o), None)
    cnt = 0
    for fx, tr in taus(list(range(len(cyc)))):
        if fx and k1 is None: continue
        base = {}
        for c in fx:
            for p in cyc[c]: base[p] = hs(p, k1)
        for ch in itertools.product(range(o), repeat=2 * len(tr)):
            t = dict(base)
            for n, (c1, c2, c3) in enumerate(tr):
                p1 = cyc[c1][0]; p2 = hs(cyc[c2][0], ch[2 * n]); p3 = hs(cyc[c3][0], ch[2 * n + 1])
                for k in range(o):
                    t[hs(p1, k)] = hs(p2, k); t[hs(p2, k)] = hs(p3, k); t[hs(p3, k)] = hs(p1, k + 1)
            cnt += 1
            if cnt > cap: return
            yield t
if __name__ == '__main__':
    import collections
    d = int(sys.argv[1]); N = 9 * d; cap = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
    for L in lattices(N):
        if not red(L, 18, 27) == (0, 0) or order(L, H2V) != 9: continue
        o = order(L, H1V); cnt = collections.Counter(); nt = 0; trunc = False
        for t in all_t(L, cap):
            nt += 1
            for r in analyse(L, t): cnt[r] += 1
        trunc = nt >= cap
        print("d=%d L=%s o=%d  t_enumerated=%d%s" % (d, L, o, nt, " TRUNCATED" if trunc else ""))
        print("   Keller covers (with fill choices): %d; H1 != Z: %d" % (sum(cnt.values()), sum(v for k, v in cnt.items() if not (k[2] == 1 and not k[3]))))
        for (types, cones, rk, tors, lam), v in sorted(cnt.items(), key=str):
            if not (rk == 1 and not tors): continue
            q = abs(lam[0] * 3 - lam[1] * 2) // d if lam else None
            print("   types=%s cones=%s H1=Z^%d+%s F(lam)=%s q=%s x%d" % (list(types), list(cones), rk, list(tors), lam, q, v))
