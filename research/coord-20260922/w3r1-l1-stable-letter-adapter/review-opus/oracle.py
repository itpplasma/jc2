#!/usr/bin/env python3
"""Reviewer oracle (independent code path; shares nothing with check_adapter.py).
RIGHT actions (sheet k -> p[k], word g1 g2 applies g1 first). Homomorphism = every
relator word evaluates literally to the identity. b1 of the cover from the cellular
chain complex of the covering 2-complex, built by lifting relator paths sheet by sheet.
Ranks: exact (flint fmpz_mat) and mod two primes (own numpy elimination)."""
import itertools, sys, numpy as np, flint
from collections import Counter

def act(word, P, n):
    perm = list(range(n))
    for g, e in word:
        p = P[g]
        if e < 0:
            q = [0]*n
            for i, x in enumerate(p): q[x] = i
            p = q
        perm = [p[x] for x in perm]
    return tuple(perm)

def rep(g, k): return [(g, 1 if k > 0 else -1)] * abs(k)

def rels(d, N, e):
    R = [rep('U', d) + rep('V', -(d+1)), rep('m', -1) + rep('U', 1) + rep('V', -1),
         rep('X', d+1) + rep('Y', -(d+2)), rep('m', -1) + rep('X', 1) + rep('Y', -1)]
    A = lambda j: [('s%d' % j, 1), ('m', 1), ('s%d' % j, -1)]
    B = lambda j: [('s%d' % j, -1), ('m', 1), ('s%d' % j, 1)]
    Ai = lambda j: [('s%d' % j, 1), ('m', -1), ('s%d' % j, -1)]
    for j in range(N):
        R.append([('m', 1)] + A(j) + [('m', -1)] + Ai(j))
    Linf = rep('X', d+1) + rep('m', -(d+1)*(d+2))
    Lc = rep('U', d) + rep('m', -d*(d+1))
    rhs = Lc + sum((A(j) + B(j) for j in range(N)), []) + rep('m', e)
    Linf_inv = [(g, -s) for g, s in reversed(Linf)]
    R.append(Linf_inv + rhs)          # L_inf^-1 * L_c * prod(a_j b_j) * m^e
    return R, A, B, Lc

def orbits(perms, pts, n):
    pts = set(pts); out = 0
    while pts:
        st = [pts.pop()]; out += 1; seen = set(st)
        while st:
            y = st.pop()
            for p in perms:
                for z in (p[y], p.index(y)):
                    if z not in seen:
                        seen.add(z); st.append(z); pts.discard(z)
    return out

def rank_modp(M, p):
    A = np.array(M, dtype=np.int64) % p; r = 0
    for c in range(A.shape[1]):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        i = r + nz[0]; A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        col = A[:, c].copy(); col[r] = 0
        A = (A - np.outer(col, A[r])) % p
        r += 1
        if r == A.shape[0]: break
    return r

def b1_cover(P, gens, R, n, check_modp=False):
    gi = {g: i for i, g in enumerate(gens)}; rows = []
    for w in R:
        for k in range(n):
            row = [0] * (len(gens) * n); c = k
            for g, e in w:
                if e > 0:
                    row[gi[g]*n + c] += 1; c = P[g][c]
                else:
                    c = P[g].index(c); row[gi[g]*n + c] -= 1
            assert c == k
            rows.append(row)
    rk = flint.fmpz_mat(rows).rank()
    if check_modp:
        assert rk == rank_modp(rows, 2147483629) == rank_modp(rows, 2147483587)
    comps = orbits([P[g] for g in gens], range(n), n)
    return len(gens) * n - (n - comps) - rk, comps

def sgn(p):
    n = len(p); s = 1; seen = [0]*n
    for i in range(n):
        if not seen[i]:
            L = 0; j = i
            while not seen[j]: seen[j] = 1; j = p[j]; L += 1
            s *= (-1) ** (L - 1)
    return s

def ctype(p):
    n = len(p); seen = [0]*n; t = []
    for i in range(n):
        if not seen[i]:
            L = 0; j = i
            while not seen[j]: seen[j] = 1; j = p[j]; L += 1
            t.append(L)
    return tuple(sorted(t))

def run(d, N, modp_every=50):
    n = d + 2; e = -2*N; m = tuple([1, 0] + list(range(2, n))); Rset = set(range(2, n))
    R, A, B, Lc = rels(d, N, e); I = tuple(range(n)); allp = list(itertools.permutations(range(n)))
    comp = lambda *ps: act([(str(i), 1) for i in range(len(ps))], {str(i): p for i, p in enumerate(ps)}, n)
    cusp = []
    for V in allp:
        U = comp(m, V)                               # relator m^-1 U V^-1 = 1  => U = m V (word)
        P = {'m': m, 'U': U, 'V': V}
        if act(R[0], P, n) != I or act(R[1], P, n) != I: continue
        if sgn(U) != (-1)**(d+1) or sgn(V) != (-1)**d: continue
        fixUV = {k for k in range(n) if U[k] == k and V[k] == k}
        if len(fixUV & Rset) == 1: cusp.append((U, V))
    inf = []
    for Y in allp:
        X = comp(m, Y); P = {'m': m, 'X': X, 'Y': Y}
        if act(R[2], P, n) == I and act(R[3], P, n) == I and sgn(X) == (-1)**(d+2) and sgn(Y) == (-1)**(d+1):
            inf.append((X, Y))
    nodes = {}
    for s in allp:
        P = {'m': m, 's0': s}
        a = act(A(0), P, n); b = act(B(0), P, n)
        if act(R[4], P, n) != I: continue
        if not ({k for k in range(n) if a[k] != k} <= Rset and {k for k in range(n) if b[k] != k} <= Rset): continue
        cls = min(comp(*w) for w in ([s], [m, s], [s, m], [m, s, m]))
        nodes[cls] = (a, b)
    nodes = sorted(nodes.items())
    hist = Counter(); tot = 0; zero = 0
    for (U, V) in cusp:
        for (X, Y) in inf:
            for tup in itertools.product(range(len(nodes)), repeat=N):
                P = {'m': m, 'U': U, 'V': V, 'X': X, 'Y': Y}
                for j, t in enumerate(tup): P['s%d' % j] = nodes[t][0]
                if act(R[-1], P, n) != I: continue
                gens = list(P)
                if orbits([P[g] for g in gens], range(n), n) != 1: continue
                tube = [m, act(Lc, P, n)] + [act(A(j), P, n) for j in range(N)] + [act(B(j), P, n) for j in range(N)]
                c = orbits(tube, Rset, n)
                b1, _ = b1_cover(P, gens, R, n, check_modp=(tot % modp_every == 0))
                dev = b1 - (2*c - (1 - n*N))
                samesupp = all(set(k for k in range(n) if nodes[t][1][0][k] != k) ==
                               set(k for k in range(n) if nodes[t][1][1][k] != k) for t in tup)
                hist[(ctype(X), ctype(Y), samesupp, c, dev)] += 1; tot += 1; zero += (dev == 0)
    print(f"d={d} N={N} n={n}: cusp {len(cusp)} inf {len(inf)} node classes {len(nodes)}; actions {tot}; PB passes {zero}")
    for k, v in sorted(hist.items()): print("   ", k, v)
    return hist

if __name__ == '__main__':
    for d in [int(x) for x in sys.argv[1:]]:
        run(d, d)
