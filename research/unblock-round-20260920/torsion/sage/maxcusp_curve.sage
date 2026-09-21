# usage: sage maxcusp_curve.sage NAME "pprime(xi)" "b(xi)"   (p = int_0 pprime)
# Maximal-cusp member with q' = b p' (q = int_0 p' b): certified complement group (SIROCCO), affine Tjurina length,
# and the note-26 Sigma check (distinct critical values, distinct node u-values). Exports G_NAME_full.g and curve_NAME.txt.
import sys, re, time, signal
S.<xi> = QQ[]; R.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
name, p, b = sys.argv[1], S(sys.argv[2]).integral(), S(sys.argv[3]); q = (p.derivative() * b).integral()
r, s = p.degree(), q.degree(); d = s - r
F = R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
J = R.ideal([F, F.derivative(u), F.derivative(v)]); L = J.vector_space_dimension() if J.dimension() == 0 else -1
nn = (r - 1) * (r + d - 3) // 2; expected = 2 * (r - 1) + nn
print(f"== {name} (r,s)=({r},{s}) d={d} p={p} b={b} b'={b.derivative().factor()}", flush=True)
print(f"   deg F={F.degree()} squarefree={F.is_squarefree()} Tjurina length={L} expected (r-1 cusps + {nn} nodes)={expected} ordinary={L == expected}", flush=True)
cv = set(p(c) for c, m in p.derivative().roots(QQbar)); nodes_u = []
for Q in J.primary_decomposition():
    if Q.vector_space_dimension() == len(Q.variety(QQbar)): nodes_u += [pt[u] for pt in Q.variety(QQbar)]
pts = cv | set(nodes_u); gen = (r - 1) + nn
print(f"   Sigma check: {len(cv)} critical values, {len(set(nodes_u))} node u-values (of {nn}), {len(pts)} distinct of generic {gen}: off Sigma = {len(pts) == gen and len(nodes_u) == nn}", flush=True)
C = Curve(F); t0 = time.time(); G = C.fundamental_group(); Gg = G.gap(); print(f"   fundamental_group: {time.time()-t0:.0f}s", flush=True)
def handler(sig, frm): raise TimeoutError("alarm")
signal.signal(signal.SIGALRM, handler); signal.alarm(600)
try:
    abel = True if (G.ngens() == 1 and len(G.relations()) == 0) else bool(Gg.IsAbelian()); signal.alarm(0)
except Exception as e:
    signal.alarm(0); abel = "undecided in 600s"
print(f"   G: {G.ngens()} gens, {len(G.relations())} rels, AbelianInvariants {Gg.AbelianInvariants()}, abelian: {abel}", flush=True)
Gf = C.fundamental_group(simplified=False)
rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in Gf.relations()]
open(f"G_{name}_full.g", "w").write(f"F := FreeGroup({Gf.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
open(f"curve_{name}.txt", "w").write(f"p = {p}\nq = {q}\nF = {F}\n")
