import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y,t> = QQ[]
cases = {'L8':(t^3-3*t, t^5+2*t^4-4*t^2-5*t),'L9':(t^3, t^5+t^4)}
X0,Y0 = cases[sys.argv[1]]
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
print("f =", f)
S.<X,Y> = QQ[]
for lab,g in [("xproj",S(f.subs(x=X,y=Y))),("yproj",S(f.subs(x=Y,y=X)))]:
    G = fundamental_group(g, simplified=False); Gg=G.gap()
    L = libgap.LowIndexSubgroupsFpGroup(Gg, 6)
    idx = sorted(int(libgap.Index(Gg,H)) for H in L)
    print(lab, "deg_Y", g.degree(Y), "ngens", G.ngens(), "abinv", libgap.AbelianInvariants(Gg), "lowindex<=6 indices", idx, flush=True)
