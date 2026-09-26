#!/usr/bin/env python3
"""Reviewer oracle for the node count of the exact (6,9) member (resultant +
numeric pairing, not Groebner): distinct double-point pairs and image points."""
import sympy as sp, mpmath as mp
t, s = sp.symbols('t s')
p = t**6 - 2*t**2; q = 2*t**9 + t**6 - 6*t**5 - 2*t**2 + 3*t
print("gcd(p',q') =", sp.gcd(sp.diff(p, t), sp.diff(q, t)))
f1 = sp.cancel((p - p.subs(t, s))/(t - s)); f2 = sp.cancel((q - q.subs(t, s))/(t - s))
R = sp.Poly(sp.resultant(f1, f2, t), s)
print("resultant degree", R.degree(), "factors", [(sp.Poly(f, s).degree(), e) for f, e in sp.factor_list(R.as_expr())[1]])
mp.mp.dps = 40
pairs = []
for r in sp.Poly(R, s).nroots(n=30, maxsteps=200):
    g1 = sp.Poly(f1.subs(s, r), t); rts = g1.nroots(n=30, maxsteps=200)
    for tt in rts:
        if abs(complex(f2.subs({s: r, t: tt}))) < 1e-12 and abs(complex(tt - r)) > 1e-8:
            pairs.append((complex(tt), complex(r)))
un = []
for a, b in pairs:
    if not any(abs(a-c)+abs(b-d) < 1e-8 or abs(a-d)+abs(b-c) < 1e-8 for c, d in un):
        un.append((a, b))
pts = []
for a, b in un:
    P = (complex(p.subs(t, a)), complex(q.subs(t, a)))
    if not any(abs(P[0]-u)+abs(P[1]-v) < 1e-8 for u, v in pts): pts.append(P)
print("ordered pairs", len(pairs), "unordered", len(un), "distinct image points", len(pts))
