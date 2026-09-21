# Note 42 addendum: deepest-level stratum L_p = { Pol_{>=1}(Q(p^(1/r))) + c : Q monic deg s } for a FIXED indecomposable p of degree n1 = m' r.
# Test the corrected criterion at a GENERIC fibre (u0 not a critical value): (P) L_0 separates all N = n1 roots, (T) every triple has rank 3 on ev(L).
# Puiseux branch p^(1/r) computed as a Laurent series in 1/xi to enough terms; Pol_{>=1} = polynomial part without constant term.
R.<y> = LaurentSeriesRing(QQ, default_prec=60)   # y = 1/xi
S.<xi> = QQ[]; K = QQbar
def pol_part(ser_in_y, deg_max):
    # ser_in_y is a Laurent series in y = 1/xi; return the polynomial in xi formed by the terms y^(-k), 1 <= k <= deg_max
    return sum(ser_in_y[-k] * xi^k for k in range(1, deg_max + 1))
def deepest_space(p, r, s):
    n1 = p.degree(); mp = n1 // r
    # p as a series in y: p(xi) = sum a_i xi^i = sum a_i y^(-i); p^(1/r) = y^(-mp) * (sum a_i y^(n1 - i))^(1/r)
    inner = sum(QQ(p[i]) * y^(n1 - i) for i in range(n1 + 1))            # = p * y^n1, a power series with constant term 1
    w = y^(-mp) * inner^(QQ(1)/r)
    dirs = [S(1)] + [pol_part(w^j, mp * j) for j in range(1, s)]           # constant and Pol(w^j), j < s  (directions L_0)
    qstar = pol_part(w^s, mp * s)                                          # Q = w^s particular member
    return dirs, qstar
def test(p, r, s, u0s=(QQ(5), QQ(-7)/3, QQ(11)/2)):
    dirs, qstar = deepest_space(p, r, s); n1 = p.degree(); out = []
    for u0 in u0s:
        pu = p - u0
        if not pu.is_squarefree(): continue
        roots = [z for z, _ in pu.roots(K)]
        E0 = matrix(K, [[K(m(z)) for z in roots] for m in dirs]); E = matrix(K, [[K(q(z)) for z in roots] for q in [qstar] + [qstar + m for m in dirs]])
        sep = all(any(E0[a, i] != E0[a, j] for a in range(E0.nrows())) for i in range(n1) for j in range(i+1, n1))
        bad = [(i, j, k) for i in range(n1) for j in range(i+1, n1) for k in range(j+1, n1) if E.matrix_from_columns([i, j, k]).rank() < 3]
        out.append((u0, E0.rank(), E.rank(), sep, len(bad)))
        if sep and not bad: return f"CERTIFICATE at u0={u0}: rank ev(L_0)={E0.rank()}, rank ev(L)={E.rank()}, separated, all triples rank 3"
    return f"no certificate at tried fibres: {out}"
for (n1, n2, p) in [(4, 6, xi^4 + xi), (4, 6, xi^4 + 2*xi^3 - xi), (6, 8, xi^6 + xi^2 - 3*xi), (6, 9, xi^6 + xi^4 - xi), (6, 10, xi^6 - 2*xi^3 + xi), (4, 10, xi^4 + xi), (8, 12, xi^8 + xi^3 - xi)]:
    g = gcd(n1, n2); r, s = n1 // g, n2 // g
    print(f"type ({n1},{n2}) = {g}*({r},{s}), p = {p}: {test(p, r, s)}")
