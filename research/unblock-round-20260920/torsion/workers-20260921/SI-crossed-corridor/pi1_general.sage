#!/usr/bin/env sage
# pi_1(A^2 \ C) for C = image(p, q) via Sage/sirocco Zariski-van Kampen (x-projection, fibre y).
# Usage: sage pi1_general.sage "<p>" "<q>".  Worker SI-crossed-corridor, 21 Sep 2026. Evidence only.
import sys, time
from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group
R = PolynomialRing(QQ, 't'); t = R.gen()
p = R(sage_eval(sys.argv[1], locals={'t': t})); q = R(sage_eval(sys.argv[2], locals={'t': t}))
S = PolynomialRing(QQ, ['x', 'y'], order='lex'); x, y = S.gens()
Rt = PolynomialRing(S, 't'); tt = Rt.gen()
F = S((p(tt) - x).resultant(q(tt) - y))
if F.polynomial(y).leading_coefficient() != 1: F = -F
print("p =", p, " q =", q, " deg_y F =", F.degree(y), " monic:", F.polynomial(y).leading_coefficient() == 1, " irreducible:", len(F.factor()) == 1)
D = PolynomialRing(QQ, 'x')(F.discriminant(y).univariate_polynomial())
print("disc degree", D.degree(), " factors", [(f.degree(), e) for f, e in D.factor()])
t0 = time.time(); bm = braid_monodromy(F)[0]
print("braids:", len(bm), " exponent sums", [b.exponent_sum() for b in bm], " total", sum(b.exponent_sum() for b in bm), " time %.1f s" % (time.time() - t0))
G = fundamental_group(F, simplified=True, projective=False, puiseux=True)
print("G =", G, " abelian invariants", G.abelian_invariants())
