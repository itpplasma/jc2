# Note 29: fixed-p linear strata. For a fixed p and linear conditions on q (node/tacnode/triple point/cusp/A4/E6 at prescribed
# parameters), L = {q monic deg s satisfying them}. Along q_0 + t m (m in L_0) the punctures over u_0 are r lines
# v = q_0(xi_j) + t m(xi_j), xi_j roots of p - u_0. General position (exact, QQbar) certifies pi_1(Y_L) = Z by Lemma S.
import sys, random
random.seed(int(7))
S.<xi> = QQ[]; K = QQbar
def conds(p, spec):
    # linear functionals on q, each a list of (derivative order, point, coefficient) whose weighted sum must vanish
    C = []
    for kind, pts in spec:
        if kind == "node":   x1, x2 = pts; C.append([(0, x1, 1), (0, x2, -1)])
        if kind == "tacnode":
            x1, x2 = pts; C.append([(0, x1, 1), (0, x2, -1)]); C.append([(1, x1, p.derivative()(x2)), (1, x2, -p.derivative()(x1))])
        if kind == "triple": x1, x2, x3 = pts; C += [[(0, x1, 1), (0, x2, -1)], [(0, x1, 1), (0, x3, -1)]]
        if kind == "cusp":   (x0,) = pts; C.append([(1, x0, 1)])
        if kind == "A4":     (x0,) = pts; d2, d3 = p.derivative(2)(x0), p.derivative(3)(x0); C += [[(1, x0, 1)], [(3, x0, d2), (2, x0, -d3)]]
        if kind == "E6":     (x0,) = pts; C += [[(1, x0, 1)], [(2, x0, 1)]]
    return C
def certify(name, p, s, spec, tries=40):
    r = p.degree(); C = conds(p, spec); n = s   # unknowns y_0..y_{s-1}, q = xi^s + sum y_i xi^i
    def row(func):
        return [sum(c * (xi^i).derivative(k)(x) for k, x, c in func) for i in range(n)], sum(c * (xi^s).derivative(k)(x) for k, x, c in func)
    M = matrix(QQ, [row(f)[0] for f in C]); rhs = vector(QQ, [-row(f)[1] for f in C])
    try:
        y_part = M.solve_right(rhs)
    except ValueError:
        print(f"{name}: stratum empty"); return
    ker = M.right_kernel().basis(); dimL = len(ker)
    for _ in range(tries):
        m = sum((random.randint(-3, 3) * S(list(k)) for k in ker), S(0)); q0 = xi^s + S(list(y_part)) + sum((random.randint(-3, 3) * S(list(k)) for k in ker), S(0))
        u0 = QQ(random.randint(-9, 9)) / random.choice([1, 2, 3])
        if any(p(x) == u0 for _, pts in spec for x in pts): continue
        pu = p - u0
        if not pu.is_squarefree(): continue
        roots = [z for z, _ in pu.roots(K)]; Bv = [K(m(z)) for z in roots]; Av = [K(q0(z)) for z in roots]
        if len(set(Bv)) < r: continue
        if all(matrix(K, [[1,Bv[i],Av[i]],[1,Bv[j],Av[j]],[1,Bv[l],Av[l]]]).det() != 0 for i in range(r) for j in range(i+1,r) for l in range(j+1,r)):
            print(f"{name}: CERTIFIED pi_1(Y_L)=Z. dim L = {dimL}, p={p}, spec={spec}, u0={u0}, m={m}, q0={q0}"); return
    print(f"{name}: no certificate in {tries} tries (dim L = {dimL})")
certify("tacnode35",  xi^3 - 3*xi,              5, [("tacnode", (2, -1))])
certify("triple45",   (xi^2 - 1)*(xi^2 - 4),    5, [("triple", (1, -1, 2))])
certify("E6_45",      xi^4/4 - xi^3/3,          5, [("E6", (0,))])
certify("A4_35",      2*xi^3 + xi^2,            5, [("A4", (0,))])
certify("E6cusp45",   xi^4/4 - xi^3/3,          5, [("E6", (0,)), ("cusp", (1,))])       # note 22 sec 7 degenerate graph dual: expect failure (dim L small)
certify("cusp_node_same_u_34", xi^3 - 3*xi,     4, [("cusp", (1,)), ("node", (1, -2))])  # node at the cusp fibre u = p(1) = p(-2) = -2
certify("two_tacnodes45", (xi^2 - 1)*(xi^2 - 4), 5, [("tacnode", (1, -1)), ("tacnode", (2, -2))])
certify("A4_47",      2*xi^4 + xi^2,            7, [("A4", (0,))])
certify("E6_57",      xi^5/5 - xi^4/4 - xi^3/3 + xi^2/2, 7, [("E6", (0,))])
