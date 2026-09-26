#!/usr/bin/env python3
"""Term-by-term decomposition of Delta_PB (see proof.md section 2)."""
import sys
from collections import Counter
import mv
from mv import orbits, cyc_len_on, pw, mul, inv, ctype

def local_seifert(a, b, p, m, n, lam):
    h = pw(a, p); t = 0
    for Q in orbits([a, b], range(n)):
        t += 1 + len(Q)//cyc_len_on(h, Q[0]) - len(orbits([a], Q)) - len(orbits([b], Q))
    return t - len(orbits([m, lam], range(n)))

def terms(d, u, N, act, R):
    m, U, V, X, Y, S = act; n = d + 2
    b1, info = mv.mv_b1(d, N, n, m, U, V, X, Y, S, closed_check=False)
    c = mv.tube_c(d, N, m, U, S, R)
    Lc = mul(pw(U, d), pw(m, -d*(d+1))); Li = mul(pw(X, d+1), pw(m, -(d+1)*(d+2)))
    A = [mul(s, m, inv(s)) for s in S]; B = [mul(inv(s), m, s) for s in S]
    TP = sum(1 + 2*N*len(O)//cyc_len_on(m, O[0]) for O in orbits([m, Lc] + A + B, range(n)))
    TH = sum(len(orbits([m, a], range(n))) for a in A)
    LC = local_seifert(U, V, d, m, n, Lc); LI = local_seifert(X, Y, d+1, m, n, Li)
    ker = info['kerdelta']
    assert b1 == 1 + TP + LC + LI - TH + ker
    dev = b1 - (2*c + n*N - 1)
    fixK = len([k for k in range(n) if U[k] == k and V[k] == k])
    return dict(c=c, dev=dev, TPnode=TP - TH - n*N, LC=LC, LI=LI, ker=ker, fixK=fixK,
                X=ctype(X), Y=ctype(Y), U=ctype(U), V=ctype(V), Lc=ctype(Lc), Li=ctype(Li))

if __name__ == '__main__':
    d = int(sys.argv[1]); u = int(sys.argv[2]); N = d
    acts, *_, R = mv.admissible(d, u)
    step = max(1, len(acts)//int(sys.argv[3])) if len(sys.argv) > 3 else 1
    H = Counter()
    for act in acts[::step]:
        t = terms(d, u, N, act, R)
        H[tuple((k, t[k]) for k in ('c', 'dev', 'TPnode', 'LC', 'LI', 'ker', 'fixK', 'U', 'V', 'X', 'Y', 'Lc', 'Li'))] += 1
    print(f'd={d} u={u} sampled {len(acts[::step])}/{len(acts)}')
    for k, v in sorted(H.items()): print(v, ' '.join(f'{a}={b}' for a, b in k))
