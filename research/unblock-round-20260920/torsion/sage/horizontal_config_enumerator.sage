# Note 38: horizontal (fibre-coincidence) configurations for small coprime (r, s): tacnode A_3, A_5 (contact order 3), triple point D_4,
# and mixes with a cusp at a rational critical point. Fixed-p strata; conditions linear in q:
#   node at (x1,x2), p(x1)=p(x2):        q(x1) = q(x2)
#   tacnode:                              + (q'/p')(x1) = (q'/p')(x2)
#   A_5 (contact 3):                      + d/du(q'/p') equal: (q'' p' - q' p'')/p'^3 equal at x1, x2
#   triple point (x1,x2,x3):              q(x1) = q(x2) = q(x3)
#   cusp at a critical point c:           q'(c) = 0
# Reports dim L_0, exact criterion (note 34) and rigidity; for rigid strata builds a member and certifies its group (SIROCCO).
import sys, itertools, re, time, random
S.<xi> = QQ[]; K_ = QQbar
def functional_rows(p, s, conds):
    # conds: list of functionals, each a list of (order, point, coeff) meaning sum coeff * q^(order)(point) = 0
    n = s
    def row(f): return [sum(cf * (xi^k).derivative(i)(x) for i, x, cf in f) for k in range(n)], sum(cf * (xi^s).derivative(i)(x) for i, x, cf in f)
    if not conds: return S(0), [S(list(e)) for e in identity_matrix(QQ, n)]
    M = matrix(QQ, [row(f)[0] for f in conds]); rhs = vector(QQ, [-row(f)[1] for f in conds])
    try: part = M.solve_right(rhs)
    except ValueError: return None
    return S(list(part)), [S(list(k)) for k in M.right_kernel().basis()]
def D(k, x, c=1): return (k, x, c)
def node(x1, x2): return [[D(0, x1), D(0, x2, -1)]]
def tacnode(p, x1, x2):
    d1, d2 = p.derivative()(x1), p.derivative()(x2)
    return node(x1, x2) + [[D(1, x1, 1/d1), D(1, x2, -1/d2)]]
def a5(p, x1, x2):
    pp = p.derivative(); d1, d2 = pp(x1), pp(x2); e1, e2 = pp.derivative()(x1), pp.derivative()(x2)
    # (q'' p' - q' p'')/p'^3 at x1 minus at x2
    return tacnode(p, x1, x2) + [[D(2, x1, 1/d1^2), D(1, x1, -e1/d1^3), D(2, x2, -1/d2^2), D(1, x2, e2/d2^3)]]
def triple(x1, x2, x3): return [[D(0, x1), D(0, x2, -1)], [D(0, x1), D(0, x3, -1)]]
def cusp(c): return [[D(1, c)]]
def criterion(p, s, qstar, ker, u0s=(-7, -2, 1/3, 5, 11, 13/2)):
    r = p.degree()
    for u0 in u0s:
        pu = p - QQ(u0)
        if not pu.is_squarefree(): continue
        roots = [z for z, _ in pu.roots(K_)]
        E = matrix(K_, [[K_(q(z)) for z in roots] for q in [qstar] + [qstar + m for m in ker]])
        E0 = matrix(K_, [[K_(m(z)) for z in roots] for m in ker])   # directions only (separation of pairs)
        sep = all(any(E0[a, i] != E0[a, j] for a in range(E0.nrows())) for i in range(r) for j in range(i+1, r))
        if sep and all(E.matrix_from_columns([i, j, k]).rank() == 3 for i in range(r) for j in range(i+1, r) for k in range(j+1, r)): return True
    return False
def member_group(p, q):
    Rr.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]; F = Rr((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
    J = Rr.ideal([F, F.derivative(u), F.derivative(v)]); L = J.vector_space_dimension() if J.dimension() == 0 else -1
    if not F.is_squarefree() or F.degree() != q.degree(): return f"degenerate member (deg {F.degree()}, squarefree {F.is_squarefree()})"
    C = Curve(F); G = C.fundamental_group(); li = G.gap().LowIndexSubgroupsFpGroup(6) if G.ngens() > 1 else []
    return f"Tjurina {L} local {sorted(Q.vector_space_dimension() for Q in J.primary_decomposition())}; group {G.ngens()} gens {len(G.relations())} rels, idx<=6 classes {len(li) if G.ngens() > 1 else 6}"
random.seed(int(5))
cases = []
# r = 3: p with p(0) = p(1) and rational critical points 2 and 4/9: p = xi^3 - (3/2)(2 + 4/9) xi^2 + 3*(8/9) xi
p3 = xi^3 - QQ(3)/2 * (2 + QQ(4)/9) * xi^2 + 3 * QQ(8)/9 * xi
assert p3(0) == p3(1)
for s in [4, 5, 7]:
    cases += [("(3,%d) tacnode(0,1)" % s, p3, s, tacnode(p3, 0, 1)), ("(3,%d) A5(0,1)" % s, p3, s, a5(p3, 0, 1)),
              ("(3,%d) tacnode(0,1)+cusp(2)" % s, p3, s, tacnode(p3, 0, 1) + cusp(2)), ("(3,%d) tacnode(0,1)+cusp(4/9)" % s, p3, s, tacnode(p3, 0, 1) + cusp(QQ(4)/9)),
              ("(3,%d) A5(0,1)+cusp(2)" % s, p3, s, a5(p3, 0, 1) + cusp(2)), ("(3,%d) tacnode+2 cusps" % s, p3, s, tacnode(p3, 0, 1) + cusp(2) + cusp(QQ(4)/9))]
# r = 4: p with p(0)=p(1)=p(-1) (triple fibre) : p = xi(xi-1)(xi+1)(xi - a) + 0, a = 2
p4 = xi*(xi - 1)*(xi + 1)*(xi - 2)
for s in [5, 7]:
    cases += [("(4,%d) triple(0,1,-1)" % s, p4, s, triple(0, 1, -1)), ("(4,%d) tacnode(0,1)" % s, p4, s, tacnode(p4, 0, 1)), ("(4,%d) A5(0,1)" % s, p4, s, a5(p4, 0, 1)),
              ("(4,%d) two tacnodes (0,1),( -1,2)" % s, p4, s, tacnode(p4, 0, 1) + tacnode(p4, -1, 2)), ("(4,%d) tacnode(0,1)+node(-1,2)" % s, p4, s, tacnode(p4, 0, 1) + node(-1, 2)),
              ("(4,%d) triple(0,1,-1)+node(2, ?)" % s, p4, s, triple(0, 1, -1))]
for name, p, s, conds in cases:
    st = functional_rows(p, s, conds)
    if st is None: print(f"{name}: EMPTY"); continue
    qp, ker = st; qstar = xi^s + qp; cr = criterion(p, s, qstar, ker); rg = (len(ker) == (s - 1) // p.degree() + 1)
    tag = "Z (criterion)" if cr else ("RIGID" if rg else "no certificate, not rigid")
    line = f"{name}: dim L_0={len(ker)} -> {tag}"
    if not cr:
        q = qstar + sum((random.randint(-3, 3) * m for m in ker), S(0)); line += " | member: " + member_group(p, q)
    print(line, flush=True)
