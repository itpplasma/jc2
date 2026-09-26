import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y,t> = QQ[]
cases = {'L4':(t^3-3*t, t^5-7/2*t^4-t^2+11*t),
         'L7':(t^3-3*t, t^5+10*t^4+80*t^2-205*t)}
name = sys.argv[1]
X0,Y0 = cases[name]
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
G = fundamental_group(g, simplified=False)
Gg = G.gap()
ngens = int(Gg.GeneratorsOfGroup().Length())
rels = Gg.RelatorsOfFpGroup()
nrels = int(rels.Length())
relwords = []
for i in range(nrels):
    w = rels[i]
    ext = [int(z) for z in w.ExtRepOfObj()]
    relwords.append(ext)
with open(sys.argv[2], "w") as fh:
    fh.write(f"ngens := {ngens};;\n")
    fh.write("f := FreeGroup(ngens);;\n")
    fh.write("famf := ElementsFamily(FamilyObj(f));;\n")
    fh.write("relext := [\n")
    for ext in relwords:
        fh.write("  " + str(ext) + ",\n")
    fh.write("];;\n")
    fh.write("relators := List(relext, e -> ObjByExtRep(famf, e));;\n")
print("wrote", sys.argv[2], "ngens", ngens, "nrels", nrels)
