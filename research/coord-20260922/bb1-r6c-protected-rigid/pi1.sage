# bb1-r6c: pi_1(A^2 minus C) for the rigid (4,10) member, two projections.
# Usage: sage pi1.sage [swap]   swap=1: project to the y-axis (fibre coordinate x, B_10)
import sys, time
from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
swap = len(sys.argv) > 1 and sys.argv[1] == '1'
R = PolynomialRing(QQ,'t'); t = R.gen()
p = t**4 + 4*t
q = t**10 + 10*t**7 - QQ(10)/3*t**6 + 30*t**4 - 20*t**3 + 20*t**2 + 20*t
S = PolynomialRing(QQ,['x','y']); x, y = S.gens()
Rt = PolynomialRing(S,'T'); T = Rt.gen()
F = S((p(T)-x).resultant(q(T)-y))
if swap: F = F(y, x)

lc = F.polynomial(y).leading_coefficient(); F = S(F*QQ(1)/lc)
print("swap", swap, "deg_y", F.degree(y), "lc", lc)
D = PolynomialRing(QQ,'x')(F.discriminant(y).univariate_polynomial())
print("disc deg", D.degree(), "pattern", [(f.degree(), e) for f, e in D.factor()])
t0 = time.time()
bm = braid_monodromy(F)[0]
print("bm time %.1f s, %d braids" % (time.time()-t0, len(bm)))
for b in bm: print("  braid", b.Tietze(), "expsum", b.exponent_sum())
print("sum expsum", sum(b.exponent_sum() for b in bm))
prod_b = prod(bm)
print("product braid", prod_b.Tietze(), " perm", prod_b.permutation())
G = fundamental_group_from_braid_mon(bm)
G2 = G.simplified()
print("G simplified:", G2)
print("abelian invariants", G2.abelian_invariants())
gg = G2.gap()
print("GAP size-type check: IsAbelian?", libgap.eval("IsAbelian")(gg) if G2.ngens() < 1 else "n/a")
for k in range(2, 7):
    L = libgap.LowIndexSubgroupsFpGroup(gg, k)
    idx = sorted([int(libgap.Index(gg, H)) for H in L])
    print("index<=%d subgroups (conj classes):" % k, len(L), " index multiset", idx)
save(bm, "bm_swap%d.sobj" % int(swap))
