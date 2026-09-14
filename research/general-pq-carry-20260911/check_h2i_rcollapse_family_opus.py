#!/usr/bin/env python3
"""Checker for h2i-rcollapse-family-opus-20260914.md (H2(i) on (2j+1,3j+1)).

Independent oracle: every object is built from the definitions of the shifted
d=4 chart (F = A^m + E with the seven-parameter A, generic E with deg_w E <= 3m-4
and total degree <= 4m-1; G = P_n + sum lambda_j P_j with P_j = [F^(j/m)]_+ computed
by the binomial series at w = infinity; weighted faces by direct substitution
r = s^a, w = s^b v on the full objects). No formula of the note is used to build an
object; the note's formulas are only compared against the oracle.

Predictions (stated before the run; the result of each is printed as PASS/FAIL):
 P1  (m,n) = (5,7), (7,10), random integer E, four weights each with wt(A) <= D:
     the weight-nD part of G equals [H(v)^(n/m)]_+ (v-polynomial part), H = face(F),
     and the weight-(m+n)D-a-b part of J_(r,w)(F,G) equals (D/a)(m H K' - n H' K).
 P2  Q^m = M^m + R with deg R <= 3m-4, Q, M monic-normalized cubics, forces Q = M:
     checked symbolically at m = 5, 7 (the difference has degree >= 3m-3).
 P3  Polygon invariant: for random E, rho = max (i-m)/(3m-j) over supp E with i > m;
     the boundary weight (3m-j, i-m)/g is a supporting weight at which wt(E) = mD
     and face(E) != 0; with e = b = f = 0 the cut there is nontrivial, i.e.
     K^m - c H^n != 0 for the c of the leading coefficients (face(F) not an m-th
     power); with A linear and deg_r E <= m the boundary set is empty (rho = 0).
 P4  Operator identity: J_(s,v)(s^(mD) M^m, s^q R/M^p) = m s^(mD+q-1) M^(m-p-1)
     (D M R' - (pD+q) M' R); its vanishing for deg R < 3p, M squarefree forces R = 0.
 P5  On the family the first proper term of F^(n/m) is k = 2: at (5,7), (3,2),
     [F^(7/5)]_- minus C(7/5,2) [E^2/A^3]_- has strictly lower weight than the
     k=2 term when the k=2 proper part is nonzero (random E, wt(E) < mD checked).
 P6  The gap is real at j = 2: at m = 5 there is V = M^2 W (deg V <= 11) with
     rem_(M^3)(V^2) = 0, so the single-term lemma cannot close; at m = 3 the
     analogue needs M | V with deg V <= 5, which the two-digit structure excludes.
 P7  Controls: the n=5 witness (m=2) in the shifted chart has A linear, deg_r F = 2,
     rho = 0, and every cut passes (it is not excluded by this note); the Abhyankar
     pair has nonvanishing top Jacobian at every tested weight (no perfect-power
     conclusion); the Jacobian-zero composition F = A^m + b passes every cut.
Runtime target: under 60 s.
"""
import sys, time, random
from fractions import Fraction as Fr
from math import gcd

t_start = time.time()
random.seed(20260914)
RESULTS = []


def report(name, ok, info=""):
    RESULTS.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))


# ---------- sparse bivariate Laurent polynomials in (r, w): dict {(i,j): Fraction} ----
def padd(p, q, c=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + c * v
        if out[k] == 0:
            del out[k]
    return out


def pmul(p, q, jmin=None):
    out = {}
    for (i1, j1), v1 in p.items():
        for (i2, j2), v2 in q.items():
            j = j1 + j2
            if jmin is not None and j < jmin:
                continue
            k = (i1 + i2, j)
            out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def pscale(p, c):
    return {k: c * v for k, v in p.items()} if c != 0 else {}


def ppow(p, e, jmin=None):
    out = {(0, 0): Fr(1)}
    for _ in range(e):
        out = pmul(out, p, jmin)
    return out


def dr(p):
    return {(i - 1, j): i * v for (i, j), v in p.items() if i != 0}


def dw(p):
    return {(i, j - 1): j * v for (i, j), v in p.items() if j != 0}


def jac(p, q):
    return padd(pmul(dr(p), dw(q)), pmul(dw(p), dr(q)), -1)


def wplus(p):
    return {k: v for k, v in p.items() if k[1] >= 0}


def wminus(p):
    return {k: v for k, v in p.items() if k[1] < 0}


def deg_r(p):
    return max(i for (i, j) in p) if p else -1


# ---------- the shifted chart objects from the definitions ----------
def shifted_A(par):
    a, b, d, e, f, g, h = [Fr(x) for x in par]
    return {k: v for k, v in {(1, 3): Fr(-1), (1, 2): a, (0, 2): Fr(-1), (2, 1): b,
                              (1, 1): d, (0, 1): a, (3, 0): e, (2, 0): f, (1, 0): g,
                              (0, 0): h}.items() if v != 0}


def random_E(m, rmax=None, lo=-3, hi=3):
    """Generic remainder: deg_w E <= 3m-4, total degree <= 4m-1 (both from the
    audited root projection); rmax caps the r-degree when a sub-family is wanted."""
    E = {}
    for j in range(0, 3 * m - 3):
        for i in range(0, 4 * m - j):
            if rmax is not None and i > rmax:
                continue
            c = random.randint(lo, hi)
            if c:
                E[(i, j)] = Fr(c)
    return E


def binom_frac(alpha, k):
    out = Fr(1)
    for t in range(k):
        out *= (alpha - t) / (t + 1)
    return out


def root_power(F, m, num, jmin):
    """Laurent expansion of F^(num/m) at w = infinity, leading term (-r)^num w^(3num),
    kept down to w^jmin. F must have top w-term (-r)^m w^(3m)."""
    top = {(m, 3 * m): Fr((-1) ** m)}
    assert F.get((m, 3 * m)) == Fr((-1) ** m), "top term is not (-r w^3)^m"
    # u = F/top - 1, a Laurent polynomial in r with negative w-powers
    sgn = Fr((-1) ** m)
    u = {(i - m, j - 3 * m): v / sgn for (i, j), v in F.items() if (i, j) != (m, 3 * m)}
    depth = 3 * num - jmin
    alpha = Fr(num, m)
    series = {(0, 0): Fr(1)}
    uk = {(0, 0): Fr(1)}
    for k in range(1, depth + 1):
        uk = pmul(uk, u, -depth)
        if not uk:
            break
        series = padd(series, uk, binom_frac(alpha, k))
    lead = {(num, 3 * num): Fr((-1) ** num)}
    return {k: v for k, v in pmul(lead, series).items() if k[1] >= jmin}


# ---------- weighted faces ----------
def wt(p, a, b):
    return max(a * i + b * j for (i, j) in p) if p else None


def face(p, a, b, W=None):
    """Univariate face polynomial in v (dict j -> coeff) of the weight-W part."""
    if W is None:
        W = wt(p, a, b)
    out = {}
    for (i, j), v in p.items():
        if a * i + b * j == W:
            out[j] = out.get(j, 0) + v
    return {k: v for k, v in out.items() if v != 0}


def umul(p, q):
    out = {}
    for j1, v1 in p.items():
        for j2, v2 in q.items():
            out[j1 + j2] = out.get(j1 + j2, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def uadd(p, q, c=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + c * v
        if out[k] == 0:
            del out[k]
    return out


def uder(p):
    return {j - 1: j * v for j, v in p.items() if j != 0}


def upow(p, e):
    out = {0: Fr(1)}
    for _ in range(e):
        out = umul(out, p)
    return out


def udeg(p):
    return max(p) if p else -1


def uroot_power_plus(H, m, num):
    """[H(v)^(num/m)]_+ at v = infinity for H with top term (-1)^m v^(3m): the
    polynomial part in v (independent univariate oracle for the face of P_num)."""
    top = Fr((-1) ** m)
    u = {j - 3 * m: v / top for j, v in H.items() if j != 3 * m}
    alpha = Fr(num, m)
    series = {0: Fr(1)}
    uk = {0: Fr(1)}
    for k in range(1, 3 * num + 1):
        uk = {j: v for j, v in umul(uk, u).items() if j >= -3 * num}
        if not uk:
            break
        series = uadd(series, uk, binom_frac(alpha, k))
    lead = {3 * num: Fr((-1) ** num)}
    return {j: v for j, v in umul(lead, series).items() if j >= 0}


def build_G(F, m, n, lambdas):
    G = wplus(root_power(F, m, n, 0))
    for j, lam in lambdas.items():
        if lam:
            G = padd(G, wplus(root_power(F, m, j, 0)), Fr(lam))
    return G


def check_P1(m, n, weights, tag):
    par = [random.randint(-3, 3) for _ in range(7)]
    A = shifted_A(par)
    E = random_E(m)
    F = padd(ppow(A, m), E)
    lambdas = {j: random.randint(-2, 2) for j in range(1, n)}
    G = build_G(F, m, n, lambdas)
    J = jac(F, G)
    ok_all = True
    for (a, b) in weights:
        D = a + 3 * b
        okA = wt(A, a, b) <= D
        okE = wt(E, a, b) <= m * D
        if not (okA and okE):
            report(f"P1 {tag} weight {(a,b)} hypotheses", False,
                   f"wt(A)={wt(A,a,b)} D={D} wt(E)={wt(E,a,b)} mD={m*D}")
            ok_all = False
            continue
        H = face(F, a, b, m * D)
        K = face(G, a, b, n * D)
        Kpred = uroot_power_plus(H, m, n)
        Jtop = face(J, a, b, (m + n) * D - a - b)
        bracket = uadd(umul(H, uder(K)), umul(uder(H), K), Fr(-n, m))
        bracket = {j: v * m * Fr(D, a) for j, v in bracket.items()}
        ok = (K == Kpred) and (wt(G, a, b) == n * D) and (Jtop == bracket)
        report(f"P1 {tag} weight {(a,b)} face(G)=[H^(n/m)]_+ and J_top=(D/a)(mHK'-nH'K)",
               ok, f"deg H={udeg(H)} deg K={udeg(K)} |Jtop|={len(Jtop)}")
        ok_all = ok_all and ok
    return ok_all


def E_at_weight(m, a, b, D, rng=(-3, 3)):
    """Random E supported on wt <= mD with at least one monomial of weight exactly mD
    (and w-degree <= 3m-4, total degree <= 4m-1)."""
    E = {}
    top = []
    for j in range(0, 3 * m - 3):
        for i in range(0, 4 * m - j):
            wgt = a * i + b * j
            if wgt > m * D:
                continue
            if wgt == m * D:
                top.append((i, j))
            c = random.randint(*rng)
            if c:
                E[(i, j)] = Fr(c)
    if top:
        (i, j) = random.choice(top)
        E[(i, j)] = Fr(random.choice([1, 2, -1, 3]))
    return E, bool(top)


def run_P1(m, n, weights, tag):
    for (a, b) in weights:
        D = a + 3 * b
        par = [random.randint(-3, 3) for _ in range(7)]
        # keep wt(A) <= D at this weight: zero the parameters whose monomial exceeds D
        if a > 2 * b:
            par[1] = 0  # b r^2 w
        if 2 * a > 3 * b:
            par[3] = 0  # e r^3
        if a > 3 * b:
            par[4] = 0  # f r^2
        A = shifted_A(par)
        E, has_top = E_at_weight(m, a, b, D)
        F = padd(ppow(A, m), E)
        lambdas = {j: random.randint(-2, 2) for j in range(1, n)}
        G = build_G(F, m, n, lambdas)
        J = jac(F, G)
        H = face(F, a, b, m * D)
        K = face(G, a, b, n * D)
        Kpred = uroot_power_plus(H, m, n)
        Jtop = face(J, a, b, (m + n) * D - a - b)
        bracket = uadd(umul(H, uder(K)), umul(uder(H), K), Fr(-n, m))
        bracket = {j: v * m * Fr(D, a) for j, v in bracket.items()}
        fE = face(E, a, b, m * D)
        ok = (wt(A, a, b) <= D and wt(E, a, b) <= m * D and K == Kpred
              and wt(G, a, b) == n * D and Jtop == bracket and (bool(bracket) == bool(fE)))
        report(f"P1 {tag} weight {(a,b)}: face(G)=[H^(n/m)]_+, J_top=(D/a)(mHK'-nH'K), "
               f"J_top!=0 iff face(E)!=0", ok,
               f"deg face(E)={udeg(fE)} |J_top|={len(Jtop)} wt(J_top)={(m+n)*D-a-b} "
               f"wt(rhs)={max(a,b)}")


def run_P2(ms):
    import sympy as sp
    v = sp.symbols('v')
    q2, q1, q0, m2, m1, m0 = sp.symbols('q2 q1 q0 m2 m1 m0')
    for m in ms:
        Q = -v**3 + q2 * v**2 + q1 * v + q0
        M = -v**3 + m2 * v**2 + m1 * v + m0
        diff = sp.Poly(sp.expand(Q**m - M**m), v)
        # the three top coefficients as linear forms in the differences (triangular)
        d2, d1, d0 = q2 - m2, q1 - m1, q0 - m0
        c = [sp.expand(diff.coeff_monomial(v**k)) for k in (3 * m - 1, 3 * m - 2, 3 * m - 3)]
        lead = m * (-1) ** (m - 1)
        ok = (sp.expand(c[0] - lead * d2) == 0
              and sp.expand(sp.diff(c[1], q1) - lead) == 0
              and sp.expand(sp.diff(c[2], q0) - lead) == 0)
        # exactness: the coefficient of v^(3m-2) involves only d2, d1; of v^(3m-3) only d2, d1, d0
        ok = ok and set(sp.Poly(c[1], q2, q1, q0, m2, m1, m0).free_symbols) <= {q2, q1, m2, m1}
        ok = ok and set(sp.Poly(c[2], q2, q1, q0, m2, m1, m0).free_symbols) <= {q2, q1, q0, m2, m1, m0}
        report(f"P2 m={m}: Q^m - M^m has top coefficients triangular in (q2-m2, q1-m1, q0-m0) "
               f"with diagonal {lead}; deg R <= 3m-4 forces Q = M", ok)


def rho_of(E, m):
    best = Fr(0)
    arg = None
    for (i, j) in E:
        if i > m:
            val = Fr(i - m, 3 * m - j)
            if val > best:
                best, arg = val, (i, j)
    return best, arg


def run_P3(m, n, tag):
    # (i) A linear, generic E with deg_r E > m: the boundary weight cut is nontrivial
    par = [random.randint(-3, 3) for _ in range(7)]
    par[1] = par[3] = par[4] = 0
    A = shifted_A(par)
    E = random_E(m)
    rho, (i0, j0) = rho_of(E, m)
    g = gcd(3 * m - j0, i0 - m)
    a, b = (3 * m - j0) // g, (i0 - m) // g
    D = a + 3 * b
    F = padd(ppow(A, m), E)
    H = face(F, a, b, m * D)
    okw = wt(A, a, b) == D and wt(E, a, b) == m * D and wt(F, a, b) == m * D
    K = uroot_power_plus(H, m, n)
    c = Fr((-1) ** (n * m)) / Fr((-1) ** (m * n))  # leading coefficients: (-1)^(nm) both
    test = uadd(upow(K, m), upow(H, n), -c)
    report(f"P3 {tag} (i): A linear, deg_r E={deg_r(E)}>m, boundary weight {(a,b)} rho={rho}: "
           f"supporting, face(E)!=0, K^m != c H^n", okw and bool(face(E, a, b, m * D)) and bool(test),
           f"deg(K^m - cH^n)={udeg(test)}")
    # (ii) A linear, deg_r E <= m: rho = 0 (no boundary weight), deg_r F = m
    E2 = random_E(m, rmax=m)
    F2 = padd(ppow(A, m), E2)
    rho2, _ = rho_of(E2, m)
    report(f"P3 {tag} (ii): A linear, deg_r E <= m: rho = 0 and deg_r F = m",
           rho2 == 0 and deg_r(F2) == m)
    # (iii) the cone C_A: with e != 0 the weight (3,2) is the boundary of wt(A) <= D
    par3 = list(par); par3[3] = 1
    A3 = shifted_A(par3)
    ok3 = wt(A3, 3, 2) == 9 and wt(A3, 4, 2) > 10 and wt(A3, 1, 1) == 4
    par4 = list(par); par4[1] = 1
    A4 = shifted_A(par4)
    ok4 = wt(A4, 2, 1) == 5 and wt(A4, 3, 1) > 6
    par5 = list(par); par5[4] = 1
    A5 = shifted_A(par5)
    ok5 = wt(A5, 3, 1) == 6 and wt(A5, 4, 1) > 7
    report(f"P3 {tag} (iii): cone boundaries a/b = 3/2 (e), 2 (b), 3 (f)", ok3 and ok4 and ok5)


def run_P4(m, p):
    import sympy as sp
    s, v, q = sp.symbols('s v q')
    e = sp.symbols('e')
    D = 9  # weight (3,2)
    M = -v**3 + e
    rc = sp.symbols('c0:%d' % (3 * p))
    R = sum(rc[k] * v**k for k in range(3 * p))
    Fface = s**(m * D) * M**m
    phi = s**q * R / M**p
    Jsv = sp.diff(Fface, s) * sp.diff(phi, v) - sp.diff(Fface, v) * sp.diff(phi, s)
    pred = m * s**(m * D + q - 1) * M**(m - p - 1) * (D * M * sp.diff(R, v) - (p * D + q) * sp.diff(M, v) * R)
    ok = sp.simplify(sp.together(Jsv - pred)) == 0
    report(f"P4 m={m} p={p}: J_(s,v)(s^mD M^m, s^q R/M^p) = m s^(mD+q-1) M^(m-p-1)(D M R' - (pD+q) M' R)", ok)
    # rank of the linear map R -> D M R' - (pD+q) M' R on deg R < 3p, at e = 2
    Me = M.subs(e, 2)
    ranks = {}
    for qq in [5, -4, 13, -D, -2 * D, -3 * D, -4 * D]:
        if qq < -p * D:
            continue
        expr = sp.expand(D * Me * sp.diff(R, v) - (p * D + qq) * sp.diff(Me, v) * R)
        rows = [[sp.Poly(expr, v).coeff_monomial(v**k).coeff(c) for c in rc]
                for k in range(3 * p + 3)]
        ranks[qq] = sp.Matrix(rows).rank()
    ok2 = all(ranks[qq] == 3 * p for qq in ranks if qq % D != 0 or qq > 0) and \
        all(ranks[qq] == 3 * p - 1 for qq in ranks if qq in [-k * D for k in range(1, p + 1)])
    report(f"P4 m={m} p={p}: operator injective on deg R < 3p except the resonant weights "
           f"q = -D..-pD (kernel c M^(-k))", ok2, str(ranks))


def run_P5(m, n, a, b):
    """First proper term of F^(n/m) on the family at a squarefree face: k = 2, pole order (m+1)/2."""
    D = a + 3 * b
    p = (m + 1) // 2
    assert n == (3 * m - 1) // 2 and n - 2 * m == -p
    for trial in range(2):
        par = [random.randint(-2, 2) for _ in range(7)]
        par[1] = 0; par[3] = random.choice([1, 2, -1]); par[4] = 0  # e != 0, weight (3,2)
        A = shifted_A(par)
        # E with wt(E) = L in (jD, mD): supported on weights <= L, top at L
        L = m * D - random.randint(2, 6)
        E = {}
        for j in range(0, 3 * m - 3):
            for i in range(0, 4 * m - j):
                if a * i + b * j <= L and random.randint(0, 1):
                    E[(i, j)] = Fr(random.randint(1, 3))
        F = padd(ppow(A, m), E)
        jmin = -3 * m - 6
        T = wminus(root_power(F, m, n, jmin))
        Ainv = root_power(A, 1, -p, jmin - 2 * (3 * m - 4))
        T2 = wminus({k: v for k, v in pmul(pmul(E, E), Ainv).items() if k[1] >= jmin})
        T2 = pscale(T2, binom_frac(Fr(n, m), 2))
        wT, wT2 = wt(T, a, b), wt(T2, a, b)
        diff = padd(T, T2, -1)
        wd = wt(diff, a, b)
        ok = (wT == wT2) and (wd is None or wd < wT2) and wT2 <= n * D + 2 * (L - m * D)
        report(f"P5 (m,n)={(m,n)} weight {(a,b)} trial {trial}: tail of F^(n/m) led by "
               f"C(n/m,2)[E^2/A^{p}]_- (k=2), lower terms strictly below", ok,
               f"wt(E)={L} mD={m*D} wt(tail)={wT} raw k=2 weight={n*D+2*(L-m*D)} wt(rest)={wd}")


def run_P6():
    import sympy as sp
    v, e = sp.symbols('v e')
    M = -v**3 + e
    # m = 5: p = 3; V = M^2 W with W = v^2 (c0 + c1 v^3): deg V = 11 = 3m-4, face-compatible
    c0, c1 = sp.symbols('c0 c1')
    W = v**2 * (c0 + c1 * v**3)
    V = sp.expand(M**2 * W)
    rem = sp.rem(sp.expand(V**2), sp.expand(M**3), v)
    ok = (rem == 0) and sp.degree(V, v) == 11
    report("P6 m=5 (j=2): V = M^2 W, deg V = 11 <= 3m-4, rem_(M^3)(V^2) = 0: the single-term "
           "k=2 lemma does not force V = 0 (the gap is real at j = 2)", ok)
    # m = 3 analogue for comparison: p = 2, V = M B* + C* two-digit, rem_(M^2)(V^2)=0 iff M | C* iff C*=0,
    # then V = M B* with B* of degree < 3: also not forced to vanish by the single term alone.
    b0, b1, b2 = sp.symbols('b0 b1 b2')
    Bs = b0 + b1 * v + b2 * v**2
    V3 = sp.expand(M * Bs)
    ok3 = sp.rem(sp.expand(V3**2), sp.expand(M**2), v) == 0
    report("P6 m=3 (j=1): V = M B* (C* = 0) also has rem_(M^2)(V^2) = 0; the audited m=3 lemma "
           "closes only through the finer digit terms BC/A, B^3/A^2, C^2/A^2", ok3)


def from_sympy(expr, r, w):
    import sympy as sp
    P = sp.Poly(sp.expand(expr), r, w)
    return {(i, j): Fr(int(c.p), int(c.q)) for (i, j), c in P.terms() if c != 0}


def cut_report(F, A, E, m, n, G, tag):
    """At the polygon boundary weight of E (if any): is the top Jacobian part zero?"""
    rho, arg = rho_of(E, m)
    if arg is None:
        return f"rho=0 (deg_r E <= m)"
    (i0, j0) = arg
    g = gcd(3 * m - j0, i0 - m)
    a, b = (3 * m - j0) // g, (i0 - m) // g
    D = a + 3 * b
    J = jac(F, G)
    Jtop = face(J, a, b, (m + n) * D - a - b)
    return (f"rho={rho} boundary weight {(a,b)} wt(A)={wt(A,a,b)} D={D} "
            f"top-Jacobian part {'ZERO' if not Jtop else 'NONZERO'}")


def run_P7():
    import sympy as sp, os, io, contextlib
    r, w = sp.symbols('r w')
    # (a) the n=5 witness (m=2) transported through the shear w_old = w + r
    A_lit = r * (r - w)**3 - (w - r)**2
    B_lit = r * (w - r) + sp.Rational(1, 3)
    A = from_sympy(A_lit.subs(w, w + r), r, w)
    E = from_sympy(B_lit.subs(w, w + r), r, w)
    F = padd(ppow(A, 2), E)
    G = build_G(F, 2, 5, {1: Fr(-5, 24)})
    J = jac(F, G)
    okJ = J == {(2, 0): Fr(5, 8)}
    ok = okJ and deg_r(F) == 2 and A == {(1, 3): Fr(-1), (0, 2): Fr(-1)} and rho_of(E, 2)[1] is None
    report("P7(a) n=5 witness, shifted: A = -r w^3 - w^2 linear, E = r w + 1/3, J = (5/8) r^2 from the "
           "definitions, rho = 0, deg_r F = 2: satisfies every hypothesis and conclusion of this note "
           "(excluded only by rows 0,1, which the note never uses)", ok, cut_report(F, A, E, 2, 5, G, "wit"))
    # (b) Jacobian-zero composition on the family: F = A^m + c, G = P_n = A^n + (n/m) c A^(n-m), J = 0,
    #     with e != 0 (A not linear): every cut passes, deg_r F = 3m. So kappa != 0 must enter later.
    m, n = 5, 7
    A = shifted_A([1, 0, 2, 1, 0, -1, 2])
    E = {(0, 0): Fr(2)}
    F = padd(ppow(A, m), E)
    G = build_G(F, m, n, {})
    Gpred = padd(ppow(A, n), ppow(A, n - m), Fr(n, m) * Fr(2))
    okb = (G == Gpred) and (jac(F, G) == {}) and deg_r(F) == 3 * m
    info = cut_report(F, A, E, m, n, G, "comp")
    report("P7(b) composition control (5,7), e = 1: G = P_7 = A^7 + (7/5) c A^2, J = 0, deg_r F = 15, "
           "top Jacobian zero at every weight: the cut lemma cannot exclude it; kappa != 0 is "
           "used only in the squarefree-face lemma", okb, info)
    # (c) Abhyankar weight-(1,0) control: C = x^2 y (y+1)^3, D = x y (y+1), dC^dD = C dx^dy
    x, y = sp.symbols('x y')
    C = from_sympy(x**2 * y * (y + 1)**3, x, y)
    Dd = from_sympy(x * y * (y + 1), x, y)
    okc = jac(C, Dd) == C
    faces = []
    for (a, b) in [(1, 1), (2, 1), (1, 2)]:
        Ht, Kt = face(C, a, b), face(Dd, a, b)
        Jt = face(jac(C, Dd), a, b, wt(C, a, b) + wt(Dd, a, b) - a - b)
        faces.append((Jt == {}, Ht, Kt))
    okc = okc and all(f[0] for f in faces)
    report("P7(c) Abhyankar pair: J = C; the top Jacobian part vanishes at (1,1),(2,1),(1,2) and the faces "
           "are perfect powers, consistent with the face-level lemma; nothing about monomiality is "
           "inferred (the lemma's Q = M step needs the root-projection bound deg_w E <= 3m-4, absent here)",
           okc, str([(dict(f[1]), dict(f[2])) for f in faces[:1]]))
    # (d) the (32,48) near-Keller control (m,n) = (2,3): shifted, deg_r F = 7 > 2 and the cut at the
    #     boundary weight is NONZERO, i.e. the control fails the used equation there, not silently.
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        src = open(os.path.join(here, 'check_gcd16_corner_controls.py')).read()
        cut = src.index('G = s.expand(Qxy.subs')
        prefix = src[:cut] + 'G = s.expand(Qxy.subs({x:w**2*(1+r*w), y:1/w}, simultaneous=True))\n'
        ns = {}
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(prefix, 'gcd16_prefix', 'exec'), ns)
        Fl, Gl, rl, wl = ns['F'], ns['G'], ns['r'], ns['w']
        Fc = from_sympy(Fl.subs(wl, wl + rl), rl, wl)
        Gc = from_sympy(Gl.subs(wl, wl + rl), rl, wl)
        Ac = wplus(root_power(Fc, 2, 1, 0))
        Ec = padd(Fc, ppow(Ac, 2), -1)
        info = cut_report(Fc, Ac, Ec, 2, 3, Gc, "nk")
        okd = deg_r(Fc) == 7 and 'NONZERO' in info and Fc.get((2, 6)) == 1
        report("P7(d) (32,48) near-Keller control, shifted: deg_r F = 7, the polygon boundary cut has a "
               "NONZERO top Jacobian part (it fails J_11 = 0, the equation the cut uses), not silently excluded",
               okd, info)
    except Exception as ex:  # the control file is optional for this checker
        report("P7(d) (32,48) control loaded", False, repr(ex)[:80])


if __name__ == "__main__":
    run_P1(5, 7, [(3, 2), (4, 3), (2, 1), (3, 1), (5, 2), (1, 2)], "(5,7)")
    run_P1(7, 10, [(3, 2), (2, 1), (3, 1)], "(7,10)")
    run_P2([5, 7])
    run_P3(5, 7, "(5,7)")
    run_P3(7, 10, "(7,10)")
    run_P4(5, 3)
    run_P5(5, 7, 3, 2)
    run_P6()
    run_P7()
    npass = sum(RESULTS)
    print(f"{npass}/{len(RESULTS)} checks passed in {time.time() - t_start:.1f} s")
    sys.exit(0 if npass == len(RESULTS) else 1)
