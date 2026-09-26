# independent oracle: Sage (sirocco) ZvK presentation, dumped as GAP relators
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
S.<x,y> = QQ[]
curves = {'B4': -x^4 - 6*x^2*y + 2*x^2 + y^3 - 6*y^2 + 9*y}
R.<X,Y,t> = QQ[]
fL5 = R.ideal([X-(t^3-3*t), Y-(t^5-5/2*t^4+5*t^2-5*t)]).elimination_ideal([t]).gens()[0]
curves['L5'] = S(fL5.subs(X=x,Y=y))
for name, g in curves.items():
    G = fundamental_group(g, simplified=False)
    print(name, 'ngens', G.ngens())
    print(name, 'rels', [r.Tietze() for r in G.relations()])
