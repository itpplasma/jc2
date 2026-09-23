#!/usr/bin/env python3
"""Missing-cap slope at fibre degree o>=1 from the corner chart (0) of 03-marked-collar-repair:
Q=u^-s, P=u^-r(A0+u^k w^e), k=e b+r+s-1.  T_M basis (d0,h0): d0=u-circle, h0=w-circle=m.
Path A: closed formulas.  Path B: brute force on the covering map T_M -> target torus.
Target torus basis (l,m): l=u-loop at eta fixed, m=eta-loop. Covering: d0->(1,k), h0->(0,e).
Target fibre h=-l (negative u-turn, eta fixed).  Cap meridian lambda=d0-b h0 (03 eq. (8))."""
from math import gcd
from fractions import Fraction as F
import itertools, sys

def pathA(r, s, e, b):
    k = e*b + r + s - 1
    g = gcd(e, k)
    o = e // g
    c = (r + s - 1) // g
    # lambda in rational (m, htilde) coordinates: a*m - htilde/o
    return dict(k=k, o=o, eps=g, c=c, lam_m=F(r+s-1, e), lam_h=F(-1, o))

def pathB(r, s, e, b):
    k = e*b + r + s - 1
    img = lambda v: (v[0], v[0]*k + v[1]*e)          # (x d0 + y h0) -> target (l,m)
    # smallest o>0 with o*(-l) in the image lattice, and its preimage
    o = None
    for t in range(1, 200):
        tgt = (-t, 0)
        # x = -t forced by l-coordinate; need -t*k + y e = 0
        num = t*k
        if num % e == 0:
            o = t; ht = (-t, num//e); break
    assert img(ht) == (-o, 0)
    # primitivity of ht
    assert gcd(abs(ht[0]), abs(ht[1])) == 1
    index = abs(1*e - 0*k)                             # index of image lattice = e
    eps = index // o
    lam = (1, -b)
    det = lam[0]*ht[1] - lam[1]*ht[0]                  # intersection lambda . htilde
    # rational coords of lambda in basis (m=h0=(0,1), ht): solve lam = p*(0,1)+q*ht
    q = F(lam[0], ht[0]); p = F(lam[1]) - q*ht[1]
    # brute-force base degree: count cosets of <ht> image ... check eps by orbit count on Z^2/Lambda
    lat = [(1, k), (0, e)]
    # orbits of translation by h=(-1,0) on Z^2/Lambda (Lambda = image), Lambda index e: reps (0,j), j mod e
    def red(v):  # reduce target vector mod Lambda to rep (0, j mod e)
        x, y = v; y -= x*k; return (0, y % e)
    seen, orbits = set(), []
    for j in range(e):
        v = (0, j)
        if v in seen: continue
        orb = []; w = v
        while w not in seen:
            seen.add(w); orb.append(w); w = red((w[0]-1, w[1]))
        orbits.append(len(orb))
    assert len(set(orbits)) == 1 and orbits[0] == o and len(orbits) == eps
    return dict(k=k, o=o, eps=eps, c=abs(det), lam_m=p, lam_h=q, ht=ht)

bad = 0; n = 0; o1 = 0; ogt1 = 0; c1_ogt1 = 0
for r in range(1, 9):
    for s in range(r+1, 13):
        if gcd(r, s) != 1: continue
        for e in range(1, 25):
            for b in range(-6, 7):
                A, B = pathA(r, s, e, b), pathB(r, s, e, b)
                n += 1
                for key in ('k', 'o', 'eps', 'c', 'lam_m', 'lam_h'):
                    if A[key] != B[key]: bad += 1; print('MISMATCH', r, s, e, b, key, A[key], B[key])
                if B['o'] == 1:
                    o1 += 1
                    a = (r+s-1)//e
                    # o=1: lambda = a m - h exactly as integer vectors, htilde=h=(k/e)h0-d0
                    assert B['ht'] == (-1, B['k']//e)
                    lam = (1, -b); rhs = (0 - B['ht'][0], a - B['ht'][1])
                    assert lam == rhs and (r+s-1) % e == 0, (r, s, e, b)
                else:
                    ogt1 += 1
                    assert (r+s-1) % e != 0
                    if B['c'] == 1: c1_ogt1 += 1
                assert B['c'] >= 1   # never a fibre-slope filling
print(f'cases={n} mismatches={bad} o=1:{o1} (lambda=a m - h verified) o>1:{ogt1} (of which cap cone 1: {c1_ogt1})')
print('o>1 iff e does not divide r+s-1; c=(r+s-1)/gcd(e,r+s-1) >= 1 always')
sys.exit(1 if bad else 0)
