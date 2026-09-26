#!/usr/bin/env python3
"""Check the decomposition (proof.md (2.3)):
Delta_PB = 3 - c + omega - #Q_c - #Q_inf + delta_c + delta_inf + dim ker(delta)
on all d=2,3 actions and on d=5,u=1 random actions; writes one d=5 PB-pass representative."""
import sys, json, random, itertools
import mv, zb
from mv import mul, inv, pw, orbits, cyc_len_on, ctype
def dec(d, u, act, R):
    m, U, V, X, Y, S = act; n = d + 2; N = d
    b1, info = mv.mv_b1(d, N, n, m, U, V, X, Y, S, closed_check=True)
    c = mv.tube_c(d, N, m, U, S, R)
    Lc = mul(pw(U, d), pw(m, -d*(d+1))); Li = mul(pw(X, d+1), pw(m, -(d+1)*(d+2)))
    GP = [m, Lc] + [mul(s, m, inv(s)) for s in S] + [mul(inv(s), m, s) for s in S]
    U1 = [x for x in range(n) if m[x] == x and x not in R]
    om = len(orbits(GP, U1)) if U1 else 0
    def loc(a, b, p, lam):
        h = pw(a, p); Qs = orbits([a, b], range(n)); dl = 0
        for Q in Qs:
            beta = len(orbits([m, lam], Q))
            dl += 2 + len(Q)//cyc_len_on(h, Q[0]) - len(orbits([a], Q)) - len(orbits([b], Q)) - beta
        return len(Qs), dl
    qc, dc = loc(U, V, d, Lc); qi, di = loc(X, Y, d+1, Li)
    dev = b1 - (2*c + n*N - 1)
    assert dev == 3 - c + om - qc - qi + dc + di + info['kerdelta'], (dev, c, om, qc, qi, dc, di, info)
    return dict(dev=dev, c=c, omega=om, Qc=qc, Qinf=qi, dc=dc, dinf=di, ker=info['kerdelta'])
if __name__ == '__main__':
    for d in (2, 3):
        acts, *_, R = mv.admissible(d, 0); H = {}
        for a in acts[::7 if d == 3 else 1]:
            k = tuple(sorted(dec(d, 0, a, R).items())); H[k] = H.get(k, 0) + 1
        print(f'd={d} u=0 checked {len(acts[::7 if d == 3 else 1])}:'); [print('  ', v, dict(k)) for k, v in sorted(H.items())]
    d, u = 5, 1; n = 7; N = 5; R = set(range(3, 7)); random.seed(5)
    m = tuple([1, 0] + list(range(2, n))); allp = list(itertools.permutations(range(n)))
    cusp = [(mul(m, V), V) for V in allp if ctype(mul(m, V)) == (1, 1, 5) and ctype(V) == (1, 1, 2, 3)
            and pw(mul(m, V), d) == pw(V, d+1) and zb.zb_ok(d, n, m, mul(m, V), V, R, [m])[0]]
    inf = [(mul(m, Y), Y) for Y in allp if ctype(Y) == (7,) and pw(mul(m, Y), d+1) == pw(Y, d+2)]
    notR = {0, 1, 2}; nodes = [s for s in allp if mul(m, mul(s, m, inv(s))) == mul(mul(s, m, inv(s)), m) and not ({s[x] for x in notR} & notR)]
    last = {}
    for s in nodes: last.setdefault(mul(s, m, inv(s), inv(s), m, s), []).append(s)
    H = {}; rep = None
    while sum(H.values()) < 40:
        U, V = random.choice(cusp); X, Y = random.choice(inf); pre = [random.choice(nodes) for _ in range(N-1)]
        Lc = mul(pw(U, d), pw(m, -30)); need = mul(inv(Lc), pw(X, 6), pw(m, -42), pw(m, 10)); p = tuple(range(n))
        for s in pre: p = mul(p, s, m, inv(s), inv(s), m, s)
        for sl in last.get(mul(inv(p), need), [])[:1]:
            S = pre + [sl]
            if len(orbits([m, U, V, X, Y] + S, range(n))) != 1: continue
            r = dec(d, u, (m, U, V, X, Y, S), R); k = tuple(sorted(r.items())); H[k] = H.get(k, 0) + 1
            if r['dev'] == 0 and rep is None: rep = dict(d=d, u=u, m=m, U=U, V=V, X=X, Y=Y, S=S, R=sorted(R), **r)
    print('d=5 u=1 random 40:'); [print('  ', v, dict(k)) for k, v in sorted(H.items())]
    json.dump(rep, open('rep_d5_u1_pass.json', 'w')); print('representative:', rep)
