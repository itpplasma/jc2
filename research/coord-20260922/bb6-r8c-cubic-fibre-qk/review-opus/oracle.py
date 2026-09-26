"""Reviewer oracle (fresh, own code path; pure-Python GF(pr) Laurent arithmetic + rank; no sympy, no tau series).
O1  Faber lemma, sharp form: for P=v^3+p v+q (p,q Laurent in f), the space of Q in F[f,1/f][v] (window) with
    J_(f,v)(P,Q) v-free has dimension exactly N+1 (= span Phi_0..Phi_N), i.e. no extra Q beyond the Faber span.
O2  Near-miss family built by the reviewer: a=f^4, v=f^4 u+b, b=b0/f - p f/(3 b0)+b3 f^2, q=c0-b0^3/f^3, p const.
    P is a POLYNOMIAL in (f,u), passes C3 s.2, s.3(a)-(b) (e=4,n=1,mu=1); the Laurent mate s*v exists on C*xC;
    C3 s.3(c) predicts no mate in F[f,u]. Oracle: solve J_(f,u)(P,Q)=1 with Q in window f^-L..f^M (L=1 vs L=0).
O3  Positive controls (automorphisms with deg_u P=3 built by composing triangular maps): mate found.
O4  Cell shape A = c f^6 (a=f^2) with in_N-compatible B,C,D; and A=f^5 (non-cube): no mate.
Usage: timeout 120 python3 oracle.py [seed]"""
import random, sys
pr = 1000003
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
rng = random.Random(seed)
inv = lambda x: pow(x % pr, pr - 2, pr)

def norm(a): return {k: w % pr for k, w in a.items() if w % pr}
def add(*ps):
    r = {}
    for a in ps:
        for k, w in a.items(): r[k] = (r.get(k, 0) + w) % pr
    return norm(r)
def smul(c, a): return norm({k: c * w for k, w in a.items()})
def mul(a, b):
    r = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items(): r[(i + k, j + l)] = (r.get((i + k, j + l), 0) + x * y) % pr
    return norm(r)
def pw(a, n):
    r = {(0, 0): 1}
    for _ in range(n): r = mul(r, a)
    return r
def d0(a): return norm({(i - 1, j): i * w for (i, j), w in a.items() if i})   # d/df  (Laurent ok)
def d1(a): return norm({(i, j - 1): j * w for (i, j), w in a.items() if j})   # d/d(second var)
def jac(P, Q): return add(mul(d0(P), d1(Q)), smul(-1, mul(d1(P), d0(Q))))
def mono(i, j, c=1): return {(i, j): c % pr}

def rank_solve(cols, rhs=None):
    """cols: list of dict monomial->coef. Returns (rank, consistent) for sum x_c col_c = rhs."""
    keys = sorted({k for c in cols for k in c} | (set(rhs) if rhs else set()))
    idx = {k: t for t, k in enumerate(keys)}
    rows = [[0] * (len(cols) + 1) for _ in keys]
    for c, col in enumerate(cols):
        for k, w in col.items(): rows[idx[k]][c] = w
    if rhs:
        for k, w in rhs.items(): rows[idx[k]][-1] = w
    r = 0; n = len(cols)
    for c in range(n):
        pv = next((t for t in range(r, len(rows)) if rows[t][c]), None)
        if pv is None: continue
        rows[r], rows[pv] = rows[pv], rows[r]
        iv = inv(rows[r][c]); rows[r] = [x * iv % pr for x in rows[r]]
        for t in range(len(rows)):
            if t != r and rows[t][c]:
                fc = rows[t][c]; rows[t] = [(x - fc * y) % pr for x, y in zip(rows[t], rows[r])]
        r += 1
    return r, all(any(row[:n]) or row[n] == 0 for row in rows)

def rnd_laurent(lo, hi):
    return norm({(i, 0): rng.randrange(1, pr) for i in range(lo, hi + 1)})

def O1(N, L, M):
    p = rnd_laurent(-1, 2); q = rnd_laurent(-2, 3)
    V = mono(0, 1)
    P = add(pw(V, 3), mul(p, V), q)
    unk = [(i, j) for i in range(-L, M + 1) for j in range(N + 1)]
    Js = [jac(P, mono(i, j)) for (i, j) in unk]
    rk2, _ = rank_solve([{k: w for k, w in J.items() if k[1] >= 2} for J in Js])
    rk1, _ = rank_solve([{k: w for k, w in J.items() if k[1] >= 1} for J in Js])
    dim, dimfree = len(unk) - rk2, len(unk) - rk1
    # explicit members: Phi_1=v, Phi_2=v^2+2p/3 must lie in the kernel
    phi2 = add(pw(V, 2), smul(2 * inv(3), p))
    free = lambda Q: all(k[1] <= 1 for k in jac(P, Q))
    return dim, dimfree, free(V), free(phi2), free(P)

print("O1 Faber lemma: {Q : deg_v J_(f,v)(P,Q)<=1} = span Phi_0..Phi_N (dim N+1); v-free J only for Q in C[P] ( p pole 1 at 0 deg 2, q pole 2 at 0 deg 3):")
for N, L, M in ((4, 4, 6), (5, 6, 8), (7, 7, 9), (7, 12, 14)):
    dim, dimfree, a1, a2, a3 = O1(N, L, M)
    print(f"  N={N} window f^-{L}..f^{M}: dim={dim} predicted {N+1} {'OK' if dim == N+1 else 'MISMATCH'};"
          f" v-free dim={dimfree} predicted {N//3+1} {'OK' if dimfree == N//3+1 else 'MISMATCH'};"
          f" v,Phi_2,P have deg_v J<=1: {a1},{a2},{a3}")

def has_mate(P, DU, L, M, target=1):
    unk = [(i, j) for i in range(-L, M + 1) for j in range(DU + 1)]
    rk, ok = rank_solve([jac(P, mono(i, j)) for (i, j) in unk], {(0, 0): target})
    return ok

def nearmiss():
    b0, b3, b4, p, c0 = (rng.randrange(1, pr) for _ in range(5))
    b = add(mono(-1, 0, b0), mono(1, 0, -p * inv(3 * b0)), mono(2, 0, b3), mono(3, 0, b4))
    V = add(mono(4, 1), b)                                   # v = a u + b, a = f^4
    q = add(mono(0, 0, c0), mono(-3, 0, -pow(b0, 3, pr)))
    P = add(pw(V, 3), smul(p, V), q)
    Qlaur = smul(inv(3 * pow(b0, 3, pr)), V)                 # Laurent mate s*v
    return P, Qlaur

print("O2 near-miss a=f^4 (P polynomial, passes s.2,s.3(a)-(b); Laurent mate exists; C3 predicts no polynomial mate):")
for t in range(2):
    P, Ql = nearmiss()
    polyP = all(k[0] >= 0 for k in P)
    A = {k: w for k, w in P.items() if k[1] == 3}
    Jl = jac(P, Ql)
    lm = has_mate(P, 4, 1, 16)
    pm = has_mate(P, 4, 0, 24)
    print(f"  #{t}: P in F[f,u]: {polyP}; u^3-coef = {A}; J(P, s v)={Jl} (Laurent mate);"
          f" solver: Laurent window mate={lm} (expect True), polynomial window deg_u<=4,deg_f<=24 mate={pm} (expect False)")

print("O3 positive controls (automorphisms, deg_u P=3):")
v1 = add(mono(0, 1), mono(2, 0))
Pa = add(mono(1, 0), pw(v1, 3))
v2 = add(mono(0, 1), mono(3, 0), mono(1, 0))
Pb = add(mono(1, 0, 2), mono(0, 0, 5), pw(v2, 3), smul(-1, v2))
for name, P in (("f+(u+f^2)^3", Pa), ("2f+5+(u+f^3+f)^3-(u+f^3+f)", Pb)):
    print(f"  {name}: mate(deg_u<=4, deg_f<=12) = {has_mate(P, 4, 0, 12)} (expect True)")

print("O4 cell shapes with nonconstant A (in_N-compatible monomials 19j-4i<=38), random coefficients:")
def rnd_poly_u(j, lo, hi): return norm({(i, j): rng.randrange(1, pr) for i in range(lo, hi + 1)})
for eA in (5, 6, 9):
    P = add(rnd_poly_u(3, eA, eA), rnd_poly_u(2, 0, 6), rnd_poly_u(1, 0, 6), rnd_poly_u(0, 1, 6))
    print(f"  A=c f^{eA}: mate(deg_u<=6, deg_f<=24) = {has_mate(P, 6, 0, 24)} (expect False)")
