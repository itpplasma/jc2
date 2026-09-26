# Reviewer oracle for S= at a generic (N)-position, equal slope 3/2, distinct kappa (1 vs 4).
# C={y^2=x^3}, D_w=(t^4+w1, 2t^6+t^ee+w2). Sage/sirocco ZvK + GAP; independent of braids.py/exact.py.
import sys, time
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement, fundamental_group
ee = int(sys.argv[1]); w1 = QQ(sys.argv[2]); w2 = QQ(sys.argv[3])
R.<x,y> = QQ[]; S.<t,X,Y> = QQ[]; T.<u> = QQ[]
FC = y^2 - x^3
h = T((2*u^6 + u^ee + w2)^2 - (u^4 + w1)^3)
print('ee', ee, 'w', (w1, w2), 'deg h', h.degree(), 'lc', h.leading_coefficient(),
      'squarefree', h.gcd(h.derivative()).degree() == 0, 'h(0)!=0', h(0) != 0)
# C's cusp is (0,0): D_w through origin?  resultant of the two coordinates
print('D_w misses cusp:', T(u^4 + w1).gcd(T(2*u^6 + u^ee + w2)).degree() == 0)
FD = R(S(t^4 + w1 - X).resultant(S(2*t^6 + t^ee + w2 - Y), t).subs(X=x, Y=y))
t0 = time.time()
G, dic = fundamental_group_arrangement([FC, FD], projective=False)
print('time %.1f ngens %d nrels %d' % (time.time()-t0, len(G.gens()), len(G.relations())))
print('meridians C:', dic[0], ' D:', dic[1]); print('relations:', G.relations())
gg = G.gap(); Fr = libgap.FreeGroupOfFpGroup(gg); rels = list(libgap.RelatorsOfFpGroup(gg))
fg = list(Fr.GeneratorsOfGroup()); idx = lambda m: int(str(m)[1:])
Cg = [fg[idx(m)] for m in dic[0]]; Dg = [fg[idx(m)] for m in dic[1]]
def li(H, n):
    return [len([K for K in libgap.LowIndexSubgroupsFpGroup(H, n) if libgap.Index(H, K) == k]) for k in range(1, n+1)]
GC = fundamental_group(FC, projective=False).gap()
GDs = fundamental_group(R(FD.subs(x=x-w1, y=y-w2)), projective=False)
GD = GDs.gap()
QC = Fr / (rels + Dg); QD = Fr / (rels + Cg)
Prod = Fr / (rels + [libgap.Comm(c, d) for c in Cg for d in Dg])
n = int(sys.argv[4]) if len(sys.argv) > 4 else 5
print('H1(G)', libgap.AbelianInvariants(gg))
print('LI G/<<D>>', li(QC, n), ' LI G_C', li(GC, n))
print('LI G/<<C>>', li(QD, n), ' LI G_D', li(GD, n))
print('LI G      ', li(gg, n), ' LI G/<<[C,D]>>', li(Prod, n))
bad = 0; tot = 0
Cm = [gg.GeneratorsOfGroup()[idx(m)] for m in dic[0]]; Dm = [gg.GeneratorsOfGroup()[idx(m)] for m in dic[1]]
for K in libgap.LowIndexSubgroupsFpGroup(gg, n+1):
    hom = libgap.FactorCosetAction(gg, K); im = libgap.Image(hom)
    NC = libgap.NormalClosure(im, libgap.Group([libgap.Image(hom, c) for c in Cm]))
    ND = libgap.NormalClosure(im, libgap.Group([libgap.Image(hom, d) for d in Dm]))
    tot += 1
    if not all(libgap.IsOne(libgap.Comm(a, b)) for a in libgap.GeneratorsOfGroup(NC) for b in libgap.GeneratorsOfGroup(ND)): bad += 1
print('transitive actions deg<=%d: %d, noncommuting normal closures: %d' % (n+1, tot, bad))
