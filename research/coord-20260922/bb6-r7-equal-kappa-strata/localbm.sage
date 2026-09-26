# Unsimplified ZvK presentation with LOCAL meridian pairs per critical fibre (generic projection).
# Usage: sage localbm.sage a b c d chg out.g   (D=(t^2+a,t^3+bt^2+ct+d), C={y^2=x^3})
from sage.schemes.curves.zariski_vankampen import braid_monodromy
import sys
R.<x,y> = QQ[]
a,b,c,d = [QQ(v) for v in sys.argv[1:5]]; chg=int(sys.argv[5]); out=sys.argv[6]
fC = y^2 - x^3; fD = (y - b*(x-a) - d)^2 - (x-a)*(x-a+c)^2
if chg == 1: fC,fD = [f.subs({x: x+2*y, y: y-3*x}) for f in (fC,fD)]
if chg == 2: fC,fD = [f.subs({x: x-5*y, y: y+2*x}) for f in (fC,fD)]
braids, strand, _, n = braid_monodromy(fC*fD, arrangement=(fC,fD))
F = FreeGroup(n); X = F.gens(); B = braids[0].parent()
rels=[]; loc=[]
def curve_of(wd):
    ab = [0]*n
    for (i,e) in wd.syllables():
        ab[X.index(i)] += e
    k = [j for j in range(n) if ab[j]!=0]; assert len(k)==1 and ab[k[0]]==1, ab
    return strand[k[0]]
for be in braids:
    for xx in X:
        r = xx^-1*(xx*be)
        if r != F.one(): rels.append(r)
    e = sum(sign(t) for t in be.Tietze())
    tau = B([1])^e
    w = tau.conjugating_braid(be)
    if w is None or w^-1*tau*w != be:
        print("NONLOCAL braid, exp", e); loc.append(None); continue
    y0 = X[0]*w; y1 = X[1]*w
    loc.append((e, y0, y1, curve_of(y0), curve_of(y1)))
print("n", n, "strand->curve", strand, "nbraids", len(braids), "types", [(l[0],l[3],l[4]) if l else None for l in loc])
def gw(wd):
    if wd == F.one(): return "One(F)"
    return "*".join("x%d^%d" % (X.index(i), e) for (i,e) in wd.syllables())
with open(out,"w") as f:
    f.write('F:=FreeGroup(%s);;\n' % ",".join('"x%d"'%i for i in range(n)))
    for i in range(n): f.write("x%d:=F.%d;;\n" % (i,i+1))
    f.write("G:=F/[%s];;\n" % ",".join(gw(r) for r in rels))
    f.write("strandC:=%s;;\n" % [i+1 for i in range(n) if strand[i]==0])
    f.write("strandD:=%s;;\n" % [i+1 for i in range(n) if strand[i]==1])
    f.write("LOC:=[%s];;\n" % ",".join("[%d,%s,%s,%d,%d]" % (l[0],gw(l[1]),gw(l[2]),l[3],l[4]) for l in loc if l))
print("wrote", out)
