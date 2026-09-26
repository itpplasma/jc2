#!/usr/bin/env python3
"""Random sampler (NOT exhaustive) for large d: cusps filtered by (Z)/(B) first, random
node letters for j<N, the last node solved from (2.1) by table lookup. Delta_PB via mv.py."""
import sys, itertools, time, random
from collections import Counter
import mv, zb
from mv import mul, inv, pw, sign, orbits, ctype
d, u, seed, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
N = d; n = d + 2; I = tuple(range(n)); t0 = time.time(); random.seed(seed)
m = tuple([1, 0] + list(range(2, n))); R = set(range(2 + u, n)); notR = set(range(n)) - R
allp = list(itertools.permutations(range(n)))
cusp = []
for V in allp:
    U = mul(m, V)
    if pw(U, d) != pw(V, d+1) or sign(U) != (-1)**(d+1) or sign(V) != (-1)**d: continue
    if len([k for k in R if U[k] == k and V[k] == k]) != 1: continue
    Lc = mul(pw(U, d), pw(m, -d*(d+1)))
    if {Lc[x] for x in R} != R: continue
    if zb.zb_ok(d, n, m, U, V, R, [m, Lc])[1] in ('ok',) or zb.zb_ok(d, n, m, U, V, R, [m, Lc])[1].startswith('budget'):
        cusp.append((U, V))
inf = []
for Y in allp:
    X = mul(m, Y)
    if pw(X, d+1) == pw(Y, d+2) and sign(X) == (-1)**d and sign(Y) == (-1)**(d+1): inf.append((X, Y))
nodes = {}
for s in allp:
    a = mul(s, m, inv(s))
    if mul(m, a) == mul(a, m) and not ({s[x] for x in notR} & notR):
        nodes[min(s, mul(m, s), mul(s, m), mul(m, s, m))] = mul(a, inv(s), m, s)
nodes = sorted(nodes.items()); last = {}
for s, p in nodes: last.setdefault(p, []).append(s)
print(f'd={d} u={u} cusps passing (Z) {len(cusp)} {set((ctype(U), ctype(V)) for U, V in cusp)}; inf {len(inf)}; node classes {len(nodes)}', flush=True)
hist = Counter(); tries = 0; zrej = Counter(); acts = 0
while time.time() - t0 < T and cusp:
    tries += 1
    U, V = random.choice(cusp); X, Y = random.choice(inf); pre = [random.choice(nodes) for _ in range(N-1)]
    Lc = mul(pw(U, d), pw(m, -d*(d+1))); need = mul(inv(Lc), mul(pw(X, d+1), pw(m, -(d+1)*(d+2))), pw(m, 2*N))
    p = I
    for _, q in pre: p = mul(p, q)
    for sl in last.get(mul(inv(p), need), []):
        S = [s for s, _ in pre] + [sl]
        if len(orbits([m, U, V, X, Y] + S, range(n))) != 1: continue
        GP = [m, Lc] + [mul(s, m, inv(s)) for s in S] + [mul(inv(s), m, s) for s in S]
        ok, why = zb.zb_ok(d, n, m, U, V, R, GP)
        if not ok: zrej[why] += 1; continue
        b1, info = mv.mv_b1(d, N, n, m, U, V, X, Y, S, closed_check=False)
        c = mv.tube_c(d, N, m, U, S, R); dev = b1 - (2*c + n*N - 1); acts += 1
        hist[(ctype(X), ctype(Y), c, info['kerdelta'], dev)] += 1
print(f'SAMPLED: {tries} random tries, {acts} admissible actions found; PB passes {sum(v for k, v in hist.items() if k[-1] == 0)}; rejected {dict(zrej)}')
for k, v in sorted(hist.items()): print('   (X,Y,c,ker,dev)', k, v)
