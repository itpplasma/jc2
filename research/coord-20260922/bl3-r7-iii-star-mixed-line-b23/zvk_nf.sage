# ZvK at the genuine exceptional points of the line b=-2/3 over a quadratic number field
# usage: sage zvk_nf.sage D   -> e0 = sqrt(D)/9, e0^2 = D/81 (D=-3: C2 through node n1; D=-6: cusp of C2 on C1)
import sys
D = ZZ(sys.argv[1])
P.<z> = QQ[]
K.<r> = NumberField(z^2 - D, embedding=CC(0, sqrt(-D)))
e0 = r/9
print("e0^2 =", e0^2)
R.<x,y> = K[]
f1 = y^2 - x*(x+1)^2
f2 = (y-e0)^2 - (x+2/3)^3
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
G, dic = fundamental_group_arrangement([f1,f2], projective=False, puiseux=False)
print("meridians dict:", dic)
print("abelian invariants:", G.abelian_invariants())
S = G.simplified()
print("simplified:", S)
