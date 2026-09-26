# pi_1 of C^2 minus (C u D), C = {y^2=x^3}, D = (t^2+a, t^3+b t^2+c t+d): both type (2,3), EQUAL kappa.
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
import sys, time
R.<x,y> = QQ[]
a,b,c,d = [QQ(v) for v in sys.argv[1:5]]
chg = int(sys.argv[5]); pz = sys.argv[6] == "1"
fC = y^2 - x^3
fD = (y - b*(x-a) - d)^2 - (x-a)*(x-a+c)^2
T.<t> = QQ[]
h = fC(t^2+a, t^3+b*t^2+c*t+d)
print("params a,b,c,d =", a,b,c,d, "chg", chg, "puiseux", pz)
print("h(t) =", h, " deg", h.degree(), " squarefree", h.is_squarefree())
fl = [fC, fD]
if chg == 1: fl = [f.subs({x: x+2*y, y: y-3*x}) for f in fl]
if chg == 2: fl = [f.subs({x: x-5*y, y: y+2*x}) for f in fl]
t0 = time.time()
G, dic = fundamental_group_arrangement(fl, puiseux=pz)
G = G.simplified()
print("time %.1f" % (time.time()-t0), "ngens", G.ngens(), "nrels", len(G.relations()))
print("abelian", G.abelian_invariants())
print("rels", [str(r) for r in G.relations()])
print("dic", {k: [str(w) for w in v] for k, v in dic.items()})
# write GAP file
fn = "g_%s_%s_%s_%s_c%d_p%d.g" % (a,b,c,d,chg,int(pz))
fn = fn.replace("/","o").replace("-","m")
gens = [str(g) for g in G.gens()]
with open(fn, "w") as f:
    f.write("F:=FreeGroup(%s);;\n" % ",".join('"%s"' % s for s in gens))
    for i, s in enumerate(gens): f.write("%s:=F.%d;;\n" % (s, i+1))
    f.write("G:=F/[%s];;\n" % ",".join(str(r) for r in G.relations()))
    f.write("mC:=[%s];; mD:=[%s];;\n" % (",".join(str(w) for w in dic[0]), ",".join(str(w) for w in dic[1])))
print("wrote", fn)
