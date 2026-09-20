# Certified complement groups for polynomial curves on special singularity strata: tacnode (A3), triple point (D4), E6, A4.
import sys, re, time
S.<xi> = QQ[]; R.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
def impl(p, q): return R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
def run(name, p, q):
    F = impl(p, q); J = R.ideal([F, F.derivative(u), F.derivative(v)]); L = J.vector_space_dimension() if J.dimension() == 0 else -1
    C = Curve(F); t0 = time.time(); G = C.fundamental_group()
    print(f"== {name}: p={p} q={q} deg F={F.degree()} sqfree={F.is_squarefree()} sing length={L}; group {G.ngens()} gens {len(G.relations())} rels, AbelianInvariants {G.gap().AbelianInvariants()}, {time.time()-t0:.0f}s", flush=True)
    Gf = C.fundamental_group(simplified=False)
    rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in Gf.relations()]
    open(f"G_{name}_full.g", "w").write(f"F := FreeGroup({Gf.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
w = sys.argv[1]
if w == "tacnode35":     # (3,5): p = xi^3 - 3 xi has p(2) = p(-1) = 2; impose q(2) = q(-1) and parallel tangents q'(2) p'(-1) = q'(-1) p'(2)
    p = xi^3 - 3*xi; c = list(var('c0 c1 c2 c3'))
    qq = xi^5 + c[3]*xi^3 + c[2]*xi^2 + c[1]*xi + c[0]
    eqs = [qq(xi=2) - qq(xi=-1), diff(qq, xi)(xi=2)*p.derivative()(-1) - diff(qq, xi)(xi=-1)*p.derivative()(2)]
    sol = solve(eqs + [c[3] == 1, c[0] == 0], c, solution_dict=True)[0]
    q = S(str(qq.subs(sol)).replace('xi','xi')); run(w, p, S(q))
if w == "triple45":      # (4,5): p = xi^4 - 5 xi^2 + 4 = (xi^2-1)(xi^2-4): p(1)=p(-1)=p(2)=p(-2)=0; impose q(1)=q(-1)=q(2)
    p = xi^4 - 5*xi^2 + 4; c = list(var('c0 c1 c2 c3'))
    qq = xi^5 + c[3]*xi^3 + c[2]*xi^2 + c[1]*xi + c[0]
    sol = solve([qq(xi=1) - qq(xi=-1), qq(xi=1) - qq(xi=2), c[3] == 2, c[0] == 0], c, solution_dict=True)[0]
    run(w, p, S(str(qq.subs(sol))))
if w == "e6_45":         # (4,5): E6 = branch (t^3, t^4): p' has a double root at 0, q' a triple root at 0
    p = ((xi^2)*(xi - 1)).integral(); q = ((xi^3)*(xi + 2)).integral(); run(w, p, q)
if w == "a4_35":         # (3,5): A4 (ramphoid cusp): p' and q' share a root at 0 with matching second-order condition: p=xi^3-3xi^2? use p = xi^2 (xi-3), q with q' = xi^2 (..) so branch (t^2, t^3 + ...): need q'' condition; take q' = xi (xi-1)(xi^2+1) -> branch (t^2, t^2 ...) adjust: use p = xi^3 - 3 xi, q = xi^5 - 5 xi^3 + 7 xi? cusps at +-1 share; instead A4 needs q - q(a) = c (p-p(a))^2 + d (p - p(a))^(5/2): p = xi^2, q = xi^5 + xi^4 (branch (t^2, t^4 + t^5) = A4 at 0)
    run(w, xi^2 + 0*xi, xi^5 + xi^4)
if w == "a4_36":         # (3,6)? gcd 3 not coprime; use (3,7): p = xi^3, q = xi^7 + xi^6 -> branch (t^3, t^6 + t^7): E-type; instead p = xi^2 + xi^3? keep simple A4 sample: p = xi^2 + 2*xi^3, q = xi^4 + xi^5
    run(w, 2*xi^3 + xi^2, xi^5 + xi^4)
if w == "cusp_tacnode35":   # (3,5): cusp at xi=1 (p'(1)=q'(1)=0) and tacnode between 2 and -1 as before
    p = xi^3 - 3*xi; c = list(var('c0 c1 c2 c3'))
    qq = xi^5 + c[3]*xi^3 + c[2]*xi^2 + c[1]*xi + c[0]
    eqs = [qq(xi=2) - qq(xi=-1), diff(qq, xi)(xi=2)*p.derivative()(-1) - diff(qq, xi)(xi=-1)*p.derivative()(2), diff(qq, xi)(xi=1), c[0] == 0]
    sol = solve(eqs, c, solution_dict=True)[0]; run(w, p, S(str(qq.subs(sol))))
if w == "two_tacnodes45":   # (4,5): p = (xi^2-1)(xi^2-4): tacnodes on the pairs (1,-1) and (2,-2)
    p = xi^4 - 5*xi^2 + 4; c = list(var('c0 c1 c2 c3'))
    qq = xi^5 + c[3]*xi^3 + c[2]*xi^2 + c[1]*xi + c[0]
    eqs = [qq(xi=1) - qq(xi=-1), diff(qq, xi)(xi=1)*p.derivative()(-1) - diff(qq, xi)(xi=-1)*p.derivative()(1), qq(xi=2) - qq(xi=-2), diff(qq, xi)(xi=2)*p.derivative()(-2) - diff(qq, xi)(xi=-2)*p.derivative()(2)]
    sols = solve(eqs, c, solution_dict=True)
    if sols: run(w, p, S(str(qq.subs(sols[0]))))
    else: print("== two_tacnodes45: no solution", flush=True)
if w == "e6_cusp45":        # (4,5): E6 at 0 (p' double root, q' triple root) plus a cusp at 1
    p = ((xi^2)*(xi - 1)).integral(); q = ((xi^3)*(xi - 1)).integral(); run(w, p, q)
