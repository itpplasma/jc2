#!/usr/bin/env python3
"""Independent recheck (Opus reviewer) of checkpoint 0 and of Theorems 4/5
on the B_4 family.  Written without reading the author's scripts.

Code path: own Sims-style low-index coset-table enumeration (standardized
tables, deduction by relator scanning), canonical form by relabelling from
every basepoint, cellular chain complex of the covering 2-complex, homology
by ranks over F_p and exact fraction-free rank over Q (no Smith form).
"""
import sys
from math import gcd

PRIMES = [2, 3, 5, 7]


def parse(w, gens):
    return [(gens.index(ch.lower()), 1 if ch.islower() else -1) for ch in w]


# ---------------- low-index enumeration ----------------
def enumerate_actions(gens, rels, nmax, pre=()):
    G = len(gens)
    R = [parse(r, gens) for r in rels]
    letters = [(g, s) for g in range(G) for s in (1, -1)]
    found = []

    def setp(tab, inv, g, x, y):
        if tab[g][x] == -1 and inv[g][y] == -1:
            tab[g][x] = y; inv[g][y] = x; return True
        return tab[g][x] == y and inv[g][y] == x

    def app(tab, inv, g, s, p):
        return tab[g][p] if s == 1 else inv[g][p]

    def deduce(tab, inv, k):
        changed = True
        while changed:
            changed = False
            for r in R:
                L = len(r)
                for p in range(k):
                    cur, i = p, 0
                    while i < L:
                        nx = app(tab, inv, r[i][0], r[i][1], cur)
                        if nx == -1: break
                        cur, i = nx, i + 1
                    if i == L:
                        if cur != p: return False
                        continue
                    back, j = p, L
                    while j > i:
                        g, s = r[j - 1]
                        nx = app(tab, inv, g, -s, back)
                        if nx == -1: break
                        back, j = nx, j - 1
                    if j == i + 1:
                        g, s = r[i]
                        ok = setp(tab, inv, g, cur, back) if s == 1 else setp(tab, inv, g, back, cur)
                        if not ok: return False
                        changed = True
        return True

    def rec(tab, inv, k):
        for p in range(k):
            for (g, s) in letters:
                if app(tab, inv, g, s, p) == -1:
                    cands = [y for y in range(k) if app(tab, inv, g, -s, y) == -1]
                    if k < nmax: cands.append(k)
                    for y in cands:
                        t2 = [row[:] for row in tab]; i2 = [row[:] for row in inv]
                        ok = setp(t2, i2, g, p, y) if s == 1 else setp(t2, i2, g, y, p)
                        k2 = max(k, y + 1)
                        if ok and deduce(t2, i2, k2):
                            rec(t2, i2, k2)
                    return
        found.append([row[:k] for row in tab])

    tab = [[-1] * nmax for _ in range(G)]; inv = [[-1] * nmax for _ in range(G)]
    for (g, x, y) in pre:
        setp(tab, inv, g, x, y)
    if deduce(tab, inv, 1):
        rec(tab, inv, 1)
    # dedupe up to relabelling (conjugacy classes of subgroups)
    seen, out = set(), []
    for t in found:
        c = canon(t)
        if c not in seen:
            seen.add(c); out.append(t)
    return out


def invperm(p):
    q = [0] * len(p)
    for i, x in enumerate(p): q[x] = i
    return q


def canon(t):
    n = len(t[0]); invs = [invperm(p) for p in t]; best = None
    for b in range(n):
        lab = {b: 0}; order = [b]; idx = 0
        while idx < len(order):
            v = order[idx]; idx += 1
            for g in range(len(t)):
                for im in (t[g][v], invs[g][v]):
                    if im not in lab: lab[im] = len(order); order.append(im)
        form = tuple(tuple(lab[t[g][order[i]]] for i in range(n)) for g in range(len(t)))
        if best is None or form < best: best = form
    return best


# ---------------- homology of covering 2-complexes ----------------
def trace_cycle(tab, v, word):
    """Chain in C_1 (dict edge->coeff) of the lift of word at vertex v."""
    invs = [invperm(p) for p in tab]; ch = {}; cur = v
    for (g, s) in word:
        if s == 1:
            e = (cur, g); ch[e] = ch.get(e, 0) + 1; cur = tab[g][cur]
        else:
            cur = invs[g][cur]; e = (cur, g); ch[e] = ch.get(e, 0) - 1
    return ch, cur


def rank_mod(rows, p):
    rows = [[x % p for x in r] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * iv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def rank_Q(rows):
    rows = [r[:] for r in rows if any(r)]; rk = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        P = rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f, h = rows[i][c], P[c]
                r = [h * a - f * b for a, b in zip(rows[i], P)]
                g = 0
                for x in r: g = gcd(g, x)
                rows[i] = [x // g for x in r] if g > 1 else r
        rk += 1
    return rk


def h1(tab, rels, loops, gens):
    """(b1, {p: d_p}) of H_1 of the cover complex with extra 2-cells along loops."""
    k, G = len(tab[0]), len(tab); E = k * G; col = lambda e: e[0] * G + e[1]
    rows = []
    words = [parse(r, gens) for r in rels]
    cells = [(v, w) for w in words for v in range(k)] + [(v, parse(w, gens)) for (v, w) in loops]
    for (v, w) in cells:
        ch, end = trace_cycle(tab, v, w)
        assert end == v, "2-cell boundary not closed"
        r = [0] * E
        for e, c in ch.items(): r[col(e)] += c
        rows.append(r)
    z1 = E - (k - 1)
    if not rows: return z1, {p: z1 for p in PRIMES}
    return z1 - rank_Q(rows), {p: z1 - rank_mod(rows, p) for p in PRIMES}


def cycles_of(perm):
    n = len(perm); L = [0] * n; seen = [False] * n
    for i in range(n):
        if not seen[i]:
            c = [i]; seen[i] = True; j = perm[i]
            while j != i: c.append(j); seen[j] = True; j = perm[j]
            for x in c: L[x] = len(c)
    return L


def orbits(perms, n):
    lab = [-1] * n; out = []
    for s in range(n):
        if lab[s] < 0:
            O = [s]; lab[s] = len(out); i = 0
            while i < len(O):
                for p in perms:
                    for y in (p[O[i]], invperm(p)[O[i]]):
                        if lab[y] < 0: lab[y] = len(out); O.append(y)
                i += 1
            out.append(O)
    return out


def word_perm(tab, word):
    n = len(tab[0]); invs = [invperm(p) for p in tab]; res = list(range(n))
    for (g, s) in word:   # right-to-left action convention irrelevant for cycle data
        res = [tab[g][x] if s == 1 else invs[g][x] for x in res]
    return res


def restrict(perms, O):
    idx = {x: i for i, x in enumerate(O)}
    return [[idx[p[x]] for x in O] for p in perms]


def branched_h1(perms, gens, rels, meridians):
    """H_1 of branched cover: fill lifted m^e loops of each meridian at every vertex."""
    n = len(perms[0]); loops = []
    for m in meridians:
        mp = word_perm(perms, parse(m, gens)); cl = cycles_of(mp)
        for v in range(n): loops.append((v, m * cl[v]))
    return h1(perms, rels, loops, gens)


def ctype(perm):
    return sorted(len(O) for O in orbits([perm], len(perm)))


def fmt(b1, dp):
    return "b1=%d " % b1 + " ".join("d%d=%d" % (p, dp[p]) for p in PRIMES if dp[p] - b1)


def controls():
    tre = (["a", "b"], ["abaBAB"])
    hopf = (["a", "c"], ["acAC"])
    free2 = (["a", "c"], [])
    out = []
    out.append(("hopf 2-fold (RP3: b1=0,d2=1)", branched_h1([[1, 0], [1, 0]], hopf[0], hopf[1], ["a", "c"])))
    out.append(("2-unlink 2-fold (S1xS2: b1=1)", branched_h1([[1, 0], [1, 0]], free2[0], free2[1], ["a", "c"])))
    out.append(("trefoil 2-fold (L(3,1): d3=1)", branched_h1([[1, 0], [1, 0]], *tre, ["a"])))
    out.append(("trefoil 3-fold cyclic (Q8: d2=2)", branched_h1([[1, 2, 0], [1, 2, 0]], *tre, ["a"])))
    out.append(("trefoil 3-fold dihedral (S3: 0)", branched_h1([[1, 0, 2], [0, 2, 1]], *tre, ["a"])))
    for name, (b1, dp) in out:
        print("control", name, "->", fmt(b1, dp))


def cusp(nmax):
    gens, rels = ["a", "b"], ["abaBAB"]
    acts = [t for t in enumerate_actions(gens, rels, nmax) if len(t[0]) >= 2]
    npass = 0; bad0 = 0; triv = 0
    for t in acts:
        mu = len(t[0]); ca = cycles_of(t[0])
        if 1 not in ca: continue
        npass += 1
        loops = [(v, "a") for v in range(mu) if t[0][v] == v] + [(v, "b") for v in range(mu) if t[1][v] == v]
        b1, dp = h1(t, rels, loops, gens)
        if b1 == 0 and all(dp[p] == 0 for p in PRIMES): triv += 1
        # Theorem 0: b1 >= #ramified peripheral circles (orbits of <a, (ab)^3>)
        d2 = word_perm(t, parse("ababab", gens))
        K = [O for O in orbits([t[0], d2], mu) if ca[O[0]] >= 2]
        if b1 < len(K): bad0 += 1
        print("cusp mu=%d a-type=%s filled: %s  |K'|=%d" % (mu, ctype(t[0]), fmt(b1, dp), len(K)))
    print("cusp: transitive (mu 2..%d) %d, fixed sheet %d, filled trivial %d, Thm0 violations %d"
          % (nmax, len(acts), npass, triv, bad0))


def pair(nmax):
    gens = ["p", "q", "r", "t"]   # x0,x1,x2,x3
    rels = ["RprP", "TqtQ", "qpQP", "trTR", "PTPtpt", "QrqrQR"]
    comps = [["p", "t"], ["q", "r"]]
    acts = [t for t in enumerate_actions(gens, rels, nmax) if len(t[0]) >= 2]
    npass = 0; triv = 0; both = 0
    for t in acts:
        mu = len(t[0]); fixed = []
        for c in comps:
            fixed.append(any(t[gens.index(c[0])][v] == v for v in range(mu)))
        if not all(fixed): continue
        npass += 1
        nontriv = [any(t[gens.index(c[0])][v] != v for v in range(mu)) for c in comps]
        if all(nontriv): both += 1
        loops = [(v, g) for c in comps for g in c for v in range(mu) if t[gens.index(g)][v] == v]
        b1, dp = h1(t, rels, loops, gens)
        if b1 == 0 and all(dp[p] == 0 for p in PRIMES): triv += 1
    print("pair: transitive (mu 2..%d) %d, fixed sheet on both %d, of which branched on both %d, filled trivial %d"
          % (nmax, len(acts), npass, both, triv))


def b4(nmax):
    gens, rels = ["a", "b", "c"], ["abaBAB", "bcbCBC", "acAC"]
    acts = enumerate_actions(gens, rels, nmax, pre=[(0, 0, 0)])
    acts = [t for t in acts if len(t[0]) >= 2]
    acts.sort(key=lambda t: (len(t[0]), ctype(t[0])))
    tk = (["x", "y"], ["xxxYYYY"])
    nqhs = 0; nex = 0
    for t in acts:
        mu = len(t[0])
        x = word_perm(t, parse("abca", gens)); y = word_perm(t, parse("abc", gens))
        pt = [x, y]
        assert word_perm(pt, parse("xxxYYYY", tk[0])) == list(range(mu))
        assert word_perm(pt, parse("Yx", tk[0])) == t[0]          # meridian = s1
        b1S, dS = branched_h1(pt, tk[0], tk[1], ["Yx"])          # full end Sigma
        if b1S == 0: nqhs += 1
        # local links: two cusps <s1,s2> (trefoil), node <s1,s3> (Hopf)
        loc = {p: 0 for p in PRIMES}
        for O in orbits([t[0], t[1]], mu):
            _, d = branched_h1(restrict([t[0], t[1]], O), ["a", "b"], ["abaBAB"], ["a"])
            for p in PRIMES: loc[p] += 2 * d[p]
        for O in orbits([t[0], t[2]], mu):
            _, d = branched_h1(restrict([t[0], t[2]], O), ["a", "c"], ["acAC"], ["a", "c"])
            for p in PRIMES: loc[p] += d[p]
        # s bound from peripheral orbits of <s1, y^4> and the budget (B)
        ca = cycles_of(t[0]); Om = orbits([t[0], word_perm(pt, parse("yyyy", tk[0]))], mu)
        e = [ca[O[0]] for O in Om]; ram = [v for v in e if v >= 2]
        smax = min(len(Om), len(ram) + mu - 1 - sum(ram))
        budget_fail = smax < len(ram)
        viol = [p for p in PRIMES if dS[p] > smax + loc[p]]
        ex = budget_fail or bool(viol)
        nex += ex
        print("mu=%2d s1=%s Sigma:%s smax=%d loc=%s %s" % (
            mu, ctype(t[0]), fmt(b1S, dS), smax,
            "/".join(str(loc[p]) for p in PRIMES),
            ("EXCL budget" if budget_fail else "") + (" EXCL p=%s" % viol if viol else "")))
    print("B4 covers (s1 fixes a sheet, index<=%d): %d; Sigma QHS: %d; excluded by Thm5 or budget: %d"
          % (nmax, len(acts), nqhs, nex))


if __name__ == "__main__":
    what = sys.argv[1:] or ["controls", "cusp", "pair", "b4"]
    if "controls" in what: controls()
    if "cusp" in what: cusp(8)
    if "pair" in what: pair(int(dict(a.split("=") for a in what if "=" in a).get("pairmax", 7)))
    if "b4" in what: b4(10)
