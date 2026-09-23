T = polygen(QQ,'T')
Rxy.<x,y> = QQ[]
S.<Tv> = PolynomialRing(Rxy)
f1 = Tv^4+4*Tv - x
f2 = Tv^6+6*Tv^3+6*Tv^2 - y
g = f1.resultant(f2)
print("g=",g)
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group(g, projective=False)
print(G)
print(G.abelian_invariants())
