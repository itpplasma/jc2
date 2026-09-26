# Reviewer oracle (Opus), independent code path from pairs_py/links_py/oracle2/alln.
# (1) census of 4-cycle pairs in S_8 with union support 5/6 satisfying the length-n
#     alternating braid relation aba..=bab.. (own perm code, BFS group order);
# (2) H_1 of the U-fold branched cover of S^3 along T(2,n) using the OTHER torus-knot
#     presentation <x,y | x^2 y^-n>, meridian a = y^-k x, x=(ab)^k a, y=ab, n=2k+1;
#     Fox/Reidemeister-Schreier lift written here, Smith form by PARI (cypari2).
# (3) all-n: matrix affine in m (n = n0 + P*m), ranks mod 2/3, and exact SNF for many m.
import itertools, sys
import cypari2
pari = cypari2.Pari()
N = 8
def comp(p, q):  # left-to-right: apply p then q
    return tuple(q[p[i]] for i in range(len(p)))
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def power(p, e):
    r = tuple(range(len(p)))
    for _ in range(e): r = comp(r, p)
    return r
def order(p):
    e, r, I = 1, p, tuple(range(len(p)))
    while r != I: r = comp(r, p); e += 1
    return e
def cycle_perm(c, n=N):
    p = list(range(n))
    for i in range(len(c)): p[c[i]] = c[(i+1) % len(c)]
    return tuple(p)
def supp(p): return {i for i in range(len(p)) if p[i] != i}
def alt(g, h, n):
    r = tuple(range(len(g)))
    for i in range(n): r = comp(r, g if i % 2 == 0 else h)
    return r
def group_order(gens):
    I = tuple(range(len(gens[0]))); seen = {I}; fr = [I]
    while fr:
        nf = []
        for g in fr:
            for s in gens:
                h = comp(g, s)
                if h not in seen: seen.add(h); nf.append(h)
        fr = nf
    return len(seen)
def four_cycles():
    out = set()
    for S in itertools.combinations(range(N), 4):
        for perm in itertools.permutations(S[1:]):
            out.add(cycle_perm((S[0],) + perm))
    return sorted(out)
def restrict(p, S):
    idx = {v: i for i, v in enumerate(S)}
    return tuple(idx[p[v]] for v in S)
def lift(word, gens, start):
    """word: list of (name, +-1); returns column dict and end point."""
    U = len(next(iter(gens.values()))); v = {}; cur = start
    for g, e in word:
        if e == 1:
            v[(g, cur)] = v.get((g, cur), 0) + 1; cur = gens[g][cur]
        else:
            cur = inv(gens[g])[cur]; v[(g, cur)] = v.get((g, cur), 0) - 1
    return v, cur
def relmatrix(pa, pb, n):
    U = len(pa); k = (n - 1)//2
    ab = comp(pa, pb); X = comp(power(ab, k), pa); Y = ab
    assert comp(X, X) == power(Y, n % order(Y))  # x^2 = y^n in the image
    gens = {'x': X, 'y': Y}
    rel = [('x', 1), ('x', 1)] + [('y', -1)]*n
    mer = [('y', -1)]*k + [('x', 1)]
    A = tuple(range(U))
    for g, e in mer: A = comp(A, gens[g] if e == 1 else inv(gens[g]))
    assert A == pa  # meridian word evaluates to a
    cols = [('x', p) for p in range(U)] + [('y', p) for p in range(U)]
    rows = []
    for p in range(U):
        v, end = lift(rel, gens, p); assert end == p; rows.append(v)
    seen = set()
    for p in range(U):
        if p in seen: continue
        l, q = 0, p
        while True:
            seen.add(q); q = pa[q]; l += 1
            if q == p: break
        v, end = lift(mer*l, gens, p); assert end == p; rows.append(v)
    M = [[r.get(c, 0) for c in cols] for r in rows]
    for r in M:  # boundary check: each row is a 1-cycle of the covering graph
        bd = [0]*U
        for (g, p), val in zip(cols, r): bd[gens[g][p]] += val; bd[p] -= val
        assert all(t == 0 for t in bd)
    return M
def h1(M, U):
    m = pari.matrix(len(M), len(M[0]), [e for r in M for e in r])
    d = [abs(int(t)) for t in pari.matsnf(m.mattranspose())]  # Z^(2U)/rowspace
    assert len(d) == 2*U
    free = sum(1 for t in d if t == 0) - (U - 1)
    return free, tuple(sorted(t for t in d if t > 1))
def rank_mod(M, p):
    return int(pari.matrank(pari.matrix(len(M), len(M[0]), [pari.Mod(e, p) for r in M for e in r])))
if __name__ == "__main__":
    a = cycle_perm((0, 1, 2, 3)); C4 = four_cycles()
    print("#4-cycles", len(C4))
    pairs = {}
    for U in (5, 6):
        bs = [b for b in C4 if len(supp(a) | supp(b)) == U]
        tally = {}
        for b in bs:
            o = order(comp(a, b))
            ns = [n for n in range(1, 4*o + 2, 2) if alt(a, b, n) == alt(b, a, n) and n >= 3]
            if not ns: continue
            key = (o, tuple(sorted({n % (2*o) for n in ns})), group_order([a, b]))
            tally[key] = tally.get(key, 0) + 1
            pairs.setdefault((U, key), []).append(b)
        print("U=%d #b=%d #rel=%d" % (U, len(bs), sum(tally.values())), tally)
    # H_1 via <x,y|x^2 y^-n>
    for (U, key), bl in sorted(pairs.items()):
        o, res = key[0], key[1]
        n0 = min(n for n in range(3, 4*o + 2, 2) if n % (2*o) in res)
        per = 2*o
        seen = {}
        for b in bl:
            S = sorted(supp(a) | supp(b)); pa, pb = restrict(a, S), restrict(b, S)
            Ms = [relmatrix(pa, pb, n0 + per*m) for m in range(4)]
            aff = all(Ms[2][i][j] - 2*Ms[1][i][j] + Ms[0][i][j] == 0 and
                      Ms[3][i][j] - 2*Ms[2][i][j] + Ms[1][i][j] == 0
                      for i in range(len(Ms[0])) for j in range(len(Ms[0][0])))
            r2 = tuple(rank_mod(relmatrix(pa, pb, n0 + per*m), 2) for m in range(2))
            r3 = tuple(rank_mod(relmatrix(pa, pb, n0 + per*m), 3) for m in range(3))
            r5 = tuple(rank_mod(relmatrix(pa, pb, n0 + per*m), 5) for m in range(5))
            hs = tuple((n0 + per*m, h1(relmatrix(pa, pb, n0 + per*m), U)) for m in range(10))
            kk = (aff, r2, r3, r5, hs)
            seen[kk] = seen.get(kk, 0) + 1
        for kk, c in seen.items():
            print("U=%d key=%s pairs=%d affine=%s rankF2=%s rankF3=%s rankF5=%s" % (U, key, c, kk[0], kk[1], kk[2], kk[3]))
            print("   H1 (free, torsion):", "; ".join("n=%d %s" % (n, h) for n, h in kk[4]))
