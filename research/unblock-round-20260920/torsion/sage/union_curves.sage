import sys, re, time
R.<u,v> = QQ[]; S.<xi> = QQ[]; T.<uu,vv,x> = QQ[]
def impl(p, q): return R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
def run(name, F):
    J = R.ideal([F, F.derivative(u), F.derivative(v)]); L = J.vector_space_dimension() if J.dimension() == 0 else -1
    C = Curve(F); t0 = time.time(); G = C.fundamental_group()
    print(f"== {name}: deg {F.degree()}, factors {len(F.factor())}, sing length {L}, group: {G.ngens()} gens {len(G.relations())} rels, AbelianInvariants {G.gap().AbelianInvariants()}, {time.time()-t0:.0f}s", flush=True)
    Gf = C.fundamental_group(simplified=False)
    rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in Gf.relations()]
    open(f"G_{name}_full.g", "w").write(f"F := FreeGroup({Gf.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
p34 = xi^3 - 3*xi; q34 = xi^4 + 4*xi^3 - 2*xi^2 - 12*xi          # dual-of-graph (3,4), group B_4
D34 = impl(p34, q34)
which = sys.argv[1]
if which == "dual34_plus_cubic":      run(which, D34 * impl(xi^2 - 1, xi^3 - xi + 1))
if which == "dual34_plus_cubic2":     run(which, D34 * impl(xi^2 + 2*xi, xi^3 + xi^2 - 2))
if which == "two_dual34":             run(which, D34 * impl(xi^3 - 3*xi + 1, xi^4 + 4*xi^3 - 2*xi^2 - 12*xi + 3))
if which == "dual34_plus_line":       run(which, D34 * (v - 2*u - 1))
if which == "mp2_c3_46":              run(which, impl(((xi-1)*(xi+1)*xi*(xi-2)).integral(), ((xi-1)*(xi+1)*xi*(xi^2+xi+1)).integral()))   # (4,6) with 3 cusps (q' = quadratic * p')
if which == "mp2_c5_68":              run(which, impl(((xi-1)*(xi+1)*xi*(xi-2)*(xi+2)*(xi-3)).integral(), ((xi-1)*(xi+1)*xi*(xi-2)*(xi+2)*(xi^2+1)).integral()))  # (6,8) with 5 cusps
if which == "dual_deg5_triple":       # dual of graph y = P(x), deg 5, with a tritangent line: P - (ax+b) = (x-1)^2 (x+1)^2 (x-3) is impossible (odd degree); use deg 6: (x^2-1)^2 (x-2)^2
    P1 = (x^2 - 1)^2 * (x - 2)^2; P1 = S(str(P1).replace('x', 'xi')); p = P1.derivative(); q = xi * p - P1; run(which, impl(p, q))
if which == "dual_deg6_generic":
    P1 = xi^6 + xi^4 - 3*xi^3 + xi; p = P1.derivative(); q = xi * p - P1; run(which, impl(p, q))
if which == "dual34_plus_nodal34":  run(which, D34 * impl(xi^3 - 3*xi + 1, xi^4 + 2*xi^2 - xi))        # (3,4) dual-of-graph + nodal (3,4) curve, both through O
if which == "dual34_plus_nodal34b": run(which, D34 * impl(xi^3 + xi, xi^4 - 2*xi^3 + 3*xi))
if which == "three_dual34":         run(which, D34 * impl(xi^3 - 3*xi + 1, xi^4 + 4*xi^3 - 2*xi^2 - 12*xi + 3) * impl(xi^3 - 3*xi - 2, xi^4 + 4*xi^3 - 2*xi^2 - 12*xi - 5))
if which == "two_dual45":  # two (4,5) dual-of-graph curves through O: P1 = x^5 - 5x^3 + ..., P2 = another quintic; duals via p = P', q = xi p - P
    P1 = xi^5 - 5*xi^3 + 2*xi^2 + 3*xi; P2 = xi^5 + xi^4 - 6*xi^3 - xi^2 + 2*xi
    p1 = P1.derivative(); q1 = xi*p1 - P1; p2 = P2.derivative(); q2 = xi*p2 - P2
    run(which, impl(p1, q1) * impl(p2, q2))
if which == "dual34_vtranslate":   run(which, D34 * impl(p34, q34 + 5))   # a (3,4) dual-of-graph and its vertical translate v -> v + 5: 8 transverse mutual nodes (C/93 class); v -> v + 3 instead gives a triple point (vtrans_sing.sage)
if which == "dual34_vtranslate_triple": run(which, D34 * impl(p34, q34 + 3))   # non-generic translate: the translate's node lies on the first curve (ordinary triple point, total length 19)
if which == "dual34_vtranslate2":  run(which, D34 * impl(p34, q34 + 5) * impl(p34, q34 - 7))   # three vertical translates
if which == "two_dual34_generic":  # two (3,4) graph duals with deg(P_1 - P_2) = 3: the maximal 8 + 3 = 11 finite mutual intersections (note 32)
    P1 = xi^4/4 - 3*xi^2/2; P2 = xi^4/4 + xi^3 - xi
    run(which, impl(P1.derivative(), xi*P1.derivative() - P1) * impl(P2.derivative(), xi*P2.derivative() - P2))
if which == "two_dual34_k1":  # deg(P_1 - P_2) = 1: 8 + 1 = 9 finite mutual intersections (note 32 section 6, stratum T_1)
    P1 = xi^4/4 - 3*xi^2/2; P2 = P1 + 2*xi + 1
    run(which, impl(P1.derivative(), xi*P1.derivative() - P1) * impl(P2.derivative(), xi*P2.derivative() - P2))
if which == "two_dual34_k2":  # deg(P_1 - P_2) = 2: 8 + 2 = 10 finite mutual intersections (stratum T_2)
    P1 = xi^4/4 - 3*xi^2/2; P2 = P1 + 3*xi^2 + xi - 2
    run(which, impl(P1.derivative(), xi*P1.derivative() - P1) * impl(P2.derivative(), xi*P2.derivative() - P2))
