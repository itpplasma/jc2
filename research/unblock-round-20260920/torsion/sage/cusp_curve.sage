# usage: sage cusp_curve.sage NAME r s c SEED
# Builds xi -> (p, q) of type (r, s) with c prescribed ordinary cusps (p' and q' share c simple roots),
# checks birationality / degree / affine singular length, computes the certified complement group.
import sys, re, time, random
name, r, s, c, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
random.seed(int(seed))
S.<xi> = QQ[]; R.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
pts = random.sample([-2, -1, 0, 1, 2, 3], c); w = prod([xi - t for t in pts], S(1))
def rnd(d):
    while True:
        f = S([random.randint(-3, 3) for _ in range(d)] + [random.choice([1, -1, 2, -2])])
        return f
a, b = rnd(r - 1 - c), rnd(s - 1 - c)
p = (w * a).integral(); q = (w * b).integral(); q += random.randint(-2, 2) * xi^0
F = R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
delta = (r - 1) * (s - 1) // 2
J = R.ideal([F, F.derivative(u), F.derivative(v)]); L = J.vector_space_dimension() if J.dimension() == 0 else -1
ok = (F.degree() == s) and F.is_squarefree() and (L == delta + c)
print(f"== {name} type ({r},{s}) cusps {c} seed {seed} p={p} q={q}", flush=True)
print(f"   deg F={F.degree()} squarefree={F.is_squarefree()} length={L} expected delta+c={delta+c} admissible={ok}", flush=True)
if not ok:
    print("   SKIP (degenerate sample)", flush=True); sys.exit(0)
C = Curve(F); t0 = time.time(); G = C.fundamental_group(); print(f"   fundamental_group: {time.time()-t0:.0f}s", flush=True)
print(f"   simplified: {G.ngens()} gens, {len(G.relations())} rels: {[str(rel) for rel in G.relations()][:4]}", flush=True)
Gf = C.fundamental_group(simplified=False)
rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in Gf.relations()]
open(f"G_{name}_full.g", "w").write(f"F := FreeGroup({Gf.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
open(f"curve_{name}.txt", "w").write(f"p = {p}\nq = {q}\nF = {F}\n")
print(f"   exported G_{name}_full.g ({Gf.ngens()} meridian generators, {len(Gf.relations())} relators); simplified gens {G.ngens()}", flush=True)
