# Independent recheck of the w8r2 control_nonabelian.sage flagged discrepancy:
# curve X = T^4+4T, Y = T^6+6T^3+6T^2 (the FA/08 R6(a') "deepest p=t^4+4t member",
# (4,6) type). Fresh session, same construction, to see if sirocco really returns
# abelian (contradicting expectation) or if the earlier run had an error.
T = polygen(QQ,'T')
Rxy.<x,y> = QQ[]
S.<Tv> = PolynomialRing(Rxy)
f1 = Tv^4 + 4*Tv - x
f2 = Tv^6 + 6*Tv^3 + 6*Tv^2 - y
g = f1.resultant(f2)
print("deg_x", g.degree(x), "deg_y", g.degree(y))
gxy = g.univariate_polynomial if False else g
# factor to check irreducibility / singularity sanity
print("factors:", g.factor())
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group(g, projective=False)
print("ngens", G.ngens(), "nrels", len(G.relations()))
print("abelian_invariants", G.abelian_invariants())
Gs = G.simplified()
print("simplified ngens", Gs.ngens(), "nrels", len(Gs.relations()))
for r in Gs.relations():
    print("rel:", r.Tietze())
