# R7(i) support S3 = {(t^2,t^3+t), (s^2+s,s^3)}: affine mutual points and complement group.
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
T.<t,s,X,Y> = QQ[]
f1 = T.ideal([X - t^2, Y - t^3 - t]).elimination_ideal([t, s]).gens()[0]
f2 = T.ideal([X - s^2 - s, Y - s^3]).elimination_ideal([t, s]).gens()[0]
R.<x,y> = QQ[]
g1 = R(f1.subs(t=0, s=0)(0, 0, x, y)); g2 = R(f2.subs(t=0, s=0)(0, 0, x, y))
res = g1.resultant(g2, y).univariate_polynomial()
print('C1', g1, '| C2', g2); print('mutual x-resultant', factor(res))
G, dic = fundamental_group_arrangement([g1, g2], projective=False)
print('ngens', G.ngens(), 'abelian inv', G.abelian_invariants(), 'simplified rels', G.simplified().relations(), 'dic', dic)
# Oracle: same curves after (x,y) -> (x + 3y/11, y + 2x/13), a projection centre off both closures.
h1 = g1(x + 3*y/11, y + 2*x/13); h2 = g2(x + 3*y/11, y + 2*x/13)
H, dic2 = fundamental_group_arrangement([h1, h2], projective=False)
print('oracle ngens', H.ngens(), 'abelian inv', H.abelian_invariants(), 'simplified', H.simplified().relations())
