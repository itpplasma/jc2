# Independent pi_1 oracle (Sage/sirocco ZvK, not the author's bm.py/zvk.g):
# C=(t^3,t^4) (slope 4/3, G_C=T(3,4)), D_w=(t^4+1/3, t^6+t-2/7) (type (4,6) non-coprime, slope 3/2).
# Corollary G / Theorem S without gcd predicts G = G_C x G_D, meridians in their own factors.
import time
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
S.<t,X,Y> = QQ[]
FD = R(S(t^4 + 1/3 - X).resultant(S(t^6 + t - 2/7 - Y), t).subs(X=x, Y=y))
FC = y^3 - x^4
t0 = time.time()
G, dic = fundamental_group_arrangement([FC, FD], projective=False)
print('time %.1f ngens %d nrels %d' % (time.time()-t0, len(G.gens()), len(G.relations())))
print('meridians C:', dic[0], ' D:', dic[1])
gg = G.gap(); F = libgap.FreeGroupOfFpGroup(gg)
print('H1:', libgap.AbelianInvariants(gg))
cm = [gg.GeneratorsOfGroup()[int(str(m).split('x')[-1])] if False else None for m in []]
print('relations:', G.relations())
gg = G.gap(); gens = list(gg.GeneratorsOfGroup())
idx = lambda m: int(str(m)[1:])
Cm = [gens[idx(m)] for m in dic[0]]; Dm = [gens[idx(m)] for m in dic[1]]
print('H1(G):', libgap.AbelianInvariants(gg))
central = all(libgap.IsOne(libgap.Comm(d, c)) for d in Dm for c in gens) if False else None
# exact check on the presentation: each D-meridian generator commutes with every generator (relator present or derivable)
Fr = libgap.FreeGroupOfFpGroup(gg); rels = list(libgap.RelatorsOfFpGroup(gg)); fg = list(Fr.GeneratorsOfGroup())
Q = Fr / (rels + [fg[idx(m)] for m in dic[1]])   # G / <<D-meridians>> should be G_C = T(3,4)
T34 = libgap.eval('FreeGroup("a","b")'); a, b = T34.GeneratorsOfGroup(); T = T34 / [a**3 * b**-4]
def li(H, n=6):
    return [len([K for K in libgap.LowIndexSubgroupsFpGroup(H, n) if libgap.Index(H, K) == k]) for k in range(1, n+1)]
print('LI G/<<D>>:', li(Q), ' LI T(3,4):', li(T))
Zt = libgap.eval('FreeGroup("a","b","z")'); a, b, z = Zt.GeneratorsOfGroup()
P = Zt / [a**3 * b**-4, libgap.Comm(a, z), libgap.Comm(b, z)]
print('LI G:', li(gg), ' LI T(3,4)xZ:', li(P))
# normal-closure commutation over transitive actions of degree <= 6
bad = 0; tot = 0
for K in libgap.LowIndexSubgroupsFpGroup(gg, 6):
    hom = libgap.FactorCosetAction(gg, K); im = libgap.Image(hom)
    NC = libgap.NormalClosure(im, libgap.Group([libgap.Image(hom, c) for c in Cm]))
    ND = libgap.NormalClosure(im, libgap.Group([libgap.Image(hom, d) for d in Dm]))
    tot += 1
    if not all(libgap.IsOne(libgap.Comm(u, v)) for u in libgap.GeneratorsOfGroup(NC) for v in libgap.GeneratorsOfGroup(ND)): bad += 1
print('transitive actions deg<=6: %d, noncommuting normal closures: %d' % (tot, bad))
