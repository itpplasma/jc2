#!/usr/bin/env python3
"""Cross-check d=5,u=1 PB passes against the reviewed global-Fox oracle and GAP-free
independent literal relator check (review-opus/oracle.py: act, b1_cover)."""
import sys, random, itertools
sys.path.insert(0, '../w3r1-l1-stable-letter-adapter/review-opus')
import oracle, mv, zb
from mv import mul, inv, pw, sign, orbits, ctype
d, u = 5, 1; N = d; n = d + 2; I = tuple(range(n)); random.seed(11)
m = tuple([1, 0] + list(range(2, n))); R = set(range(2 + u, n)); notR = set(range(n)) - R
allp = list(itertools.permutations(range(n)))
cusp = [(mul(m, V), V) for V in allp if ctype(mul(m, V)) == (1, 1, 5) and ctype(V) == (1, 1, 2, 3)]
cusp = [(U, V) for U, V in cusp if pw(U, d) == pw(V, d+1) and zb.zb_ok(d, n, m, U, V, R, [m, mul(pw(U, d), pw(m, -30))])[0]]
inf = [(mul(m, Y), Y) for Y in allp if ctype(Y) == (7,) and pw(mul(m, Y), d+1) == pw(Y, d+2)]
nodes = {}
for s in allp:
    a = mul(s, m, inv(s))
    if mul(m, a) == mul(a, m) and not ({s[x] for x in notR} & notR): nodes[s] = mul(a, inv(s), m, s)
nodes = list(nodes.items()); last = {}
for s, p in nodes: last.setdefault(p, []).append(s)
Rr, A, B, Lcw = oracle.rels(d, N, -2*N); done = 0; agree = 0; passes = 0
while done < 30:
    U, V = random.choice(cusp); X, Y = random.choice(inf); pre = [random.choice(nodes) for _ in range(N-1)]
    Lc = mul(pw(U, d), pw(m, -d*(d+1))); need = mul(inv(Lc), mul(pw(X, d+1), pw(m, -(d+1)*(d+2))), pw(m, 2*N))
    p = I
    for _, q in pre: p = mul(p, q)
    for sl in last.get(mul(inv(p), need), [])[:1]:
        S = [s for s, _ in pre] + [sl]
        if len(orbits([m, U, V, X, Y] + S, range(n))) != 1: continue
        P = {'m': m, 'U': U, 'V': V, 'X': X, 'Y': Y}
        for j, s in enumerate(S): P['s%d' % j] = s
        assert all(oracle.act(r, P, n) == I for r in Rr)          # literal relators
        bo, comps = oracle.b1_cover(P, list(P), Rr, n, check_modp=True)
        bm, info = mv.mv_b1(d, N, n, m, U, V, X, Y, S)
        c = mv.tube_c(d, N, m, U, S, R); target = 2*c + n*N - 1
        done += 1; agree += (bo == bm); passes += (bo == target)
        print(f'c={c} target={target} oracle_b1={bo} mv_b1={bm} ker={info["kerdelta"]}')
print(f'{done} actions: MV==oracle {agree}; oracle PB passes {passes}')
