# pi_1(C^2 - C1 u C2) at a rational (b,e0) via sirocco ZvK; eps!=0 = sheared projection X=x-eps*y
# usage: sage zvk_q.sage b e0 eps
import sys
from sage.all import *
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
b, e0, eps = [QQ(sage_eval(s)) for s in sys.argv[1:4]]
c1 = 1 + QQ(3)/2*b
R = PolynomialRing(QQ, 'x,y'); x, y = R.gens(); X = x - eps*y
f1 = y**2 - X*(X+1)**2; f2 = (y-e0)**2 - (X-b)*(X-b+c1)**2
print("b,e0,eps =", b, e0, eps)
G, dic = fundamental_group_arrangement([f1, f2], projective=False, puiseux=False)
S = G.simplified()
print("abelian invariants:", G.abelian_invariants())
print("simplified:", S); print("meridians:", dic)
# Z^2 test: two generators, the single relator a commutator
ok = len(S.gens()) == 2 and len(S.relations()) == 1 and S.relations()[0].abelian_invariants() if False else None
print("ngens", len(S.gens()), "nrels", len(S.relations()))
