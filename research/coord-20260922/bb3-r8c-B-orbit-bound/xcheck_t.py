# Path 2 (independent parametrisation): enumerate t directly (triples/singles of h_1-cycles), derive a = t^-1 x y,
# test the Keller condition on <a,h_1>-orbits, count exceptional fibres from the orbits, and compute the kernel
# Lam -> H_1(W) over Q by exact Fraction elimination (H_1(W) = Z forces the integral kernel = rational line cap Lam).
import sys, itertools, collections
from fractions import Fraction
from wk_enum import Lat, hnf_lattices, H1V, H2V, compose_word, chain_data
def partitions_triples(items, allow_single):
    if not items: yield []; return
    f, rest = items[0], items[1:]
    if allow_single:
        for tail in partitions_triples(rest, allow_single): yield [(f,)] + tail
    for i in range(len(rest)):
        for j in range(i + 1, len(rest)):
            rem = [r for k, r in enumerate(rest) if k not in (i, j)]
            for tail in partitions_triples(rem, allow_single):
                yield [(f, rest[i], rest[j])] + tail; yield [(f, rest[j], rest[i])] + tail
def qrank_kernel(cols, cyc):
    # returns (rank of cols, kernel of (alpha,beta) with alpha c1 + beta c2 in Q-span of cols) via elimination
    n = len(cols[0]); piv = {}
    def reduce(v):
        v = [Fraction(x) for x in v]
        for p, (row) in piv.items():
            if v[p]: c = v[p] / row[p]; v = [a - c * b for a, b in zip(v, row)]
        return v
    for c in cols:
        v = reduce(c)
        nz = next((i for i, x in enumerate(v) if x), None)
        if nz is not None:
            for p in list(piv):   # keep reduced form
                row = piv[p]
                if row[nz]: cc = row[nz] / v[nz]; piv[p] = [a - cc * b for a, b in zip(row, v)]
            piv[nz] = v
    r1, r2 = reduce(cyc[0]), reduce(cyc[1])
    if not any(r1): return len(piv), (1, 0)
    if not any(r2): return len(piv), (0, 1)
    i = next(k for k, x in enumerate(r1) if x); ratio = r2[i] / r1[i]
    if all(b == ratio * a for a, b in zip(r1, r2)):
        al, be = ratio, Fraction(-1)   # alpha r1 + beta r2 = 0 with alpha=ratio... careful sign
        # ratio*r1 - r2 = 0  -> (alpha,beta) = (ratio, -1)
        from math import lcm
        m = lcm(al.denominator, be.denominator); a_, b_ = int(al * m), int(be * m)
        from math import gcd
        g = gcd(a_, b_); return len(piv), (a_ // g, b_ // g)
    return len(piv), None
d = int(sys.argv[1]); N = 9 * d; out = collections.Counter(); skipped = []
for (A, B, C) in hnf_lattices(N):
    L = Lat(A, B, C)
    if not L.member(18, 27) or L.order(H2V) != 9: continue
    o = L.order(H1V)
    if (5 * o) % d: continue
    pts = L.pts(); seen = set(); cyc = []
    for p in pts:
        if p in seen: continue
        cyc.append(p); [seen.add(L.red(p[0] + k * 3, p[1] + k * 2)) for k in range(o)]
    sh = lambda c, k: L.red(c[0] + 3 * k, c[1] + 2 * k)
    ntrip = len(cyc) // 3
    if ((o ** 2) ** ntrip * 300 > 3e5 and len(cyc) > 3) or (d == 3 and o == 3): skipped.append(((A, B, C), o)); continue
    for part in partitions_triples(list(range(len(cyc))), o % 3 != 0):
        trips = [T for T in part if len(T) == 3]
        for shifts in itertools.product(range(o), repeat=2 * len(trips)):
            t = {}
            for T in part:
                if len(T) == 1:
                    u = pow(3, -1, o) if o > 1 else 0
                    for k in range(o): t[sh(cyc[T[0]], k)] = sh(cyc[T[0]], k + u)
            for n, T in enumerate(trips):
                s1, s2 = shifts[2 * n], shifts[2 * n + 1]; sl = [s1, s2, (1 - s1 - s2) % o]
                for i in range(3):
                    for k in range(o): t[sh(cyc[T[i]], k)] = sh(cyc[T[(i + 1) % 3]], k + sl[i])
            X = {p: L.red(p[0] + 1, p[1]) for p in pts}; Y = {p: L.red(p[0], p[1] + 1) for p in pts}
            inv = lambda P: {v: k for k, v in P.items()}
            P = {'x': X, 'y': Y, 't': t, 'X': inv(X), 'Y': inv(Y), 'T': inv(t)}
            assert all(compose_word(P, 'ttt', p) == sh(p, 1) for p in pts)
            sn, orbs, ok, cones = set(), [], True, [3] * sum(1 for T in part if len(T) == 1)
            for p in pts:
                if p in sn: continue
                orb, st = {p}, [p]
                while st:
                    q = st.pop()
                    for w in ('Txy', 'ttt'):
                        r = compose_word(P, w, q)
                        if r not in orb: orb.add(r); st.append(r)
                sn |= orb
                if all(compose_word(P, 'Txy', q) == q for q in orb): orbs.append((sorted(orb), 'R'))
                elif all(compose_word(P, 'TTT' + 'Txy' * 4, q) == q for q in orb):
                    orbs.append((sorted(orb), 'M')); g = len(orb) // o
                    cones += [c for c in [{1: 4, 2: 2, 4: 1}[g]] if c > 1]
                else: ok = False; break
            if not ok or len(cones) > 2: continue
            cols, cy = chain_data(L, P, None, None, None, orbs)
            rk, ker = qrank_kernel(cols, cy)
            H1rank = 3 * N - rk - (N - 1)
            lam = (ker[0] * A, ker[0] * B + ker[1] * C) if ker else None
            q = abs(lam[0] * 3 - lam[1] * 2) // d if lam else None
            out[((A, B, C), o, tuple(sorted(cones)), H1rank, lam if lam is None else (lam if lam[0] < 0 or (lam[0] == 0 and lam[1] > 0) else (-lam[0], -lam[1])), q)] += 1
print("d=%d path2 results (lattice, o, cones, rankH1, lambda, q): count" % d)
for k, v in sorted(out.items(), key=str): print("  ", k, v)
print("skipped (too many t):", skipped)
