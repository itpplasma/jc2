# usage: sage one_curve.sage NAME "p(xi)" "q(xi)"   -> certified complement group, exported to G_NAME.g
import sys, re, time, signal
R.<u,v> = QQ[]; S.<xi> = QQ[]
name, p, q = sys.argv[1], S(sys.argv[2]), S(sys.argv[3])
T.<uu,vv,x> = QQ[]; F = R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0)); C = Curve(F)
J = R.ideal([F, F.derivative(u), F.derivative(v)]); length = J.vector_space_dimension() if J.dimension() == 0 else -1
r, s = p.degree(), q.degree()
print(f"== {name} (r,s)=({r},{s}) deg F={F.degree()} affine singular length={length} (delta_aff={(r-1)*(s-1)//2}; nodes contribute 1, cusps 2)", flush=True)
t0 = time.time(); G = C.fundamental_group(); Gg = G.gap(); print(f"   fundamental_group: {time.time()-t0:.0f}s", flush=True)
def handler(sig, frm): raise TimeoutError("alarm")
signal.signal(signal.SIGALRM, handler); signal.alarm(300)
try:
    abel = True if (G.ngens() == 1 and len(G.relations()) == 0) else bool(Gg.IsAbelian()); signal.alarm(0)
except Exception as e:
    signal.alarm(0); abel = "undecided in 300s"
print(f"   G: {G.ngens()} gens, {len(G.relations())} rels, AbelianInvariants {Gg.AbelianInvariants()}, abelian: {abel}", flush=True)
print("   relations:", [str(rel) for rel in G.relations()][:8], flush=True)
rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in G.relations()]
open(f"G_{name}.g", "w").write(f"F := FreeGroup({G.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
print(f"   exported G_{name}.g", flush=True)
