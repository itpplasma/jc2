#!/usr/bin/env python3
"""Mayer-Vietoris over the graph of covers for dW (one-cusp profile).
Separate code path from review-opus/oracle.py: the global Fox matrix is never built.
Each piece (P = S^1 x Nbar, cusp exterior, infinity exterior, N Hopf pieces) gets its
own local presentation complex and its own covering chain complex; edge tori are
lifted into both neighbours; b1(dW~) = b1(Graph~) + sum_v b1(V~) - rank(delta).
RIGHT actions: perm p sends sheet k to p[k]; word g h applies g first."""
import itertools, sys, flint
from collections import Counter

def mul(*ps):                       # p1 then p2 then ...
    n = len(ps[0]); r = list(range(n))
    for p in ps: r = [p[x] for x in r]
    return tuple(r)
def inv(p):
    q = [0]*len(p)
    for i, x in enumerate(p): q[x] = i
    return tuple(q)
def pw(p, k):
    n = len(p); r = tuple(range(n)); b = p if k >= 0 else inv(p)
    for _ in range(abs(k)): r = mul(r, b)
    return r
def orbits(perms, pts):
    pts = list(pts); seen = set(); out = []
    for x in pts:
        if x in seen: continue
        st = [x]; seen.add(x); orb = [x]
        while st:
            y = st.pop()
            for p in perms:
                for z in (p[y], inv(p)[y]):
                    if z not in seen and z in pts:
                        seen.add(z); st.append(z); orb.append(z)
        out.append(sorted(orb))
    return out
def cyc_len_on(p, x):
    k, y = 1, p[x]
    while y != x: y = p[y]; k += 1
    return k

class Piece:
    def __init__(s, name, gens, perms, rels, n):
        s.name, s.gens, s.perms, s.rels, s.n = name, gens, perms, rels, n
        s.inv = {g: inv(perms[g]) for g in gens}; s.gi = {g: i for i, g in enumerate(gens)}
    def lift(s, word, x):           # 1-chain of the lifted path; returns (vec dict, endpoint)
        v = Counter(); c = x
        for g, e in word:
            if e > 0: v[(s.gi[g], c)] += 1; c = s.perms[g][c]
            else: c = s.inv[g][c]; v[(s.gi[g], c)] -= 1
        return v, c
    def dim(s): return len(s.gens) * s.n

def W(g, k): return [(g, 1 if k > 0 else -1)] * abs(k)
def winv(w): return [(g, -e) for g, e in reversed(w)]
def comm(a, b): return [(a, 1), (b, 1), (a, -1), (b, -1)]

def pieces(d, N, n, m, U, V, X, Y, S):
    A = [mul(s, m, inv(s)) for s in S]; B = [mul(inv(s), m, s) for s in S]
    Lc = mul(pw(U, d), pw(m, -d*(d+1)))
    Pg = ['m', 'gc'] + [f'g{j}_{i}' for j in range(N) for i in (1, 2)]
    Pp = {'m': m, 'gc': Lc}
    for j in range(N): Pp[f'g{j}_1'] = mul(A[j], inv(m)); Pp[f'g{j}_2'] = mul(B[j], inv(m))
    Pc = Piece('P', Pg, Pp, [comm('m', g) for g in Pg[1:]], n)
    Cc = Piece('C', ['U', 'V'], {'U': U, 'V': V}, [W('U', d) + W('V', -(d+1))], n)
    Ic = Piece('I', ['X', 'Y'], {'X': X, 'Y': Y}, [W('X', d+1) + W('Y', -(d+2))], n)
    Hs = [Piece(f'H{j}', ['al', 'be'], {'al': m, 'be': A[j]}, [comm('al', 'be')], n) for j in range(N)]
    ident = tuple(range(n))
    mc = [('U', 1), ('V', -1)]; mi = [('X', 1), ('Y', -1)]
    E = [(Pc, ([('m', 1)], [('gc', 1)]), Cc, (mc, W('U', d) + winv(mc) * (d*(d+1))), ident),
         (Pc, ([('m', 1)], [('gc', 1)] + [(f'g{j}_{i}', 1) for j in range(N) for i in (1, 2)]),
          Ic, (mi, W('X', d+1) + winv(mi) * ((d+1)*(d+2))), ident)]
    for j in range(N):
        E.append((Pc, ([('m', 1)], [(f'g{j}_1', 1), ('m', 1)]), Hs[j], ([('al', 1)], [('be', 1)]), ident))
        E.append((Pc, ([('m', 1)], [(f'g{j}_2', 1), ('m', 1)]), Hs[j], ([('be', 1)], [('al', 1)]), inv(S[j])))
    return [Pc, Cc, Ic] + Hs, E, Lc, A, B

def wperm(pc, w):
    r = tuple(range(pc.n))
    for g, e in w: r = mul(r, pc.perms[g] if e > 0 else pc.inv[g])
    return r

def mv_b1(d, N, n, m, U, V, X, Y, S, closed_check=True):
    Vs, E, Lc, A, B = pieces(d, N, n, m, U, V, X, Y, S)
    off = {}; tot = 0
    for pc in Vs: off[pc.name] = tot; tot += pc.dim()
    def place(pc, vec, sign, row):
        for (g, c), val in vec.items():
            if val: row[off[pc.name] + g*n + c] += sign*val
    Brows = []; vb1 = {}; vorb = 0
    for pc in Vs:
        rows = []
        for r in pc.rels:
            for k in range(n):
                vec, e = pc.lift(r, k); assert e == k
                row = [0]*tot; place(pc, vec, 1, row); rows.append(row)
        rk = flint.fmpz_mat(rows).rank() if rows else 0
        orb = orbits([pc.perms[g] for g in pc.gens], range(n)); vorb += len(orb)
        vb1[pc.name] = pc.dim() - (n - len(orb)) - rk
        Brows += rows
    Erows = []; eorb = 0
    for (p1, (mu1, la1), p2, (mu2, la2), phi) in E:
        M1, L1 = wperm(p1, mu1), wperm(p1, la1); M2, L2 = wperm(p2, mu2), wperm(p2, la2)
        for x in range(n):          # frame consistency of the gluing
            assert phi[M1[x]] == M2[phi[x]] and phi[L1[x]] == L2[phi[x]]
        for O in orbits([M1, L1], range(n)):
            eorb += 1; x = O[0]
            for (w1, w2, P1) in ((mu1, mu2, M1), (la1, la2, L1)):
                k = cyc_len_on(P1, x)
                v1, e1 = p1.lift(w1 * k, x); v2, e2 = p2.lift(w2 * k, phi[x])
                assert e1 == x and e2 == phi[x]
                row = [0]*tot; place(p1, v1, 1, row); place(p2, v2, -1, row); Erows.append(row)
    rB = flint.fmpz_mat(Brows).rank()
    rdelta = flint.fmpz_mat(Brows + Erows).rank() - rB
    allp = [m, U, V, X, Y] + list(S)
    comps = len(orbits(allp, range(n)))
    graph = eorb - vorb + comps
    b1 = graph + sum(vb1.values()) - rdelta
    etot = 2*eorb
    info = dict(graph=graph, vb1=vb1, rdelta=rdelta, kerdelta=etot - rdelta, comps=comps)
    if closed_check:
        GP = [m, Lc] + A + B
        cf = sum(2 + 2*N*len(O)//cyc_len_on(m, O[0]) for O in orbits(GP, range(n)))
        assert cf == vb1['P'], (cf, vb1)
        for nm, (a, b, p) in (('C', (U, V, d)), ('I', (X, Y, d+1))):
            h = pw(a, p); cf = 0
            for Q in orbits([a, b], range(n)):
                cf += 2 + len(Q)//cyc_len_on(h, Q[0]) - len(orbits([a], Q)) - len(orbits([b], Q))
            assert cf == vb1[nm], (nm, cf, vb1)
        for j in range(N): assert vb1[f'H{j}'] == 2*len(orbits([m, A[j]], range(n)))
    return b1, info

def sign(p): return (-1) ** (len(p) - len(orbits([p], range(len(p)))))
def ctype(p): return tuple(sorted(len(O) for O in orbits([p], range(len(p)))))

def admissible(d, u=0, N=None):
    """Admissible marked actions: mu=n=d+2, m=(0 1), R = {2+u..n-1} (u unramified removed
    sheets = Fix(m) minus R), cusp n_c=|R cap Fix<U,V>|=1, signs from lk, node C126
    complements disjoint, tube group preserves R, (2.1) with e=-2N, transitive."""
    N = d if N is None else N; n = d + 2; I = tuple(range(n))
    m = tuple([1, 0] + list(range(2, n))); R = set(range(2 + u, n)); notR = set(range(n)) - R
    allp = list(itertools.permutations(range(n)))
    cusp = []
    for V in allp:
        U = mul(m, V)
        if pw(U, d) != pw(V, d+1) or sign(U) != (-1)**(d+1) or sign(V) != (-1)**d: continue
        if len([k for k in R if U[k] == k and V[k] == k]) == 1: cusp.append((U, V))
    inf = []
    for Y in allp:
        X = mul(m, Y)
        if pw(X, d+1) == pw(Y, d+2) and sign(X) == (-1)**d and sign(Y) == (-1)**(d+1):
            inf.append((X, Y))
    nodes = {}
    for s in allp:
        a = mul(s, m, inv(s))
        if mul(m, a) != mul(a, m): continue
        if {s[x] for x in notR} & notR: continue      # C126: complements disjoint
        key = min(s, mul(m, s), mul(s, m), mul(m, s, m))
        nodes[key] = (a, mul(inv(s), m, s))
    nodes = sorted(nodes.items())
    # meet in the middle on (2.1): Lc * prod(a_j b_j) * m^(-2N) = L_inf
    prods = {}
    for tup in itertools.product(range(len(nodes)), repeat=N):
        p = I
        for t in tup: p = mul(p, nodes[t][1][0], nodes[t][1][1])
        prods.setdefault(p, []).append(tup)
    out = []
    for (U, V) in cusp:
        Lc = mul(pw(U, d), pw(m, -d*(d+1)))
        if {Lc[x] for x in R} != R: continue          # transport lemma: tube preserves R
        for (X, Y) in inf:
            Linf = mul(pw(X, d+1), pw(m, -(d+1)*(d+2)))
            need = mul(inv(Lc), Linf, pw(m, 2*N))
            for tup in prods.get(need, []):
                S = [nodes[t][0] for t in tup]
                if len(orbits([m, U, V, X, Y] + S, range(n))) != 1: continue
                out.append((m, U, V, X, Y, S))
    return out, len(cusp), len(inf), len(nodes), R

def tube_c(d, N, m, U, S, R):
    Lc = mul(pw(U, d), pw(m, -d*(d+1)))
    A = [mul(s, m, inv(s)) for s in S]; B = [mul(inv(s), m, s) for s in S]
    return len(orbits([m, Lc] + A + B, sorted(R)))

if __name__ == '__main__':
    d = int(sys.argv[1]); u = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    N = d; n = d + 2
    acts, nc, ni, nn, R = admissible(d, u)
    hist = Counter(); zero = 0
    for (m, U, V, X, Y, S) in acts:
        b1, info = mv_b1(d, N, n, m, U, V, X, Y, S)
        c = tube_c(d, N, m, U, S, R)
        dev = b1 - (2*c + n*N - 1)
        hist[(ctype(X), ctype(Y), c, dev)] += 1; zero += (dev == 0)
    print(f"d={d} u={u} n={n} |R|={len(R)}: cusp {nc} inf {ni} node classes {nn}; actions {len(acts)}; PB passes {zero}")
    for k, v in sorted(hist.items()): print("   ", k, v)
