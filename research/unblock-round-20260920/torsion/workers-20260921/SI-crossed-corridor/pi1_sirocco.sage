#!/usr/bin/env sage
# pi_1(A^2 minus C) for C = image(p, q), p = t^4 + 4t, q = q_lam, via Sage's
# Zariski-van Kampen implementation (sirocco certified braid monodromy).
# Usage: sage pi1_sirocco.sage [lam]   (default lam = 3; lam rational)
# Worker SI-crossed-corridor, 21 Sep 2026.  Evidence only (computation).
import sys, time
from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group

lam = QQ(sys.argv[1]) if len(sys.argv) > 1 else QQ(3)
R = PolynomialRing(QQ, 't'); t = R.gen()
p = t**4 + 4*t
q = t**10 + 10*t**7 + 30*t**4 + 20*t + lam*(t**6 + 6*t**3) + (6*lam - 20)*t**2
print("lam =", lam, " q =", q)
S = PolynomialRing(QQ, ['x', 'y'], order='lex'); x, y = S.gens()
Rt = PolynomialRing(S, 't'); tt = Rt.gen()
F = (p(tt) - x).resultant(q(tt) - y)
F = S(F)
if F.polynomial(y).leading_coefficient() != 1:
    F = -F
print("F degree total", F.degree(), " deg_y", F.degree(y), " deg_x", F.degree(x))
print("monic in y:", F.polynomial(y).leading_coefficient() == 1)
print("F irreducible:", len(F.factor()) == 1)
# discriminant points of the x-projection (critical values)
D = F.discriminant(y)
Dx = PolynomialRing(QQ, 'x')(D.univariate_polynomial()) if D != 0 else None
print("disc factors:", [(f.degree(), e) for f, e in Dx.factor()])
print("disc real/complex roots (numeric):")
for r, m in Dx.roots(ring=CC):
    print("   ", r, " mult", m)
t0 = time.time()
bm = braid_monodromy(F)
if isinstance(bm, tuple):
    print("braid_monodromy returned tuple of length", len(bm), [type(c).__name__ for c in bm])
    print("components 1..:", [str(c)[:300] for c in bm[1:]])
    bm = bm[0]
print("braid_monodromy time", round(time.time() - t0, 1), "s")
print("number of braids:", len(bm))
B = bm[0].parent()
print("braid group:", B)
for i, b in enumerate(bm):
    print("braid", i, ":", b.Tietze(), " perm:", b.permutation(), " exponent sum:", b.exponent_sum())
t0 = time.time()
G = fundamental_group(F, simplified=True, projective=False, puiseux=True)
print("fundamental_group time", round(time.time() - t0, 1), "s")
print("G =", G)
print("abelian invariants:", G.abelian_invariants())
Gs = G.simplified()
print("simplified:", Gs)
print("ngens", Gs.ngens(), " nrels", len(Gs.relations()))
try:
    print("order:", Gs.order())
except Exception as e:
    print("order: n/a", e)
