# Independent oracle: Sage zariski_vankampen (sirocco-certified braid monodromy)
import sys
b = QQ(sys.argv[1]); e0 = QQ(sys.argv[2])
c1 = 1 + 3*b/2
R.<x,y> = QQ[]
f1 = y^2 - x*(x+1)^2
f2 = (y-e0)^2 - (x-b)*(x-b+c1)^2
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group(f1*f2, projective=False)
print("b,e0 =", b, e0)
print("G =", G)
print("abelian invariants:", G.abelian_invariants())
S = G.simplified()
print("simplified:", S, S.relations())
print("is_abelian:", S.is_abelian())
