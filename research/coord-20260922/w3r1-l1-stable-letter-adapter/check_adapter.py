#!/usr/bin/env python3
"""Adapter check for the same-tube stable-letter boundary model (C/same-tube, C/306).

Independent re-implementation (no code shared with C/check_same_tube_stable_letter_boundary.py).
Boundary presentation of dW (W = ball minus tube of Gamma), Gamma polynomial with one
T(d,d+1) cusp, N=d nodes, T(d+1,d+2) at infinity:
  gens m,U,V,X,Y,s_1..s_N ;  U^d=V^(d+1), m=UV^-1, X^(d+1)=Y^(d+2), m=XY^-1,
  [m, s_j m s_j^-1]=1,  L_inf = L_c * prod(a_j b_j) * m^e   (e = framing exponent)
Rather than stipulating the model action, we ENUMERATE every permutation action with
  m->(12) [marked datum], retained R={3..n}=Fix(m),
  node: a_j=s m s^-1 and b_j=s^-1 m s transpositions disjoint from {1,2} (Keller smoothness),
  cusp: |R cap Fix<U,V>| = 1  (C/284 (4.2) with k=1),
  sign(rho g) = (-1)^lk(g) with lk U=d+1, V=d, X=d+2, Y=d+1 (H_1(W)=Z),
  boundary image transitive (pi_1(dW)->G onto, Lemma P generators lie in dW),
and compute b1 of the n-sheet boundary cover, c = #orbits of the tube image on R,
PB target 2c - chi(Sigma), chi(Sigma) = d(1-2N-1) + N(2d-n) + 1.
Ranks: mod two large primes (numpy); extremal cases re-checked exactly with sympy.
"""
import itertools, sys
import numpy as np
import flint, json

P1, P2 = 1000003, 999983


def compose(a, b):  # rightmost-first: (a*b)(i) = a(b(i))
    return tuple(a[b[i]] for i in range(len(a)))


def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def power(a, k):
    n = len(a); r = tuple(range(n))
    if k < 0:
        a, k = inv(a), -k
    for _ in range(k):
        r = compose(a, r)
    return r


def sign(a):
    n = len(a); seen = [False] * n; s = 1
    for i in range(n):
        if not seen[i]:
            j = i; L = 0
            while not seen[j]:
                seen[j] = True; j = a[j]; L += 1
            if L % 2 == 0:
                s = -s
    return s


def pmat(a):
    n = len(a); M = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        M[a[i], i] = 1  # e_i -> e_{a(i)}
    return M


def fox_rows(word, rho, gidx, n, p=None):
    """word: list of (gen, +-1). Returns block row n x (G*n) of the cocycle f(word)."""
    G = len(gidx)
    row = np.zeros((n, G * n), dtype=np.int64)
    pref = np.eye(n, dtype=np.int64)
    for g, e in word:
        Mg = pmat(rho[g]); j = gidx[g]
        if e == 1:
            row[:, j*n:(j+1)*n] = row[:, j*n:(j+1)*n] + pref
            pref = pref @ Mg
        else:
            Mi = pmat(inv(rho[g]))
            pref = pref @ Mi
            row[:, j*n:(j+1)*n] = row[:, j*n:(j+1)*n] - pref
    return row


def rank_mod(A, p):
    A = A.copy() % p; r = 0; rows, cols = A.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c]:
                piv = i; break
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        nz = np.nonzero(A[:, c])[0]
        for i in nz:
            if i != r:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
        if r == rows:
            break
    return r


def W(*parts):
    w = []
    for g, k in parts:
        w += [(g, 1 if k > 0 else -1)] * abs(k)
    return w


def relations(d, N, e):
    rel = [W(('U', d), ('V', -(d+1))), W(('m', -1), ('U', 1), ('V', -1)),
           W(('X', d+1), ('Y', -(d+2))), W(('m', -1), ('X', 1), ('Y', -1))]
    for j in range(N):
        s = 's%d' % j
        a = W((s, 1), ('m', 1), (s, -1)); ai = W((s, 1), ('m', -1), (s, -1))
        rel.append(W(('m', 1)) + a + W(('m', -1)) + ai)
    Lc = W(('U', d), ('m', -d*(d+1)))
    Linf_inv = W(('m', (d+1)*(d+2)), ('X', -(d+1)))
    body = []
    for j in range(N):
        s = 's%d' % j
        body += W((s, 1), ('m', 1), (s, -1)) + W((s, -1), ('m', 1), (s, 1))
    rel.append(Linf_inv + Lc + body + W(('m', e)))
    return rel


def orbits(gens, n, pts=None):
    pts = set(range(n)) if pts is None else set(pts)
    out = []
    while pts:
        x = pts.pop(); orb = {x}; st = [x]
        while st:
            y = st.pop()
            for g in gens:
                for z in (g[y], inv(g)[y]):
                    if z not in orb:
                        orb.add(z); st.append(z)
        pts -= orb; out.append(orb)
    return out


def b1_cover(d, N, e, rho, n, p):
    gens = ['m', 'U', 'V', 'X', 'Y'] + ['s%d' % j for j in range(N)]
    gidx = {g: i for i, g in enumerate(gens)}
    A = np.vstack([fox_rows(r, rho, gidx, n, p) for r in relations(d, N, e)])
    rk = rank_mod(A, p) if p else flint.fmpz_mat(A.tolist()).rank()  # exact over Q
    norb = len(orbits([rho[g] for g in gens], n))
    return len(gens) * n - rk - (n - norb)


def enumerate_actions(d, N):
    n = d + 2; ident = tuple(range(n)); m = tuple([1, 0] + list(range(2, n)))
    R = set(range(2, n))
    allp = list(itertools.permutations(range(n)))
    cusp = []
    for V in allp:
        U = compose(m, V)
        if power(U, d) != power(V, d+1) or sign(U) != (-1)**(d+1) or sign(V) != (-1)**d:
            continue
        fix = {i for i in range(n) if U[i] == i and V[i] == i}
        if len(R & fix) == 1:
            cusp.append((U, V))
    inf = []
    for Y in allp:
        X = compose(m, Y)
        if power(X, d+1) == power(Y, d+2) and sign(X) == (-1)**(d+2) and sign(Y) == (-1)**(d+1):
            inf.append((X, Y))
    # node letters modulo s -> m^i s m^j (a Tietze symmetry of the presentation)
    nodes, seen = [], set()
    for s in allp:
        if not ({s[0], s[1]} <= R and {inv(s)[0], inv(s)[1]} <= R):
            continue
        cls = frozenset(compose(compose(power(m, i), s), power(m, j)) for i in (0, 1) for j in (0, 1))
        if cls in seen:
            continue
        seen.add(cls); nodes.append(s)
    return n, m, R, cusp, inf, nodes


def run(d, N, e=None, limit=None):
    e = -2*N if e is None else e
    n, m, R, cusp, inf, nodes = enumerate_actions(d, N)
    chiS = d*(1 - 2*N - 1) + N*(2*d - n) + 1
    print(f"d={d} n={n} N={N} framing m^{e}: cusp {len(cusp)}, infinity {len(inf)}, node classes {len(nodes)}")
    stats = {}; count = 0; passes = []; reps = {}
    for (U, V) in cusp:
        for (X, Y) in inf:
            lhs = power(X, d+1)
            for ss in itertools.product(range(len(nodes)), repeat=N):
                prod = power(U, d)
                for k in ss:
                    s = nodes[k]; a = compose(compose(s, m), inv(s)); b = compose(compose(inv(s), m), s)
                    prod = compose(prod, compose(a, b))
                if lhs != prod:
                    continue
                rho = {'m': m, 'U': U, 'V': V, 'X': X, 'Y': Y}
                for j, k in enumerate(ss):
                    rho['s%d' % j] = nodes[k]
                if len(orbits(list(rho.values()), n)) != 1:
                    continue
                tube = [m, compose(power(U, d), power(m, -d*(d+1)))]
                for k in ss:
                    s = nodes[k]
                    tube += [compose(compose(s, m), inv(s)), compose(compose(inv(s), m), s)]
                c = len(orbits(tube, n, R))
                b1 = b1_cover(d, N, e, rho, n, P1)
                b1b = b1_cover(d, N, e, rho, n, None)
                assert b1 == b1b, (b1, b1b)
                b1 = b1b
                target = 2*c - chiS
                key = (c, b1 - target)
                if key not in stats:
                    reps[str(key)] = {g: list(v) for g, v in rho.items()}
                stats[key] = stats.get(key, 0) + 1
                count += 1
                if b1 == target:
                    passes.append(rho)
                if limit and count >= limit:
                    break
    print(f"  admissible transitive actions: {count}; (c, b1-PBtarget) histogram: {sorted(stats.items())}")
    print(f"  PB passes: {len(passes)}")
    json.dump({'d': d, 'N': N, 'chiSigma': chiS, 'reps': reps}, open(f'reps_d{d}.json', 'w'))
    return passes


if __name__ == '__main__':
    # sanity 1: trivial cover (n=1) must give b1(dW)=N+1 only for framing -2N
    for d in (2, 3):
        N = d
        for e in (-2*N, 0, 2*N):
            rho = {g: (0,) for g in ['m', 'U', 'V', 'X', 'Y'] + ['s%d' % j for j in range(N)]}
            print(f"trivial cover d={d} framing m^{e}: b1={b1_cover(d, N, e, rho, 1, P1)} (need {N+1}, torsion-free)")
    # sanity 2: the C/ model action, formula nN+1+[N=d]
    for d in (2, 3, 4):
        n = d + 2
        for N in (d-1, d, d+1):
            m = tuple([1, 0] + list(range(2, n)))
            U = tuple([0] + [i+1 if i < n-2 else 1 for i in range(1, n-1)] + [n-1])
            V = tuple([i+1 if i < n-2 else 0 for i in range(n-1)] + [n-1])
            X = tuple([0] + [i+1 if i < n-1 else 1 for i in range(1, n)])
            Y = tuple([i+1 if i < n-1 else 0 for i in range(n)])
            rho = {'m': m, 'U': U, 'V': V, 'X': X, 'Y': Y}
            edges = [(2 + (j % d), 2 + ((j+1) % d)) if d > 1 else (2, 3) for j in range(N)]
            edges = [(x, y) if x != y else (x, n-1) for x, y in edges]
            for j, (x, y) in enumerate(edges):
                s = list(range(n)); s[0], s[x] = x, 0; s[1], s[y] = y, 1
                rho['s%d' % j] = tuple(s)
            print(f"model d={d} N={N}: b1={b1_cover(d, N, -2*N, rho, n, P1)} formula={n*N+1+(N==d)}")
    for d in [int(x) for x in sys.argv[1:]] or [2]:
        run(d, d)
