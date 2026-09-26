R.<X,Y> = QQ[]
F = -X^5 + 8*X^4 - 4*X^3*Y + 13*X^2*Y^2 + Y^4 - 13*X^3 - 56*X^2*Y + 45*X*Y^2 + 2*Y^3 + 52*X^2 - 36*X*Y + 17*Y^2 - 17*X
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group(F)
print("num gens:", len(G.gens()))
print("num rels:", len(G.relations()))
print(G)
