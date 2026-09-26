# Reviewer's own ZvK wrapper: curve from direct implicitization via elimination ideal
# (not a t-resultant), then sirocco at a chosen linear change of coordinates.
import sys
from sage.schemes.curves import zariski_vankampen as zvk
s,m,k = [QQ(a) for a in sys.argv[1:4]]; a_sh = QQ(sys.argv[4]); tag=sys.argv[5]
R.<t,x,y> = PolynomialRing(QQ, order='lex')
pp = 4*(t^2 - s*t + m)*(t + s); qp = (t^2 - s*t + m)*(6*t^3 + 6*s*t^2 + (6*s^2 - 6*m)*t + k)
T.<u> = QQ[]
p = T(pp.subs(t=u)).integral(); q = T(qp.subs(t=u)).integral()
I = R.ideal([x - p(t), y - q(t)])
G = I.elimination_ideal([t]).gens()
assert len(G)==1
S.<X,Y> = QQ[]
F = S(G[0].subs(t=0)(t=0,x=X,y=Y)) if False else S(str(G[0]).replace('x','X').replace('y','Y'))
print(tag, "implicit F degs", F.degree(X), F.degree(Y), "squarefree", F.is_squarefree(), "nfactors", len(F.factor()), flush=True)
Fs = S(F(X=X + a_sh*Y, Y=Y))
Gp = zvk.fundamental_group(Fs)
H = Gp.gap()
print(tag, "ngens", Gp.ngens(), "rels", [str(r) for r in Gp.relations()], "abinv", list(H.AbelianInvariants()), flush=True)
L = H.LowIndexSubgroupsFpGroup(7)
from collections import Counter
print(tag, "index<=7 class counts", sorted(Counter([int(H.Index(K)) for K in L]).items()), flush=True)
