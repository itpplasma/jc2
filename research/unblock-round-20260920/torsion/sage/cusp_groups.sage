import re, signal
R.<u,v> = QQ[]; S.<xi> = QQ[]
def implicit(p, q):
    T.<uu,vv,x> = QQ[]; F = (uu - p(x)).resultant(vv - q(x), x); return R(F(u, v, 0))
def export(name, G):
    n = G.ngens()
    rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in G.relations()]
    open(f"G_{name}.g", "w").write(f"F := FreeGroup({n});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
def analyse(name, p, q):
    r, s = p.degree(), q.degree(); F = implicit(p, q); C = Curve(F)
    J = R.ideal([F, F.derivative(u), F.derivative(v)]); length = J.vector_space_dimension() if J.dimension() == 0 else -1
    import time, signal
    print(f"== {name} (r,s)=({r},{s}) affine singular length={length} (delta_aff={(r-1)*(s-1)//2})", flush=True)
    t0 = time.time(); G = C.fundamental_group(); Gg = G.gap(); print(f"   fundamental_group: {time.time()-t0:.1f}s", flush=True)
    def handler(sig, frm): raise TimeoutError("alarm")
    signal.signal(signal.SIGALRM, handler); signal.alarm(120)
    try:
        abel = bool(Gg.IsAbelian()) if not (G.ngens()==1 and len(G.relations())==0) else True
        signal.alarm(0)
    except Exception as e:
        signal.alarm(0); abel = "undecided in 120s"
    print(f"   G: {G.ngens()} gens, {len(G.relations())} rels, AbelianInvariants {Gg.AbelianInvariants()}, abelian: {abel}", flush=True)
    print("   relations:", [str(r) for r in G.relations()][:6], flush=True)
    export(name, G)
# cusp at xi=1 for p = xi^3 - 3xi: need q'(1) = 0.  (3,4): q' = (xi-1)(xi^2+4xi+3) -> q = xi^4/4 + xi^3 - xi^2/2 - 3xi ; scale by 4
analyse("cusp34", xi^3 - 3*xi, xi^4 + 4*xi^3 - 2*xi^2 - 12*xi)
# (3,5): q' = (xi-1)*(xi^3 + a xi^2 + b xi + c) with generic a,b,c -> q
qp = (xi-1)*(xi^3 + 2*xi^2 - xi + 3); q35 = qp.integral()
analyse("cusp35", xi^3 - 3*xi, q35*4)
# also the two explicit nodal curves, exported for the record
export("node34", Curve(implicit(xi^3 - 3*xi, xi^4 + xi^2 + 2*xi)).fundamental_group())
