# Independent oracle: compare my tracker presentation with Sage/sirocco's ZvK presentation
# via numbers of subgroups of each index <= 6 (conjugacy-class reps from LowIndexSubgroupsFpGroup).
import sys
name, myfile = sys.argv[1], sys.argv[2]
from sage.schemes.curves.zariski_vankampen import fundamental_group
S.<x,y> = QQ[]
R.<X,Y,t> = QQ[]
par = {'B4': (t^3-3*t, t^4-2*t^2), 'L5': (t^3-3*t, t^5-5/2*t^4+5*t^2-5*t)}[name]
f = R.ideal([X-par[0], Y-par[1]]).elimination_ideal([t]).gens()[0]
G = fundamental_group(S(f.subs(X=x, Y=y)), simplified=False)
Gg = G.gap()
libgap.Read(myfile)
Gm = libgap.eval('F/rels')
def counts(H):
    L = libgap.LowIndexSubgroupsFpGroup(H, 6)
    c = {}
    for U in L:
        i = int(libgap.Index(H, U)); c[i] = c.get(i, 0) + 1
    return sorted(c.items())
cs, cm = counts(Gg), counts(Gm)
print(name, 'sage', cs); print(name, 'mine', cm); print(name, 'MATCH' if cs == cm else 'MISMATCH')
