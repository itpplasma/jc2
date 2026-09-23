# Sage zariski_vankampen (sirocco) for C1 u C2 on the mixed line b=-2/3
# usage: sage zvk.sage e0 eps   (eps=0: x-projection; eps!=0: coordinates X=x+eps*y, Y=y)
import sys
e0 = QQ(sys.argv[1]); eps = QQ(sys.argv[2])
b = QQ(-2/3); c1 = 1+3*b/2
R.<x,y> = QQ[]
X = x - eps*y   # old x in terms of new (x,y)
f1 = y^2 - X*(X+1)^2
f2 = (y-e0)^2 - (X-b)*(X-b+c1)^2
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
G, dic = fundamental_group_arrangement([f1,f2], projective=False, puiseux=False)
print("e0,eps =", e0, eps)
print("G =", G)
print("meridians dict:", dic)
print("abelian invariants:", G.abelian_invariants())
S = G.simplified()
print("simplified:", S)
print("relations:", S.relations())
