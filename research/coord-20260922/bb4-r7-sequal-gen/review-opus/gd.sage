# Reviewer oracle (Sage/sirocco ZvK; not the author's numpy tracker): G_D for D=(t^4, 2t^6+t^ee).
import sys, time
from sage.schemes.curves.zariski_vankampen import fundamental_group
ee = int(sys.argv[1])
R.<x,y> = QQ[]; S.<t,X,Y> = QQ[]
FD = R(S(t^4 - X).resultant(S(2*t^6 + t^ee - Y), t).subs(X=x, Y=y))
print('ee', ee, 'FD degree', FD.degree())
t0 = time.time(); G = fundamental_group(FD, projective=False)
G = G.simplified()
print('time %.1f' % (time.time()-t0), G)
gg = G.gap(); print('H1', libgap.AbelianInvariants(gg), 'abelian?', libgap.IsAbelian(gg) if len(G.gens())<=2 else 'n/a')
print('LI', [len([K for K in libgap.LowIndexSubgroupsFpGroup(gg, 5) if libgap.Index(gg, K) == k]) for k in range(1, 6)])
