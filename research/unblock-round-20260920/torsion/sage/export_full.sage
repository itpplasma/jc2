# usage: sage export_full.sage NAME "p" "q" -> unsimplified presentation (generators = meridians of a generic fibre) to G_NAME_full.g
import sys, re
R.<u,v> = QQ[]; S.<xi> = QQ[]
name, p, q = sys.argv[1], S(sys.argv[2]), S(sys.argv[3])
T.<uu,vv,x> = QQ[]; F = R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0)); C = Curve(F)
G = C.fundamental_group(simplified=False)
rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in G.relations()]
open(f"G_{name}_full.g", "w").write(f"F := FreeGroup({G.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
print(f"{name}: unsimplified {G.ngens()} generators (meridians), {len(G.relations())} relators -> G_{name}_full.g", flush=True)
