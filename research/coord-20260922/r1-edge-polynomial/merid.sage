# meridian-generated (unsimplified) presentation, exported to GAP; low-index scan idx<=10
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y,t> = QQ[]
cases = {'L4':(t^3-3*t, t^5-7/2*t^4-t^2+11*t),'L5':(t^3-3*t, t^5-5/2*t^4+5*t^2-5*t),
 'L7':(t^3-3*t, t^5+10*t^4+80*t^2-205*t),'L8':(t^3-3*t, t^5+2*t^4-4*t^2-5*t),'L9':(t^3, t^5+t^4),
 'C2':(t^3-3*t, t^4+6*t^2-16*t)}
name = sys.argv[1]; X0,Y0 = cases[name]
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]; g = S(f.subs(x=X,y=Y))
G = fundamental_group(g, simplified=False)
Gg = G.gap()
L = libgap.LowIndexSubgroupsFpGroup(Gg, int(sys.argv[2]))
out = []
m0 = Gg.GeneratorsOfGroup()[0]
for H in L:
    n = int(libgap.Index(Gg, H))
    if n < 2: continue
    hom = libgap.FactorCosetAction(Gg, H); I = libgap.Image(hom)
    if not bool(libgap.IsAbelian(I)):
        m = libgap.Image(hom, m0)
        out.append((n, int(libgap.NrMovedPoints(m)), str(libgap.CycleStructurePerm(m)), int(libgap.Size(I))))
print(name, "ngens", G.ngens(), "nonabelian transitive images idx<=", sys.argv[2], "[n, moved pts of meridian, cycles, |Im|]:")
print(out)
