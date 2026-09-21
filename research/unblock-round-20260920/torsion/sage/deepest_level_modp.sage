# Deepest-level generic-fibre certificate over a finite field (sufficient: nonvanishing mod ell implies nonvanishing over Qbar).
# For fixed p (degree n1 = m' r) and the deepest level L_p = {Pol_{>=1}(Q(p^(1/r))) + c}: choose u0 and a prime ell with p - u0 split
# and squarefree mod ell; check (P) all roots separated by L_0 and (T) every triple of ev(L) has rank 3, over GF(ell).
R.<y> = LaurentSeriesRing(QQ, default_prec=80); S.<xi> = QQ[]
def pol_part(ser, dmax): return sum(ser[-k] * xi^k for k in range(1, dmax + 1))
def deepest_space(p, r, s):
    n1 = p.degree(); mp = n1 // r; inner = sum(QQ(p[i]) * y^(n1 - i) for i in range(n1 + 1)); w = y^(-mp) * inner^(QQ(1)/r)
    return [S(1)] + [pol_part(w^j, mp * j) for j in range(1, s)], pol_part(w^s, mp * s)
def certify(p, r, s, u0=QQ(5)):
    dirs, qstar = deepest_space(p, r, s); n1 = p.degree(); polys = [qstar] + [qstar + m for m in dirs]
    den = lcm([lcm([QQ(c).denominator() for c in f.list()]) for f in polys + [p]])
    ell = next_prime(10^7)
    for _ in range(4000):
        F = GF(ell); Rp = PolynomialRing(F, 'x'); x = Rp.gen()
        if den % ell != 0:
            pu = Rp([F(c) for c in (p - u0).list()]); rts = pu.roots(multiplicities=False)
            if len(rts) == n1:
                E0 = matrix(F, [[Rp([F(c) for c in m.list()])(z) for z in rts] for m in dirs]); E = matrix(F, [[Rp([F(c) for c in q.list()])(z) for z in rts] for q in polys])
                sep = all(any(E0[a, i] != E0[a, j] for a in range(E0.nrows())) for i in range(n1) for j in range(i+1, n1))
                bad = sum(1 for i in range(n1) for j in range(i+1, n1) for k in range(j+1, n1) if E.matrix_from_columns([i, j, k]).rank() < 3)
                return f"ell={ell}: rank ev(L_0)={E0.rank()}, rank ev(L)={E.rank()}, separated={sep}, deficient triples={bad} -> {'CERTIFICATE' if sep and bad == 0 else 'no certificate at this fibre'}"
        ell = next_prime(ell)
    return "no split prime found"
cases = [(4,6, xi^4 + xi), (4,6, xi^4 + 2*xi^3 - xi), (4,6, xi^4 + 3*xi^2 + xi), (6,8, xi^6 + xi^2 - 3*xi), (6,9, xi^6 + xi^4 - xi), (6,9, xi^6 + xi^5 + 2*xi^2 - xi),
         (6,10, xi^6 - 2*xi^3 + xi), (4,10, xi^4 + xi), (8,12, xi^8 + xi^3 - xi), (8,10, xi^8 + xi^5 + xi), (6,15, xi^6 + xi^4 - xi), (9,12, xi^9 + xi^2 - xi), (10,15, xi^10 + xi^3 + xi)]
for (n1, n2, p) in cases:
    g = gcd(n1, n2); r, s = n1 // g, n2 // g
    print(f"({n1},{n2}) = {g}*({r},{s}), p = {p}: {certify(p, r, s)}", flush=True)
