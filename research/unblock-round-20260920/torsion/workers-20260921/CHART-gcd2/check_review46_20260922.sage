# check_review46_20260922.sage -- independent reviewer checks for Theorem 46 (CHART-gcd2/02-result.md).
# Reviewer: fresh Fable/Claude (Opus 5), 22 Sep 2026.  Not the candidate's code: fractional powers are
# built by Newton iteration on S^4 = 1 + x (not by the binomial series), Lemma N is brute-forced over
# integer degree data for 2w = 1..10 (not by tie lines), and integrality of the explicit pair is checked
# by Groebner elimination (not by the resultant).  Usage: sage check_review46_20260922.sage [part]
# parts: K (K-formulas + Lemma E identity), N (Lemma N brute force), W (w=1 exact box), P (explicit pair),
#        M (mutations).  Default: all.
import sys, time
from sage.all import *
from itertools import product
part = sys.argv[1] if len(sys.argv) > 1 else 'all'
def want(p): return part == 'all' or part == p
T0 = time.time()
def stamp(msg): print("[%6.1fs] %s" % (time.time() - T0, msg), flush=True)

# ---------------------------------------------------------------- generic Laurent machinery in Z^{-1}
# Elements of R((Z^{-1})) truncated at Z^{-PREC} are stored as dicts {exponent: coeff}, exponents in ZZ.
PREC = 20   # Laurent truncation; fourth root exact to Z^(-PREC+5) (residual below that is truncation)
def lmul(f, g, lo=-PREC):
    h = {}
    for i, a in f.items():
        for j, b in g.items():
            k = i + j
            if k < lo: continue
            h[k] = h.get(k, 0) + a * b
    return {k: v for k, v in h.items() if v != 0}
def ladd(f, g, s=1):
    h = dict(f)
    for k, v in g.items(): h[k] = h.get(k, 0) + s * v
    return {k: v for k, v in h.items() if v != 0}
def lscale(f, c): return {k: c * v for k, v in f.items() if c * v != 0}
def ldeg(f): return max(f) if f else None
def lpoly(f): return {k: v for k, v in f.items() if k >= 0}
def lneg(f): return {k: v for k, v in f.items() if k < 0}
def root4(A, R):
    """S with S^4 = A, S = Z + ..., by Newton iteration S <- S - (S^4 - A)/(4 S^3); A monic deg 4 in Z."""
    S = {1: R(1)}
    for it in range(8):
        S2 = lmul(S, S); S3 = lmul(S2, S); S4 = lmul(S3, S)
        err = {k: v for k, v in ladd(S4, A, -1).items() if k >= -PREC + 5}
        if not err: break
        # divide err by 4 S^3 = 4 Z^3 (1 + ...): invert via geometric series
        inv = linv(lscale(S3, 4), R)
        S = ladd(S, lmul(err, inv), -1)
    S2 = lmul(S, S); chk = {k: v for k, v in ladd(lmul(S2, S2), A, -1).items() if k >= -PREC + 5}
    assert not chk, "root4 failed"
    return S
def linv(f, R):
    """inverse of f = c Z^n (1 + t), t of negative degree, to precision PREC."""
    n = ldeg(f); c = f[n]
    t = {k - n: v / c for k, v in f.items() if k != n}       # t has negative exponents
    # 1/(1+t) = sum (-t)^i
    acc = {0: R(1)}; pw = {0: R(1)}
    for i in range(1, 2 * PREC + 2):
        pw = lmul(pw, lscale(t, -1), -2 * PREC)
        if not pw: break
        acc = ladd(acc, pw)
    return {k - n: v / c for k, v in acc.items() if k - n >= -PREC}
def lpow(S, k):
    """S^k for integer k (S invertible), truncated."""
    if k == 0: return {0: 1}
    base = S if k > 0 else None
    if k < 0:
        raise ValueError
    out = {0: 1}
    for _ in range(k): out = lmul(out, base)
    return out
def Apow(S, Sinv, k):
    """A^{k/4} = S^k, k in ZZ (Sinv = S^{-1})."""
    if k >= 0: return lpow(S, k)
    return lpow(Sinv, -k)

# ---------------------------------------------------------------- part K: K-formulas and Lemma E identity
def theta_data(R, q, a1, r, cs):
    """A = (Z^2+q)^2 + a1 Z + r as Laurent dict; S = A^{1/4}; Theta = sum c_k A^{k/4}; returns (A, S, Sinv, Theta)."""
    A = {4: R(1), 2: 2 * q, 1: a1, 0: q**2 + r}
    A = {k: v for k, v in A.items() if v != 0}
    S = root4(A, R); Sinv = linv(S, R)
    Theta = {}
    for k, c in cs.items():
        if c != 0: Theta = ladd(Theta, lscale(Apow(S, Sinv, k), c))
    return A, S, Sinv, Theta
if want('K'):
    stamp("part K: K_j formulas by Newton-iteration fourth root (independent of k_formulas.sage)")
    R = PolynomialRing(QQ, ['q', 'a1', 'r', 'c5', 'c4', 'c3', 'c2', 'c1'])
    q, a1, r, c5, c4, c3, c2, c1 = R.gens()
    cs = {6: R(1), 5: c5, 4: c4, 3: c3, 2: c2, 1: c1}
    A, S, Sinv, Theta = theta_data(R, q, a1, r, cs)
    K1 = Theta.get(-1, R(0)); K2 = Theta.get(-2, R(0)); K3 = Theta.get(-3, R(0))
    # formulas as printed in 02-result.md section 2 (typed from the text):
    K1t = QQ(5)/16*c5*q**3 + QQ(5)/32*c5*a1**2 + QQ(5)/8*c5*q*r + QQ(3)/8*c3*q**2 + QQ(3)/4*a1*r + QQ(3)/4*c3*r + QQ(1)/2*c2*a1 + QQ(1)/2*c1*q
    K2t = -QQ(5)/32*c5*q**2*a1 - QQ(3)/8*q*a1**2 + QQ(5)/16*c5*a1*r - QQ(3)/8*c3*q*a1 + QQ(3)/8*r**2 + QQ(1)/2*c2*r + QQ(1)/4*c1*a1
    K3t = -QQ(5)/128*c5*q**4 - QQ(15)/64*c5*q*a1**2 - QQ(5)/32*c5*q**2*r - QQ(1)/16*c3*q**3 - QQ(1)/16*a1**3 - QQ(3)/4*q*a1*r \
          + QQ(5)/32*c5*r**2 - QQ(3)/32*c3*a1**2 - QQ(3)/8*c3*q*r - QQ(1)/2*c2*q*a1 - QQ(1)/8*c1*q**2 + QQ(1)/4*c1*r
    print("  K1 text formula matches:", K1 == K1t)
    print("  K2 text formula matches:", K2 == K2t)
    print("  K3 text formula matches:", K3 == K3t)
    # B = [Theta]_+ against the text's closed form
    Bt = {3: None}
    G = {2: R(1), 0: q}; L = {1: a1, 0: r}
    G2 = lmul(G, G); G3 = lmul(G2, G)
    Btext = ladd(ladd(G3, lscale(lmul(G, L), QQ(3)/2)), {0: QQ(3)/8*a1**2})
    Btext = ladd(Btext, lscale({5: R(1), 3: QQ(5)/2*q, 1: QQ(15)/8*q**2 + QQ(5)/4*r, 2: QQ(5)/4*a1, 0: QQ(5)/8*a1*q}, c5))
    Btext = ladd(Btext, lscale({3: R(1), 1: QQ(3)/2*q, 0: QQ(3)/4*a1}, c3))
    Btext = ladd(Btext, lscale(G, c2)); Btext = ladd(Btext, {1: c1}); Btext = ladd(Btext, lscale(A, c4))
    print("  [Theta]_+ equals the text's closed form for B:", lpoly(Theta) == Btext)
    # transition coefficients e_{i,j} = [Z^{-j}] A^{-i/4}, i=1,2 ; j=2,3 (depressed A)
    Am1 = Apow(S, Sinv, -1); Am2 = Apow(S, Sinv, -2)
    print("  [Z^-2]A^(-1/4) =", Am1.get(-2, 0), " [Z^-3]A^(-1/4) =", Am1.get(-3, 0), " [Z^-3]A^(-1/2) =", Am2.get(-3, 0))
    # Lemma E identity on random polynomial data: J(A,B) = A_Z * sum_{k<=-1} ct_k' A^{k/4} as Laurent series in Z^{-1}
    stamp("  Lemma E identity on random data (u-polynomials, K_1,K_2 NOT constant): J = A_Z sum ct_k' A^(k/4)")
    Ru = PolynomialRing(QQ, 'u'); u = Ru.gen()
    set_random_seed(46)
    for trial in range(3):
        qq = Ru.random_element(3); aa = Ru.random_element(2); rr = Ru.random_element(4)
        cc = {6: QQ(1), 5: QQ.random_element(), 4: QQ.random_element(), 3: QQ.random_element(), 2: QQ.random_element(), 1: QQ.random_element()}
        A, S, Sinv, Theta = theta_data(Ru, qq, aa, rr, cc)
        B = lpoly(Theta)
        # expansion of B - Theta = -[Theta]_- in the basis A^{k/4}, k <= -1
        rem = lscale(lneg(Theta), -1); ct = {}
        for k in range(-1, -PREC + 4, -1):
            ck = Ru(rem.get(k, 0)); ct[k] = ck
            if ck != 0: rem = ladd(rem, lscale(Apow(S, Sinv, k), -ck))
        # J(A,B) directly (polynomials in Z with coefficients in Ru)
        PZ = PolynomialRing(Ru, 'Z'); Zv = PZ.gen()
        Ap = sum(v * Zv**k for k, v in A.items()); Bp = sum(v * Zv**k for k, v in B.items())
        Jp = Ap.derivative(Zv) * Bp.map_coefficients(lambda c: c.derivative()) - Ap.map_coefficients(lambda c: c.derivative()) * Bp.derivative(Zv)
        Jd = {k: Jp[k] for k in range(Jp.degree() + 1) if Jp[k] != 0}
        AZ = {k - 1: k * v for k, v in A.items() if k >= 1}
        rhs = {}
        for k, ck in ct.items():
            if ck != 0 and ck.derivative() != 0: rhs = ladd(rhs, lscale(Apow(S, Sinv, k), ck.derivative()))
        rhs = lmul(AZ, rhs)
        lo = -PREC + 10   # truncation-safe depth (see receipt)
        bad = [k for k in range(lo, 6) if Jd.get(k, 0) != rhs.get(k, 0)]
        ok = not bad
        if bad: print("     mismatching exponents:", bad)
        kstar = max(k for k, ck in ct.items() if ck.derivative() != 0)
        print("   trial %d: identity holds to Z^%d: %s ; deg_Z J = %d = 3 + max{k: ct_k' != 0} = %d" % (trial, lo, ok, Jp.degree(), 3 + kstar))
        K1r, K2r, K3r = Theta.get(-1, 0), Theta.get(-2, 0), Theta.get(-3, 0)
        print("     ct_-1 = -K1:", ct[-1] == -K1r, " ct_-2 = -K2:", ct[-2] == -K2r, " ct_-3 = -K3 - K1*a2/4:", ct[-3] == -K3r - K1r * (2 * qq) / 4)

# ---------------------------------------------------------------- part N: Lemma N brute force over integer degrees
# For 2w = n in 1..NMAX, a = deg a_1 in [0,3w) (or a_1 = 0), b = deg r in [0,4w) (or r = 0), every zero pattern of
# (c5,c3,c2,c1): substitute the monomials q = u^n, a_1 = al u^a, r = be u^b (the top u-coefficient of every K_j is a
# function of the leading coefficients only), require the top coefficients of K_1, K_2 to vanish when their degree
# is positive, saturate by al*be*(nonzero c's), and report survivors with deg K_3 and unit-ness of its top coefficient.
if want('N'):
    NMAX = 10
    stamp("part N: Lemma N brute force, 2w = 1..%d, all (a,b) integer degrees, 16 zero patterns, a_1 = 0 included" % NMAX)
    Rc = PolynomialRing(QQ, ['al', 'be', 'c5', 'c3', 'c2', 'c1']); al, be, c5, c3, c2, c1 = Rc.gens()
    Rcu = PolynomialRing(Rc, 'u'); u = Rcu.gen()
    def Kpolys(q, a1, r, c5v, c3v, c2v, c1v):
        K1 = QQ(5)/16*c5v*q**3 + QQ(5)/32*c5v*a1**2 + QQ(5)/8*c5v*q*r + QQ(3)/8*c3v*q**2 + QQ(3)/4*a1*r + QQ(3)/4*c3v*r + QQ(1)/2*c2v*a1 + QQ(1)/2*c1v*q
        K2 = -QQ(5)/32*c5v*q**2*a1 - QQ(3)/8*q*a1**2 + QQ(5)/16*c5v*a1*r - QQ(3)/8*c3v*q*a1 + QQ(3)/8*r**2 + QQ(1)/2*c2v*r + QQ(1)/4*c1v*a1
        K3 = -QQ(5)/128*c5v*q**4 - QQ(15)/64*c5v*q*a1**2 - QQ(5)/32*c5v*q**2*r - QQ(1)/16*c3v*q**3 - QQ(1)/16*a1**3 - QQ(3)/4*q*a1*r \
             + QQ(5)/32*c5v*r**2 - QQ(3)/32*c3v*a1**2 - QQ(3)/8*c3v*q*r - QQ(1)/2*c2v*q*a1 - QQ(1)/8*c1v*q**2 + QQ(1)/4*c1v*r
        return Rcu(K1), Rcu(K2), Rcu(K3)
    survivors = []; rho0 = []
    for n in range(1, NMAX + 1):
        w = QQ(n) / 2
        arange = [None] + [a for a in range(0, ceil(3 * w) + 1) if a < 3 * w]
        brange = [None] + [b for b in range(0, ceil(4 * w) + 1) if b < 4 * w]
        for zero in product([False, True], repeat=4):
            cv = [Rc(0) if zero[i] else [c5, c3, c2, c1][i] for i in range(4)]
            nzc = prod([c for i, c in enumerate(cv) if not zero[i]] + [Rc(1)])
            for a in arange:
                for b in brange:
                    q = u**n
                    a1 = Rcu(0) if a is None else al * u**a
                    r = Rcu(0) if b is None else be * u**b
                    K1, K2, K3 = Kpolys(q, a1, r, *cv)
                    conds = []
                    for K in (K1, K2):
                        if K != 0 and K.degree() > 0: conds.append(K.leading_coefficient())
                    nz = nzc * (Rc(1) if a is None else al) * (Rc(1) if b is None else be)
                    I = Rc.ideal(conds) if conds else Rc.ideal([Rc(0)])
                    Is = I.saturation(Rc.ideal([nz]))[0]
                    if Rc(1) in Is: continue
                    if K3 == 0 or K3.degree() == 0:
                        rho0.append((n, a, b, zero)); continue
                    d3 = K3.degree(); top = K3.leading_coefficient()
                    unit = Rc(1) in (Is + Rc.ideal([top])).saturation(Rc.ideal([nz]))[0]
                    survivors.append((n, a, b, [i for i in range(4) if zero[i]], d3, unit))
    print("  survivors with deg K_3 > 0 (n=2w, a, b, zero idx in [c5,c3,c2,c1], deg K3, top unit):")
    for s in survivors: print("   ", s)
    print("  survivors with K_3 constant (=> rho = -4K3' - K1 a2' has deg K3' part zero):", len(rho0),
          " all with a_1 = 0:", all(s[1] is None for s in rho0))
    types = set()
    for (n, a, b, z, d3, unit) in survivors:
        m = 4 * a // n if n and 4 * a % n == 0 else None
        types.add((n % 4 == 0, m, 4 * b == (m + 2) * n if m else None, d3 == (m + 3) * n / 2 if m else None, unit))
    print("  survivor types (w even?, m, b=(m+2)w/2?, degK3=(m+3)w?, unit):", sorted(types, key=str))
    print("  every survivor has n = 2w divisible by 4 (w even):", all(s[0] % 4 == 0 for s in survivors))
    print("  n values with survivors:", sorted(set(s[0] for s in survivors)))

# ---------------------------------------------------------------- part W: exact boxes for w = 1/2, 1, 3/2 (parity control)
# Full polynomial unknowns (no leading-order reduction): q = u^(2w) + lower, deg a_1 < 3w, deg r < 4w, constants c5,c3,c2,c1.
# Ideal I = (nonconstant coefficients of K_1, K_2).  Claim to test: every u-coefficient of rho = -4K_3' - K_1 a_2' lies in
# sqrt(I), i.e. rho = 0 on the whole variety (no pair with odd/half-integer w).  Lemma N predicts this for w not in 2Z.
if want('W') or part == 'W3':
    for n in ([1, 2] if part != 'W3' else [3]):
        w = QQ(n) / 2
        na = ceil(3 * w) if 3 * w not in ZZ else int(3 * w)          # number of coefficients of a_1 (degrees 0..na-1)
        nr = ceil(4 * w) if 4 * w not in ZZ else int(4 * w)
        names = ['q%d' % i for i in range(n)] + ['al%d' % i for i in range(na)] + ['r%d' % i for i in range(nr)] + ['c5', 'c3', 'c2', 'c1']
        Rp = PolynomialRing(QQ, names, order='degrevlex'); g = Rp.gens()
        Ru = PolynomialRing(Rp, 'u'); u = Ru.gen()
        qv = u**n + sum(g[i] * u**i for i in range(n))
        av = sum(g[n + i] * u**i for i in range(na))
        rv = sum(g[n + na + i] * u**i for i in range(nr))
        C5, C3, C2, C1 = g[-4], g[-3], g[-2], g[-1]
        K1 = QQ(5)/16*C5*qv**3 + QQ(5)/32*C5*av**2 + QQ(5)/8*C5*qv*rv + QQ(3)/8*C3*qv**2 + QQ(3)/4*av*rv + QQ(3)/4*C3*rv + QQ(1)/2*C2*av + QQ(1)/2*C1*qv
        K2 = -QQ(5)/32*C5*qv**2*av - QQ(3)/8*qv*av**2 + QQ(5)/16*C5*av*rv - QQ(3)/8*C3*qv*av + QQ(3)/8*rv**2 + QQ(1)/2*C2*rv + QQ(1)/4*C1*av
        K3 = -QQ(5)/128*C5*qv**4 - QQ(15)/64*C5*qv*av**2 - QQ(5)/32*C5*qv**2*rv - QQ(1)/16*C3*qv**3 - QQ(1)/16*av**3 - QQ(3)/4*qv*av*rv \
             + QQ(5)/32*C5*rv**2 - QQ(3)/32*C3*av**2 - QQ(3)/8*C3*qv*rv - QQ(1)/2*C2*qv*av - QQ(1)/8*C1*qv**2 + QQ(1)/4*C1*rv
        gens = [K1[i] for i in range(1, K1.degree() + 1)] + [K2[i] for i in range(1, K2.degree() + 1)]
        I = Rp.ideal(gens)
        stamp("part W: w = %s, %d unknowns, %d constancy equations; Groebner basis ..." % (w, len(names), len(gens)))
        GB = I.groebner_basis()
        rho = -4 * K3.derivative() - K1 * (2 * qv).derivative()
        cfs = [c for c in rho.list() if c != 0]
        allnil = all(Rp(1) in I.saturation(Rp.ideal([c]))[0] for c in cfs)
        print("  w = %s: variety nonempty: %s ; every coefficient of rho in sqrt(I) (rho = 0 on all of V(I)): %s" % (w, Rp(1) not in I, allnil))

# ---------------------------------------------------------------- part P: the explicit pair, direct integrality certificate
if want('P') or part in ('F', 'G'):
    stamp("part P: explicit (4,6) pair, lambda = 1, c2 = 0")
    Ru = PolynomialRing(QQ, 'u'); u = Ru.gen()
    q = u**4 - 2 * u; a1 = -u**3; r = u**5 - 2 * u**2
    A, S, Sinv, Theta = theta_data(Ru, q, a1, r, {6: QQ(1), 3: QQ(2)})
    Bd = lpoly(Theta)                                    # B = [A^{3/2}]_+ + 2 [A^{3/4}]_+ by the reviewer's Laurent code
    R4 = PolynomialRing(QQ, ['Z', 'u', 'X', 'Y']); Z, uu, X, Y = R4.gens()
    Ap = sum(R4(v) * Z**k for k, v in A.items()).subs({R4(Ru.gen()): uu}) if False else sum(v(uu) * Z**k for k, v in A.items())
    Bp = sum(v(uu) * Z**k for k, v in Bd.items())
    print("  A =", Ap)
    print("  B =", Bp)
    Atext = Z**4 + (2*uu**4 - 4*uu)*Z**2 - uu**3*Z + uu**8 - 3*uu**5 + 2*uu**2
    print("  A equals the stated A:", Ap == Atext)
    J = Ap.derivative(Z) * Bp.derivative(uu) - Ap.derivative(uu) * Bp.derivative(Z)
    Jtext = -QQ(3)/4 * uu**2 * (uu**3 - 2) * (40*uu**6 - 61*uu**3 + 16)
    print("  J(A,B) equals the stated J:", J == Jtext, " deg_Z J =", J.degree(Z), " deg_u J =", J.degree(uu))
    print("  Lemma E data: K1 =", Theta.get(-1, 0), " K2 =", Theta.get(-2, 0), " deg K3 =", Ru(Theta.get(-3, 0)).degree(),
          " -4K3' - K1 a2' == J:", -4 * Ru(Theta.get(-3, 0)).derivative() - Ru(Theta.get(-1, 0)) * (2 * q).derivative() == J(0, Ru.gen(), 0, 0))
    # resultant in Z, computed over QQ[u,X,Y] (Sage/PARI path, not the candidate's toS wrapper)
    Pz = PolynomialRing(PolynomialRing(QQ, ['u', 'X', 'Y']), 'z'); z = Pz.gen(); Rb = Pz.base_ring(); ub, Xb, Yb = Rb.gens()
    def lift(F):
        return sum(Pz(F.coefficient({Z: k})(0, ub, Xb, Yb)) * z**k for k in range(F.degree(Z) + 1))
    Res = lift(Ap - X).resultant(lift(Bp - Y))
    Res = Rb(Res)
    du = Res.degree(ub); lc = Res.coefficient({ub: du})
    print("  Res_Z(A-X,B-Y): u-degree", du, " leading u-coefficient", lc)
    # DIRECT certificate: substitute X = A, Y = B, check Res(A,B,u) = 0 identically in Q[Z,u]
    R2 = PolynomialRing(QQ, ['Z', 'u']); Z2, u2 = R2.gens()
    A2 = Ap(Z2, u2, 0, 0); B2 = Bp(Z2, u2, 0, 0)
    Rsub = Res(u2, A2, B2)
    print("  Res(A, B, u) == 0 in Q[Z,u]:", Rsub == 0, " => u satisfies the monic (after /lc) degree-%d equation over C[A,B]" % du)
    if part == 'F':
        fR = Res.factor(); print("  Res factorization degrees (number of irreducible factors, multiplicities):", [(f.degree(ub), e) for f, e in fR])
    disc = Rb(lift(Ap - X).discriminant())
    dd = disc.degree(ub)
    print("  Disc_Z(A-X): u-degree", dd, " leading u-coefficient", disc.coefficient({ub: dd}))
    # Groebner elimination (independent of the resultant): elimination ideal of (A - X, B - Y) w.r.t. Z
    if part == 'G':
        stamp("  Groebner elimination of Z from (A - X, B - Y) ...")
        Rl = PolynomialRing(QQ, ['Z', 'u', 'X', 'Y'], order='lex')
        Il = Rl.ideal([Rl(Ap - X), Rl(Bp - Y)])
        E = Il.elimination_ideal([Rl.gen(0)])
        gs = E.gens()
        print("  elimination ideal generators:", len(gs), " degrees in u:", [g.degree(Rl.gen(1)) for g in gs])
        g0 = gs[0]
        lcg = g0.coefficient({Rl.gen(1): g0.degree(Rl.gen(1))})
        print("  generator monic in u up to a constant:", lcg.is_constant(), " lc =", lcg, " ; generator divides Res:", Rb(g0(0, ub, Xb, Yb)).divides(Res) if len(gs) == 1 else None)
    stamp("  part P done")

# ---------------------------------------------------------------- part M: mutations, (6,4) swap, family member with K_1 != 0
if want('M'):
    stamp("part M: mutations")
    Ru = PolynomialRing(QQ, 'u'); u = Ru.gen()
    R4 = PolynomialRing(QQ, ['Z', 'u', 'X', 'Y']); Z, uu, X, Y = R4.gens()
    Pz = PolynomialRing(PolynomialRing(QQ, ['u', 'X', 'Y']), 'z'); z = Pz.gen(); Rb = Pz.base_ring(); ub, Xb, Yb = Rb.gens()
    def lift(F):
        return sum(Pz(F.coefficient({Z: k})(0, ub, Xb, Yb)) * z**k for k in range(F.degree(Z) + 1))
    def report(tag, Ap, Bp):
        J = Ap.derivative(Z) * Bp.derivative(uu) - Ap.derivative(uu) * Bp.derivative(Z)
        Res = Rb(lift(Ap - X).resultant(lift(Bp - Y)))
        du = Res.degree(ub); lc = Res.coefficient({ub: du})
        print("  %s: J == 0: %s, deg_Z J = %s, J in C[u]: %s ; Res u-degree %d, leading u-coefficient constant: %s (%s)" %
              (tag, J == 0, J.degree(Z) if J != 0 else None, J != 0 and J.degree(Z) == 0, du, lc.is_constant(), lc if lc.is_constant() else "deg %d in (X,Y)" % lc.degree()))
        return J, Res
    def pair(lam, c2, c3=None, c5=QQ(0), c1=QQ(0)):
        q = u**4 - 2 * lam * u; a1 = -lam * u**3; r = lam * u**5 - 2 * lam**2 * u**2 - QQ(2) / 3 * c2
        c3v = 2 * lam**2 if c3 is None else c3
        cs = {6: QQ(1), 5: c5, 3: c3v, 2: c2, 1: c1}
        A, S, Sinv, Theta = theta_data(Ru, q, a1, r, cs)
        Ap = sum(v(uu) * Z**k for k, v in A.items()); Bp = sum(v(uu) * Z**k for k, v in lpoly(Theta).items())
        return Ap, Bp, Theta, q
    # (M1) J = 0 pair (H^2, H^3), H = Z^2 + u^2
    H = Z**2 + uu**2
    report("(M1) (H^2,H^3), H = Z^2+u^2", H**2, H**3)
    # (M4) the (6,4) swap of the explicit pair
    Ap, Bp, Theta, q = pair(QQ(1), QQ(0))
    report("(M4) swapped roles (A,B) -> (B,A), explicit pair", Bp, Ap)
    # (M6) family member with K_1 != 0: lambda = 3, c2 = 5
    Ap, Bp, Theta, q = pair(QQ(3), QQ(5))
    J, Res = report("(M6) family member lambda=3, c2=5", Ap, Bp)
    K1, K3 = Ru(Theta.get(-1, 0)), Ru(Theta.get(-3, 0))
    rhoF = -4 * K3.derivative() - K1 * (2 * q).derivative()
    print("     K1 =", K1, "(= -lam^2 c2:", K1 == -9 * 5, ") ; rho = -4K3' - K1 a2' == J:", rhoF == J(0, Ru.gen(), 0, 0),
          " ; -4K3' alone == J:", -4 * K3.derivative() == J(0, Ru.gen(), 0, 0), " ; deg J =", J.degree(uu))
    # (M2) hypothesis mutation: same A, c3 = 0 (K_2 no longer constant) -> J has positive Z-degree; criterion of Lemma R
    Ap, Bp, Theta, q = pair(QQ(1), QQ(0), c3=QQ(0))
    report("(M2) c3 = 0 (K_2 nonconstant, J not in C[u])", Ap, Bp)
    # (M3) nonconstant leading coefficient: outside scope (Fact 0 fails); example only, no claim
    report("(M3) A = u Z^4 + Z, B = Z^6 (outside scope, J not in C[u])", uu * Z**4 + Z, Z**6)
    stamp("  part M done")

# ---------------------------------------------------------------- part E5: Lemma E's K_j-form for d = 5 (depressed A)
# The c_k-form of Lemma E is correct for every d.  The K_j-form claims "ct_{-j} constant (j <= d-2) iff K_j constant".
# For d = 5 the transition coefficient [Z^-3] A^(-1/5) = -a_3/5 is nonconstant, so ct_{-3} = -K_3 - (1/5) a_3 K_1.
if want('E5'):
    stamp("part E5: d = 5 transition coefficients (binomial series, exact)")
    R5 = PolynomialRing(QQ, ['a3', 'a2', 'a1', 'a0']); a3, a2, a1, a0 = R5.gens()
    PT = PowerSeriesRing(R5, 'T', default_prec=8); T = PT.gen()
    x = a3 * T**2 + a2 * T**3 + a1 * T**4 + a0 * T**5          # A = Z^5 (1 + x), T = 1/Z
    def fpow(e, n=8):
        res = PT(1); term = PT(1)
        for k in range(1, n):
            term = term * x * (e - k + 1) / k
            res += term
        return res
    Am1 = fpow(QQ(-1) / 5); Am2 = fpow(QQ(-2) / 5)
    # A^{-i/5} = Z^{-i} * fpow(-i/5)(T): [Z^{-j}] A^{-i/5} = [T^{j-i}] fpow
    e12, e13, e23 = Am1[1], Am1[2], Am2[1]
    print("  [Z^-2]A^(-1/5) =", e12, " [Z^-3]A^(-1/5) =", e13, " [Z^-3]A^(-2/5) =", e23)
    print("  => ct_-3 = -K_3 - ct_-1*e13 - ct_-2*e23 = -K_3 - (a3/5) K_1 ; with K_1 a nonzero constant and a3 nonconstant,")
    print("     'K_3 constant' and 'ct_-3 constant' differ: the K_j-form of Lemma E is not equivalent to the c_k-form for d >= 5.")
