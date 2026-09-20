# Certified complement groups of polynomial curves xi -> (p(xi), q(xi)) via Sage/SIROCCO.
import sys, signal
R.<u,v> = QQ[]
S.<xi> = QQ[]
def implicit(p, q):
    T.<uu,vv,x> = QQ[]
    F = (uu - p(x)).resultant(vv - q(x), x)
    return R(F(u, v, 0))
def analyse(name, p, q, tlimit=900):
    r, s = p.degree(), q.degree()
    F = implicit(p, q)
    C = Curve(F)
    # singular scheme length (affine): sum of Tjurina-type lengths; nodes contribute 1 each
    J = R.ideal([F, F.derivative(u), F.derivative(v)])
    length = J.vector_space_dimension() if J.dimension() == 0 else -1
    expected = (r-1)*(s-1)//2
    print(f"== {name} (r,s)=({r},{s}) deg F={F.degree()} affine singular length={length} expected nodes={expected}", flush=True)
    signal.alarm(tlimit)
    try:
        G = C.fundamental_group()
        signal.alarm(0)
    except Exception as e:
        signal.alarm(0); print(f"   fundamental_group failed: {e}", flush=True); return
    Gg = G.gap()
    ab = Gg.AbelianInvariants()
    # abelian test: all commutators of generators trivial (word problem via GAP; bounded by alarm)
    signal.alarm(tlimit)
    try:
        abel = bool(Gg.IsAbelian()) if not (G.ngens() == 1 and len(G.relations()) == 0) else True
        li = [int(Gg.Index(H)) for H in Gg.LowIndexSubgroupsFpGroup(5)]
        signal.alarm(0)
    except Exception as e:
        signal.alarm(0); abel = f"undecided ({e})"; li = None
    print(f"   G: {G.ngens()} gens, {len(G.relations())} rels, AbelianInvariants {ab}, abelian: {abel}, low-index<=5: {li}", flush=True)
    with open(f"G_{name}.g", "w") as f:
        f.write(f"F := FreeGroup({G.ngens()});;\nrels := [ " + ", ".join(str(rel.gap()).replace('x', 'F.').replace('F.', 'F.') for rel in G.relations()) + " ];;\n")
    # simpler robust export: use GAP's own printing of the fp group
    with open(f"G_{name}.gap.txt", "w") as f:
        f.write(str(Gg.FreeGeneratorsOfFpGroup()) + "\n" + str(Gg.RelatorsOfFpGroup()) + "\n")
def handler(sig, frm): raise TimeoutError("alarm")
signal.signal(signal.SIGALRM, handler)
mode = sys.argv[1] if len(sys.argv) > 1 else "controls"
if mode == "controls":
    analyse("node23", xi^2 - 1, xi^3 - xi)          # expect abelian (Z)
    analyse("cusp23", xi^3, xi^2)                    # expect B_3: nonabelian, AbelianInvariants [0]
    analyse("c34", xi^3 - 3*xi, xi^4 + xi^2 + 2*xi)  # today's curve: my pipeline said abelian
    analyse("c35", xi^3 - 3*xi, xi^5 + xi^3 + 2*xi^2 + xi)
else:
    import random
    random.seed(int(20260920))
    for (r, s) in [(3,4), (3,5), (3,7), (4,5), (4,7), (5,6)]:
        for t in range(2):
            for attempt in range(50):
                p = xi^r + sum(random.randint(-3, 3)*xi^k for k in range(1, r))
                q = xi^s + sum(random.randint(-3, 3)*xi^k for k in range(1, s))
                if gcd(p.derivative(), p.derivative().derivative()).degree() > 0: continue
                F = implicit(p, q); J = R.ideal([F, F.derivative(u), F.derivative(v)])
                if J.dimension() != 0 or J.vector_space_dimension() != (r-1)*(s-1)//2: continue
                analyse(f"rand{r}{s}_{t}", p, q); break
