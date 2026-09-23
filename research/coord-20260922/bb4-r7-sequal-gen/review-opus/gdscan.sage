# Search for a type-(4,6) polynomial curve with nonabelian complement (low-index test), kappa_D = 4.
import sys, time
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y> = QQ[]; S.<t,X,Y> = QQ[]
P = sage_eval(sys.argv[1], locals={'t': t}); Q = sage_eval(sys.argv[2], locals={'t': t})
FD = R(S(P - X).resultant(S(Q - Y), t).subs(X=x, Y=y))
t0 = time.time(); G = fundamental_group(FD, projective=False).simplified(); gg = G.gap()
print(sys.argv[1:], 'time %.1f' % (time.time()-t0), 'ngens', len(G.gens()), 'H1', libgap.AbelianInvariants(gg),
      'LI<=5', [len([K for K in libgap.LowIndexSubgroupsFpGroup(gg, 5) if libgap.Index(gg, K) == k]) for k in range(1, 6)])
