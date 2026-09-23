# S4 with g2 taken REDUCED (the raw resultant of f2x,f2y is (x^2-x-y)^2,
# a doubled parabola -- the t->x=t^2 fold makes C2's image curve just the
# smooth conic y=x^2-x; pi_1 of the complement depends on the SUPPORT, so
# use the reduced curve, not the scheme-theoretic doubled resultant).
Rxy.<x,y> = QQ[]
S.<Tv> = PolynomialRing(Rxy)

f1x = Tv**3 - Tv - x
f1y = Tv**2 - y
g1 = f1x.resultant(f1y)
print("g1 factor:", g1.factor())

g2red = -x**2 + x + y
print("g2 (reduced):", g2red)

gunion = g1 * g2red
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

gunion_swap = gunion.subs({x: y, y: x})
t1 = time.time()
G2 = fundamental_group(gunion_swap, projective=False, puiseux=False)
print("PROJECTION 2 (y-fibration, x<->y swapped): ngens", G2.ngens(),
      "nrels", len(G2.relations()), "time", time.time()-t1)
print("abelian_invariants", G2.abelian_invariants())
