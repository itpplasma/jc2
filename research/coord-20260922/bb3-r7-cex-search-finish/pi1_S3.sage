# S3_shift_cusps: C1=(t^2, t^3+t), C2=(t^2+t, t^3). Implicit curves via
# resultant elimination (same pattern as r6a_46_sirocco.sage), then pi_1 of
# the complement of the union S_F = {g1=0} u {g2=0} in C^2 via sage's
# Zariski-van Kampen (sirocco-backed) fundamental_group, TWO projections
# (swap x<->y) as the required cross-check, puiseux=False (numeric/braid
# monodromy default method, not the Puiseux-series algorithm).
T = polygen(QQ, 'T')
Rxy.<x,y> = QQ[]
S.<Tv> = PolynomialRing(Rxy)

f1x = Tv**2 - x
f1y = Tv**3 + Tv - y
g1 = f1x.resultant(f1y)
print("g1 factor:", g1.factor())

f2x = Tv**2 + Tv - x
f2y = Tv**3 - y
g2 = f2x.resultant(f2y)
print("g2 factor:", g2.factor())

gunion = g1 * g2
print("gunion degree x,y:", gunion.degree(x), gunion.degree(y))

from sage.schemes.curves.zariski_vankampen import fundamental_group
import time

t0 = time.time()
G = fundamental_group(gunion, projective=False, puiseux=False)
print("PROJECTION 1 (x-fibration): ngens", G.ngens(), "nrels", len(G.relations()),
      "time", time.time()-t0)
print("abelian_invariants", G.abelian_invariants())
Gs = G.simplified()
print("simplified ngens", Gs.ngens(), "nrels", len(Gs.relations()))
for r in Gs.relations():
    print("rel:", r.Tietze())

# second projection: swap x,y roles
gunion_swap = gunion.subs({x: y, y: x})
t1 = time.time()
G2 = fundamental_group(gunion_swap, projective=False, puiseux=False)
print("PROJECTION 2 (y-fibration, x<->y swapped): ngens", G2.ngens(),
      "nrels", len(G2.relations()), "time", time.time()-t1)
print("abelian_invariants", G2.abelian_invariants())
