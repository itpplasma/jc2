# Note 29 section 5: strata that are affine-linear in (p, q) JOINTLY once the singular parameters and derivative ratios are fixed.
# Lambda = {(p, q) monic of degrees (r, s) : linear conditions on p, linear conditions on q}. Universal space
# Y = {(p, q, u, v) in Lambda x C^2 : Res(p - u, q - v) != 0}. Slice: fix (p_0, u_0) in Lambda_p x C, move q_0 + t m with m in L_0^q:
# r lines v = q_0(xi_j) + t m(xi_j) at the roots xi_j of p_0 - u_0. General position (exact, QQbar) => pi_1(Y) = Z (Lemma S, Hattori),
# and with Lemma L (generic direction) every member of Lambda with exactly the prescribed singularities plus nodes has group Z.
import random
random.seed(int(11))
S.<xi> = QQ[]; K = QQbar
def solve_space(deg, funcs):
    # affine space of monic polynomials of degree deg satisfying the functionals; returns (particular, kernel basis) or None
    n = deg
    def row(func):
        return [sum(c * (xi^i).derivative(k)(x) for k, x, c in func) for i in range(n)], sum(c * (xi^deg).derivative(k)(x) for k, x, c in func)
    if not funcs: return S(0), [S(list(e)) for e in identity_matrix(QQ, n)]
    M = matrix(QQ, [row(f)[0] for f in funcs]); rhs = vector(QQ, [-row(f)[1] for f in funcs])
    try: part = M.solve_right(rhs)
    except ValueError: return None
    return S(list(part)), [S(list(k)) for k in M.right_kernel().basis()]
def certify(name, r, s, pconds, qconds, avoid, tries=60):
    P = solve_space(r, pconds); Q = solve_space(s, qconds)
    if P is None or Q is None: print(f"{name}: stratum empty"); return
    pp, pk = P; qp, qk = Q
    for _ in range(tries):
        p0 = xi^r + pp + sum((random.randint(-3, 3) * k for k in pk), S(0))
        m = sum((random.randint(-3, 3) * k for k in qk), S(0)); q0 = xi^s + qp + sum((random.randint(-3, 3) * k for k in qk), S(0))
        u0 = QQ(random.randint(-9, 9)) / random.choice([1, 2, 3])
        if any(p0(x) == u0 for x in avoid): continue
        pu = p0 - u0
        if not pu.is_squarefree(): continue
        roots = [z for z, _ in pu.roots(K)]; Bv = [K(m(z)) for z in roots]; Av = [K(q0(z)) for z in roots]
        if len(set(Bv)) < r: continue
        if all(matrix(K, [[1,Bv[i],Av[i]],[1,Bv[j],Av[j]],[1,Bv[l],Av[l]]]).det() != 0 for i in range(r) for j in range(i+1,r) for l in range(j+1,r)):
            print(f"{name}: CERTIFIED pi_1(Y_Lambda)=Z. dim Lambda_p={len(pk)}, dim Lambda_q={len(qk)}; p0={p0}, u0={u0}, m={m}, q0={q0}"); return
    print(f"{name}: no certificate in {tries} tries (dim Lambda_p={len(pk)}, dim Lambda_q={len(qk)})")
D = lambda k, x, c=1: (k, x, c)
if __name__ == "__main__":
    # E6 at 0 (no moduli): p'(0)=p''(0)=0, q'(0)=q''(0)=0
    for (r, s) in [(4,5), (5,7), (4,7), (5,8), (6,7), (7,8), (5,9)]:
        certify(f"E6_joint_{r}{s}", r, s, [[D(1,0)], [D(2,0)]], [[D(1,0)], [D(2,0)]], [0])
    # A4 at 0 with ratio mu = p'''(0)/p''(0): p'(0)=0, p'''(0) - mu p''(0) = 0; same for q
    for (r, s, mu) in [(3,5,0), (3,5,1), (3,5,-2), (4,7,0), (4,7,3), (5,6,1)]:
        certify(f"A4_joint_{r}{s}_mu{mu}", r, s, [[D(1,0)], [D(3,0), D(2,0,-mu)]], [[D(1,0)], [D(3,0), D(2,0,-mu)]], [0])
    # tacnode at the pair (0,1) with ratio lam = p'(0)/p'(1): p(0)=p(1), p'(0)-lam p'(1)=0; same for q
    for (r, s, lam) in [(3,5,2), (3,5,-1), (3,5,1), (4,5,2), (4,7,-3), (5,7,2)]:
        certify(f"tacnode_joint_{r}{s}_lam{lam}", r, s, [[D(0,0), D(0,1,-1)], [D(1,0), D(1,1,-lam)]], [[D(0,0), D(0,1,-1)], [D(1,0), D(1,1,-lam)]], [0, 1])
    # ordinary triple point at (0, 1, x3)
    for (r, s, x3) in [(4,5,2), (4,5,-1), (4,7,3), (5,7,2), (5,6,-2)]:
        certify(f"triple_joint_{r}{s}_x{x3}", r, s, [[D(0,0), D(0,1,-1)], [D(0,0), D(0,x3,-1)]], [[D(0,0), D(0,1,-1)], [D(0,0), D(0,x3,-1)]], [0, 1, x3])
    # degenerate controls: E6 at 0 plus a cusp at 1 (graph-dual degeneration, expect failure); cusp at 1 with a node onto it from 0 on (3,4)
    certify("E6cusp_joint_45", 4, 5, [[D(1,0)], [D(2,0)], [D(1,1)]], [[D(1,0)], [D(2,0)], [D(1,1)]], [0, 1])
    certify("E6cusp_joint_57", 5, 7, [[D(1,0)], [D(2,0)], [D(1,1)]], [[D(1,0)], [D(2,0)], [D(1,1)]], [0, 1])
    certify("cuspD5_joint_34", 3, 4, [[D(1,1)], [D(0,1), D(0,0,-1)]], [[D(1,1)], [D(0,1), D(0,0,-1)]], [0, 1])
    certify("two_cusps_joint_35", 3, 5, [[D(1,0)], [D(1,1)]], [[D(1,0)], [D(1,1)]], [0, 1])   # maximal cusp cell (3,5) in the fixed-position form
    certify("graphdual_joint_34", 3, 4, [[D(1,0)], [D(1,1)]], [[D(1,0)], [D(1,1)]], [0, 1])   # graph-dual cell, expect failure
