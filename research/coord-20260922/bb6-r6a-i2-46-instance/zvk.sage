# usage: sage zvk.sage NAME "p(xi)" "q(xi)" -> complement group of the image curve in C^2, exported to G_NAME.g
import sys, re, time
R.<u,v> = QQ[]; S.<xi> = QQ[]
name, p, q = sys.argv[1], S(sys.argv[2]), S(sys.argv[3])
T.<uu,vv,x> = QQ[]; F = R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0)); C = Curve(F)
J = R.ideal([F, F.derivative(u), F.derivative(v)])
print(f"== {name} deg F={F.degree()} affine Tjurina length={J.vector_space_dimension() if J.dimension()==0 else -1}", flush=True)
print("   singular points:", [ (P[u],P[v]) for P in J.radical().variety(QQbar)], flush=True)
t0 = time.time(); G = C.fundamental_group(); Gg = G.gap(); print(f"   fundamental_group: {time.time()-t0:.0f}s", flush=True)
print(f"   G: {G.ngens()} gens, {len(G.relations())} rels, AbelianInvariants {Gg.AbelianInvariants()}", flush=True)
rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in G.relations()]
open(f"G_{name}.g", "w").write(f"F := FreeGroup({G.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
print("   relations:", [str(r) for r in G.relations()], flush=True)
