#!/usr/bin/env python3
"""Reviewer oracle (different code path from search_k1.py and oracle_gap.g).
Braid-closure Wirtinger presentation of T(p,q) = closure of (s1..s_{p-1})^q, with x1 := canonical M
and x2..xp enumerated over the S_n-class of M (Hurwitz action written from scratch, permutations as
dicts composed LEFT-TO-RIGHT, i.e. the opposite convention to search_k1.py).  Central element
z=(x1..xp)^q; unibranch = <M,z> one orbit on supp M.  Prints per (knot,e,n,r): transitive homs,
admissible (nonabelian + unibranch), delta = e r - eps."""
import itertools, sys
def mul(a, b): return tuple(b[a[i]] for i in range(len(a)))   # left-to-right: first a then b
def inv(a):
    r = [0]*len(a)
    for i, j in enumerate(a): r[j] = i
    return tuple(r)
def conj(a, g): return mul(mul(inv(g), a), g)                  # g^-1 a g (left-to-right)
def hurw(xs, i):
    ys = list(xs); ys[i] = mul(mul(xs[i], xs[i+1]), inv(xs[i])); ys[i+1] = xs[i]; return ys
def orbit_count(gens, pts):
    pts = set(pts); c = 0
    while pts:
        s = pts.pop(); st = [s]; seen = {s}
        while st:
            x = st.pop()
            for g in gens:
                y = g[x]
                if y not in seen: seen.add(y); st.append(y)
        pts -= seen; c += 1
    return c
def canon(n, e, r):
    M = list(range(n))
    for j in range(r):
        for t in range(e): M[j*e+t] = j*e + (t+1) % e
    return tuple(M)
def klass(M):
    n = len(M); out = set()
    for g in itertools.permutations(range(n)): out.add(conj(M, g))
    return sorted(out)
def run(p, q, n, e, r):
    M = canon(n, e, r); C = klass(M); tot = adm = 0
    for rest in itertools.product(C, repeat=p-1):
        xs = [M] + list(rest); ys = xs
        for _ in range(q):
            for i in range(p-1): ys = hurw(ys, i)
        if ys != xs: continue
        if orbit_count(xs, range(n)) != 1: continue
        tot += 1
        if all(mul(a, b) == mul(b, a) for a in xs for b in xs): continue
        w = xs[0]
        for x in xs[1:]: w = mul(w, x)
        z = tuple(range(n))
        for _ in range(q): z = mul(z, w)
        sM = [i for i in range(n) if M[i] != i]
        if orbit_count([M, z], sM) != 1: continue
        # sanity: z central in image
        assert all(mul(z, x) == mul(x, z) for x in xs)
        adm += 1
    return tot, adm
KN = {'A2': (2, 3), 'A4': (2, 5), 'A6': (2, 7), 'E6': (3, 4), 'E8': (3, 5)}
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 7
for name, (p, q) in KN.items():
    for e in (2, 3):
        for n in range(e+1, NMAX+1):
            for r in range(1, n//e+1):
                eps = n - e*r
                if p == 3 and len(klass(canon(n, e, r)))**2 > 2_000_000: print("SKIP", name, e, n, r); continue
                t, a = run(p, q, n, e, r)
                if t: print(f"W {name} e={e} n={n} r={r} eps={eps} delta={e*r-eps} homs={t} adm={a}")
