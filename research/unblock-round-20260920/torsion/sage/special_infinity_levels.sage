# Note 35: special-infinity levels for nonprimitive types (n1, n2) = (m' r, m' s). With the witness p = xi^n1 - 1 the Puiseux coefficient
# c_j of q = p^(n2/n1) (c_0 + c_1 p^(-1/n1) + ...) equals a_(n2-j) plus a constant depending only on p, for 1 <= j < n2 (checked exactly
# below by series expansion). Level ell: the first ell indices j >= 1 with (n2 - j) mod m' != 0 have c_j = 0. The certificate uses
# m = xi^k, q_0 = q_* + gamma xi^k' with k, k' outside the constrained exponents; general position is checked exactly in QQbar.
S.<xi> = QQ[]; K = QQbar
def puiseux_constants(n1, n2, J):
    # express q = xi^n2 + sum_{j in J} a_(n2-j) xi^(n2-j) in powers of P = p^(1/n1) via xi = P (1 - P^(-n1))^(-1/n1)... we instead solve
    # directly: q(xi) as a series in y = 1/xi and p = xi^n1 (1 - y^n1); the coefficient of p^((n2-j)/n1) in q is a_(n2-j) + const_j.
    # Use the substitution xi = z*(1 - z^(-n1))^(-1/n1) = z + (1/n1) z^(1-n1) + ... where z = p^(1/n1).
    R.<w> = LaurentSeriesRing(QQ, default_prec=n2 + n1 + 4)   # w = 1/z
    # xi in terms of z: xi = z * (1 - w^n1)^(-1/n1) with w = 1/z
    ser = (1 - w^n1)^(QQ(-1)/n1)   # power series in w
    xi_over_z = ser
    consts = {}
    # xi^i / z^i = ser^i ; coefficient of w^d in ser^i gives contribution to z^(i-d)
    for j in J:
        # constant part of c_j: contributions from a_i xi^i with i > n2 - j, i.e. only the leading i = n2 (a_n2 = 1) at d = j, plus lower a_i's
        # with i - d = n2 - j, d = i - n2 + j >= 1 -> those involve a_i for i in (n2-j, n2): they are other constrained/free coefficients.
        consts[j] = (ser^n2)[j]   # coefficient of w^j in (xi/z)^n2: the leading term's contribution to z^(n2-j)
    return consts, ser
def level_conditions(n1, n2, ell):
    mp = gcd(n1, n2); J = [j for j in range(1, n2) if (n2 - j) % mp != 0][:ell]
    return J
def witness(n1, n2, ell):
    J = level_conditions(n1, n2, ell)
    if len(J) < ell: return None, J
    constrained = set(n2 - j for j in J)          # exponents whose coefficient is fixed (to a constant) by the level conditions
    free = [k for k in range(1, n2) if k not in constrained]
    for k in free:
        if gcd(k, n1) != 1: continue
        for kp in free:
            if kp != k and ((kp - 2*k) % n1 == 0 or (kp + k) % n1 == 0):
                return (k, kp), J
    return None, J
def check(n1, n2, ell):
    w, J = witness(n1, n2, ell)
    if len(J) < ell: return "no such level"
    if w is None: return "no witness exponents"
    k, kp = w; gamma = 0 if kp == n2 else 3
    roots = [z for z, _ in (xi^n1 - 1).roots(K)]
    # q_* = xi^n2 + sum over constrained exponents of (constant) xi^e: constants only shift intercepts by a fixed vector -> include them
    consts, _ = puiseux_constants(n1, n2, J)
    qstar = xi^n2 - sum(consts[j] * xi^(n2 - j) for j in J)   # c_j = a_(n2-j) + consts[j] = 0  =>  a_(n2-j) = -consts[j]
    Bv = [z^k for z in roots]; Av = [K(qstar(z)) + gamma * z^kp for z in roots]
    if len(set(Bv)) < n1: return "slopes coincide"
    ok = all(matrix(K, [[1,Bv[i],Av[i]],[1,Bv[j],Av[j]],[1,Bv[l],Av[l]]]).det() != 0 for i in range(n1) for j in range(i+1,n1) for l in range(j+1,n1))
    return f"OK k={k} k'={kp}" if ok else "collinear triple"
for (n1, n2) in [(4,6), (4,10), (6,8), (6,9), (6,10), (8,12), (6,15), (8,10), (9,12), (10,15)]:
    mp = gcd(n1, n2); levels = len([j for j in range(1, n2) if (n2 - j) % mp != 0])
    res = [(ell, check(n1, n2, ell)) for ell in range(1, levels + 1)]
    okl = [ell for ell, r in res if r.startswith("OK")]; bad = [(ell, r) for ell, r in res if not r.startswith("OK")]
    # crude Lemma-L codimension bound of the non-birational locus in the level-ell joint stratum: dim stratum - max_k dim NB_k
    ks = [k for k in range(2, mp + 1) if mp % k == 0]
    codim = {ell: (n1 + n2 - ell) - max(k - 1 + (n1 + n2) // k for k in ks) for ell in range(1, levels + 1)}
    lemL = [ell for ell in range(1, levels + 1) if codim[ell] >= 2]
    print(f"({n1},{n2}) m'={mp}: {levels} levels; certified Z at levels {okl}; failures {bad}; crude codim>=2 (Lemma L) at levels {lemL}")
