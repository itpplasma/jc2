R.<X,Y> = QQ[]
F = -X^5 + 8*X^4 - 4*X^3*Y + 13*X^2*Y^2 + Y^4 - 13*X^3 - 56*X^2*Y + 45*X*Y^2 + 2*Y^3 + 52*X^2 - 36*X*Y + 17*Y^2 - 17*X
# generic linear change of coordinates as independent projection direction check
F2 = F.subs({X: X+3*Y, Y: 2*X+Y})
from sage.schemes.curves.zariski_vankampen import fundamental_group
G2 = fundamental_group(F2)
print("num gens:", len(G2.gens()), "num rels:", len(G2.relations()))
print(G2)
print("abelian?", G2.abelianization())
