# Regenerates the complement presentations used in cp0_gap.g / cp0_fox.py.
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
for fl in [[y^2 - x^3], [y^2 - x^3, x^2 - y^3]]:
    G, dic = fundamental_group_arrangement(fl)
    print(fl, G.gens(), G.relations(), dic)
    print("abelian invariants:", G.abelian_invariants())
