# usage: sage one_F.sage NAME "F(u,v)"  -> certified complement group of the affine curve F = 0
import sys, re, time, signal
R.<u,v> = QQ[]
name, F = sys.argv[1], R(sys.argv[2]); C = Curve(F)
J = R.ideal([F, F.derivative(u), F.derivative(v)]); length = J.vector_space_dimension() if J.dimension() == 0 else -1
print(f"== {name} deg F={F.degree()} factors={len(F.factor())} affine singular length={length}", flush=True)
t0 = time.time(); G = C.fundamental_group(); Gg = G.gap(); print(f"   fundamental_group: {time.time()-t0:.0f}s", flush=True)
def handler(sig, frm): raise TimeoutError("alarm")
signal.signal(signal.SIGALRM, handler); signal.alarm(300)
try:
    abel = True if (G.ngens() == 1 and len(G.relations()) == 0) else bool(Gg.IsAbelian()); signal.alarm(0)
except Exception as e:
    signal.alarm(0); abel = "undecided in 300s"
print(f"   G: {G.ngens()} gens, {len(G.relations())} rels, AbelianInvariants {Gg.AbelianInvariants()}, abelian: {abel}", flush=True)
print("   relations:", [str(rel) for rel in G.relations()][:6], flush=True)
Gf = C.fundamental_group(simplified=False)
rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in Gf.relations()]
open(f"G_{name}_full.g", "w").write(f"F := FreeGroup({Gf.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
print(f"   exported G_{name}_full.g ({Gf.ngens()} meridian generators, {len(Gf.relations())} relators)", flush=True)
