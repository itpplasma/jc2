# Note 34: the general-position criterion for a fixed-p stratum L (affine space of q's, direction space L_0 containing constants).
# For u_0 with p - u_0 squarefree and roots xi_j: ev(L_0) := { (m(xi_j))_j } subset C^r. A general-position slice exists iff for some u_0
# (a) L_0 separates the roots pairwise and (b) dim ev(L_0) >= 3. dim ev(L_0) = dim L_0 - dim(L_0 cap (p - u_0) C[xi]).
# We test the criterion on the known strata: graph duals (nonabelian, expect fail), E6+cusp (4,5) (fail), D5 (3,4), and certified Z strata (pass).
S.<xi> = QQ[]; K = QQbar
def conds_space(s, funcs):
    # affine space of monic degree-s q satisfying linear functionals (list of (k, x, c) with sum c q^(k)(x) = 0); returns (q_part, kernel basis)
    n = s
    def row(f): return [sum(c * (xi^i).derivative(k)(x) for k, x, c in f) for i in range(n)], sum(c * (xi^s).derivative(k)(x) for k, x, c in f)
    if not funcs: return S(0), [S(list(e)) for e in identity_matrix(QQ, n)]
    M = matrix(QQ, [row(f)[0] for f in funcs]); rhs = vector(QQ, [-row(f)[1] for f in funcs])
    return S(list(M.solve_right(rhs))), [S(list(k)) for k in M.right_kernel().basis()]
def criterion(name, p, s, funcs, u0s=(-7, -2, 1/3, 5, 11)):
    # exact criterion (note 34): a general-position line slice exists over u_0 iff for every triple of roots xi_i, xi_j, xi_k of p - u_0
    # the vectors (q(xi_i), q(xi_j), q(xi_k)), q in L, span C^3. L = q_* + L_0 (monic q with the conditions).
    qp, ker = conds_space(s, funcs); r = p.degree(); qstar = xi^s + qp; verdict = []
    for u0 in u0s:
        pu = p - QQ(u0)
        if not pu.is_squarefree(): continue
        roots = [z for z, _ in pu.roots(K)]
        E = matrix(K, [[K(q(z)) for z in roots] for q in [qstar] + [qstar + m for m in ker]])   # rows span ev(L) linearly (as vectors)
        E0 = matrix(K, [[K(m(z)) for z in roots] for m in ker]); unsep = [(i, j) for i in range(r) for j in range(i+1, r) if all(E0[a, i] == E0[a, j] for a in range(E0.nrows()))]
        bad = [(i, j, k) for i in range(r) for j in range(i+1, r) for k in range(j+1, r) if E.matrix_from_columns([i, j, k]).rank() < 3] + [(i, j, -1) for i, j in unsep]
        verdict.append((u0, len(bad)))
        if not bad: break
    ok = any(b == 0 for _, b in verdict)
    print(f"{name}: dim L_0 = {len(ker)}; deficient triples per u_0 tried {verdict} -> {'certificate exists (Z)' if ok else 'no line-slice certificate at these u_0'}")
D = lambda k, x, c=1: (k, x, c)
# graph duals (3,4): fixed p = xi^3 - 3xi, cusps at the roots +-1 of p': q'(1) = q'(-1) = 0
criterion("graph dual (3,4)", xi^3 - 3*xi, 4, [[D(1,1)], [D(1,-1)]])
criterion("graph dual (4,5)", xi^4 - 2*xi^2 + xi, 5, [[D(1,x)] for x, _ in (xi^4 - 2*xi^2 + xi).derivative().roots(QQ)] if len((xi^4 - 2*xi^2 + xi).derivative().roots(QQ)) == 3 else [[D(1,0)]])
criterion("E6 + cusp (4,5)", xi^4/4 - xi^3/3, 5, [[D(1,0)], [D(2,0)], [D(1,1)]])
criterion("D5 cusp+node (3,4)", xi^3 - 3*xi, 4, [[D(1,1)], [D(0,1), D(0,-2,-1)]])
criterion("E6 (4,5)", xi^4/4 - xi^3/3, 5, [[D(1,0)], [D(2,0)]])
criterion("two cusps (3,5) maximal", xi^3 - 3*xi, 5, [[D(1,1)], [D(1,-1)]])
# criterion("tacnode (3,5)", xi^3 - 3*xi, 5, [[D(0,2), D(0,-1,-1)], [D(1,2), D(1,-1, -(xi^3-3*xi).derivative()(2)/(xi^3-3*xi).derivative()(-1))]])
criterion("A4 (3,5)", 2*xi^3 + xi^2, 5, [[D(1,0)], [D(3,0,2), D(2,0,-12)]])
# criterion("(t^3,t^5) stratum: p = xi^3, q'(0)=q''(0)=0? no: the common-power stratum q in C[xi^3]+...", xi^3, 5, [[D(1,0)], [D(2,0)], [D(4,0)]])
criterion("nodal generic (3,4), no conditions", xi^3 - 3*xi, 4, [])
