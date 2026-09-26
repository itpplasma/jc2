# Unsimplified ZvK presentation with LOCAL meridian pairs per critical fibre (generic
# projection) for the nodal III* pair at the points of zvk_points.sage (same table).
# Adapted from bb6-r7-equal-kappa-strata/localbm.sage (braid_monodromy + conjugating braid).
# usage: sage localbm_points.sage IDX CHG OUT     CHG in {1,2}: two different generic linear
#        changes (two independent projections = two engines).
# LOC entries [e, w0, w1, curve(w0), curve(w1)]: local braid conjugate to sigma_1^e;
# e=1 smooth vertical tangency, e=2 node, e=3 cusp, e>=4 higher contact (not used by K1/K2).
import sys
from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_monodromy
load(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'zvk_table.py'))

idx = int(sys.argv[1]); chg = int(sys.argv[2]); out = sys.argv[3]
(b, e0), tag = points()[idx]
Fld, (bb, ee), phi = number_field_elements_from_algebraics([b, e0], minimal=True, embedded=True)
R = PolynomialRing(Fld, 'x,y'); x, y = R.gens()
c1 = 1 + QQ(3)/2*bb
fC = y**2 - x*(x+1)**2
fD = (y-ee)**2 - (x-bb)*(x-bb+c1)**2
if chg == 1: fC, fD = [f.subs({x: x+2*y, y: y-3*x}) for f in (fC, fD)]
if chg == 2: fC, fD = [f.subs({x: x-5*y, y: y+2*x}) for f in (fC, fD)]
res = braid_monodromy(fC*fD, arrangement=(fC, fD))
braids, strand, n = res[0], res[1], res[-1]
Fr = FreeGroup(n); X = Fr.gens(); B = braids[0].parent()
rels = []; loc = []; nonlocal_ = 0
def curve_of(wd):
    ab = [0]*n
    for (i, e) in wd.syllables():
        ab[X.index(i)] += e
    k = [j for j in range(n) if ab[j] != 0]; assert len(k) == 1 and ab[k[0]] == 1, ab
    return strand[k[0]]
for be in braids:
    for xx in X:
        r = xx**-1*(xx*be)
        if r != Fr.one(): rels.append(r)
    e = sum(sign(t) for t in be.Tietze())
    tau = B([1])**e
    w = tau.conjugating_braid(be)
    if w is None or w**-1*tau*w != be:
        nonlocal_ += 1; continue
    y0 = X[0]*w; y1 = X[1]*w
    loc.append((e, y0, y1, curve_of(y0), curve_of(y1)))
def gw(wd):
    if wd == Fr.one(): return "One(F)"
    return "*".join("x%d^%d" % (X.index(i), e) for (i, e) in wd.syllables())
with open(out, "w") as f:
    f.write('# point %d (%s) b=%s e0=%s chg=%d nonlocal_braids=%d types=%s\n' % (idx, tag, b, e0, chg, nonlocal_,
            [(l[0], l[3], l[4]) for l in loc]))
    f.write('F:=FreeGroup(%s);;\n' % ",".join('"x%d"' % i for i in range(n)))
    for i in range(n): f.write("x%d:=F.%d;;\n" % (i, i+1))
    f.write("G:=F/[%s];;\n" % ",".join(gw(r) for r in rels))
    f.write("strandC:=%s;;\n" % [i+1 for i in range(n) if strand[i] == 0])
    f.write("strandD:=%s;;\n" % [i+1 for i in range(n) if strand[i] == 1])
    f.write("LOC:=[%s];;\n" % ",".join("[%d,%s,%s,%d,%d]" % (l[0], gw(l[1]), gw(l[2]), l[3], l[4]) for l in loc))
print("point", idx, tag, "n", n, "nbraids", len(braids), "nonlocal", nonlocal_, "types", [(l[0], l[3], l[4]) for l in loc])
