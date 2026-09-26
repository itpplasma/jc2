import sys, time
R.<x,y,t> = QQ[]
cases = {'L5':(t^3-3*t, t^5-5/2*t^4+5*t^2-5*t),
 'L8':(t^3-3*t, t^5+2*t^4-4*t^2-5*t),
 'L9':(t^3, t^5+t^4)}
name = sys.argv[1]
X0,Y0 = cases[name]
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]; g = S(f.subs(x=X,y=Y))
t0=time.time()
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group(g, simplified=False, puiseux=False)
print("time", time.time()-t0)
Gg = G.gap()
rels = Gg.RelatorsOfFpGroup()
print(name, "ngens", G.ngens(), "nrels", len(rels))
for r in rels:
    print(libgap.ExtRepOfObj(r))
