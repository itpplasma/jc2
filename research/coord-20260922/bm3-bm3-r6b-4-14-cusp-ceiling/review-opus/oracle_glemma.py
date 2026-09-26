#!/usr/bin/env python3
"""Reviewer oracle for s.1/s.3/s.4 of C414 (own code).
(a) T(2,7) companion Euler records from the orbifold Euler characteristic
    d*chi(base E(T(2,7))) = chi(capped base) - r, d=q+r, chi=1-1/2-6/7=-5/14.
(b) literal level range: gaps of <4,14,28-j> vs finite delta 78-delta_inf.
(c) brute-force enumeration of eqs (1),(2) (b=0, v<=1, v=0 at B=0) per (j,e)."""
from fractions import Fraction as F
from math import gcd
from itertools import product
chi = 1 - F(1, 2) - F(6, 7)
recs = []                                   # (q, r, a2, a7)
for q in range(1, 300):
    for r in range(0, 300):
        for a2, a7 in product((0, 1), repeat=2):
            if (q + r)*chi == 1 - F(a2, 2) - F(6*a7, 7) - r:
                recs.append((q, r, a2, a7))
print('chi(E(T27) base) =', chi)
print('E set', sorted({9*r - 5*q for q, r, _, _ in recs}))
print('max (q+r)/q =', max(F(q + r, q) for q, r, _, _ in recs),
      [x for x in recs if F(x[0] + x[1], x[0]) == max(F(q + r, q) for q, r, _, _ in recs)])
print('r=0 records', [x for x in recs if x[1] == 0])
QR = {(q, r) for q, r, _, _ in recs}
def gaps(gen):
    S = set(); top = 400
    for n in range(top):
        if n == 0 or any(n >= g and (n - g) in S for g in gen): S.add(n)
    return sum(1 for n in range(top) if n not in S)
def dinf2(j):   # 2*delta of (10;14,14+j): sum (e_{i-1}-e_i)(beta_i-1)
    return (10 - 2)*(14 - 1) + (2 - 1)*(14 + j - 1)
lev = {}
for j in range(1, 28, 2):
    fin = F(13*12, 2) - F(dinf2(j), 2)
    g = gaps([4, 14, 28 - j])
    lev[j] = (fin, g)
    print('j=%2d finite delta %s gaps %d %s' % (j, fin, g, 'OK' if fin <= g else 'IMPOSSIBLE'))
def comps(total, parts):
    if parts == 1:
        yield (total,); return
    for x in range(1, total - parts + 2):
        for rest in comps(total - x, parts - 1): yield (x,) + rest
def companion_ok(L, D):
    # exists n | L with q=L/n, D=n(q+r), (q,r) a record; ordinary r=0 needs gcd(D,14)=1
    for n in range(1, L + 1):
        if L % n: continue
        q = L // n
        if D % n: continue
        r = D//n - q
        if r < 0 or (q, r) not in QR: continue
        if r == 0 and gcd(D, 14) != 1: continue
        return True
    return False
def survivors(e, B):
    G = gcd(e, B) if B else e
    N = e // G; out = []
    for k in range(0, G + 1):
        for t in range(1, G + 2):
            A = B//G if B else 0
            for v in ((0,) if (B == 0 or (abs(A) >= 2 and A % 2 == 0)) else (0, 1)):
                if 2*(t - 1) + v != G - k: continue      # b=0; v=0 for even |A|>=2
                Ltot = N*(G + k)
                for Ls in comps(Ltot, t):
                    for Ds in comps(2*e, t):
                        if all(companion_ok(L, D) for L, D in zip(Ls, Ds)):
                            out.append((k, t, v, Ls, Ds))
    return G, out
N0 = {1: 23, 3: 21, 5: 17, 7: 15}
tot = []
for j in range(1, 22, 2):
    B = 17 - j
    emax = min((N0.get(j, 13) + 1)//2, int(lev[j][0]))
    row = []
    for e in range(2, emax + 1):
        G, s = survivors(e, B)
        row.append((e, G, len(s)))
        if G <= 2: assert not s, (j, e, s)
        if s: tot.append((j, e))
    print('j=%2d B=%3d emax=%2d (e,G,#abstract survivors):' % (j, B, emax), row)
print('cells with abstract survivors:', len(tot), tot)
for j,e in tot:
    print(' ', (j,e), survivors(e,17-j)[1][:3])
