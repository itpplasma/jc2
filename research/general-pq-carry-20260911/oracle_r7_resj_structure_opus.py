#!/usr/bin/env python3
"""Independent Opus oracle for the round-7 Res_j structure notes (apolarity /
groebner-degeneration / hilbert-betti, GPT Astra, 15 Sep 2026).  Only SymPy.

Everything is computed from the DEFINITION of the corrected normalized GGV
equation (9) with (11) of h2ii-family-resj-astra-20260914.md:
    E = 6(A - q^2/4 + c q/4 - b y/6)^2 - 4 y A A' - 6(c q/4 - b y/6)^2
        + b y q^2 - 3 mu1 y^2 q + 6 mu0 y^3,
    q = y^d + q1 y^(d-1) + ... + q_(d-2) y^2 + c,  deg A = 2d, [y^2d]A = lambda,
    A(0) = -c^2/4, A'(0) = b, mu1 = -c [y^2]A /3, mu0 = b [y^2]A / 3.
The high coefficients [y^(4d-r)]E, r = 1..2d-1, are solved sequentially here
(no miner recurrence); the residual rows are R_e = [y^(4d-e)] E, 2d<=e<=4d-4.
d = 4 exactly over K = Q(sqrt 3) (w = 2 sqrt 3, w^2 = 12; both roots at once,
a field element is nonzero iff it is nonzero at both embeddings); d = 3 over Q.
"""
import sys, time
from sympy import S, symbols, Rational, sqrt, expand, Poly, QQ, Matrix, series, prod, groebner
from sympy.polys.rings import ring
from sympy.polys.matrices import DomainMatrix

t0 = time.time(); PASS = []
def check(name, ok):
    PASS.append((name, bool(ok))); print(("PASS " if ok else "FAIL ") + name, flush=True)

def build_rows(d, lam, K):
    """rows: dict e -> Poly in (q1..q_(d-2), c) over K, high coefficients solved from E."""
    names = ['y'] + ['a%d' % r for r in range(1, 2 * d - 1)] + ['b'] + ['q%d' % i for i in range(1, d - 1)] + ['c']
    Rg, *g = ring(','.join(names), K)
    y = g[0]; a = g[1:2 * d - 1]; b = g[2 * d - 1]; qs = g[2 * d:3 * d - 2]; c = g[-1]
    q = y**d + sum((qs[i] * y**(d - 1 - i) for i in range(d - 2)), Rg.zero) + c
    A = Rg(lam) * y**(2 * d) + sum((a[r - 1] * y**(2 * d - r) for r in range(1, 2 * d - 1)), Rg.zero) \
        + b * y - c**2 * Rg(Rational(1, 4))
    a2 = a[2 * d - 3]
    mu1 = -c * a2 * Rg(Rational(1, 3)); mu0 = b * a2 * Rg(Rational(1, 3))
    Ay = A.diff(y)
    E = (6 * (A - q**2 * Rg(Rational(1, 4)) + c * q * Rg(Rational(1, 4)) - b * y * Rg(Rational(1, 6)))**2
         - 4 * y * A * Ay - 6 * (c * q * Rg(Rational(1, 4)) - b * y * Rg(Rational(1, 6)))**2
         + b * y * q**2 - 3 * mu1 * y**2 * q + 6 * mu0 * y**3)
    def coeff_y(P, k):
        out = Rg.zero
        for m, cf in P.terms():
            if m[0] == k:
                out += Rg({(0,) + m[1:]: cf})
        return out
    unknowns = a + [b]; units = []
    for r in range(1, 2 * d):
        u = unknowns[r - 1]
        cf = coeff_y(E, 4 * d - r)
        Pu = Poly(cf.as_expr(), u.as_expr())
        assert Pu.degree() == 1
        piv = Rg(Pu.coeff_monomial(u.as_expr()))
        assert piv.is_ground, ("pivot not scalar", r)
        units.append(piv.LC)
        val = -Rg(Pu.coeff_monomial(1)) * Rg(K.quo(K.one, piv.LC))
        E = E.compose(u, val)
    rows = {e: coeff_y(E, 4 * d - e) for e in range(2 * d, 4 * d - 3)}
    low = [coeff_y(E, k) for k in range(4)]
    high = [coeff_y(E, 4 * d - r) for r in range(0, 2 * d)]
    xs = [v.as_expr() for v in qs] + [c.as_expr()]
    rowsP = {e: Poly(rows[e].as_expr(), *xs, domain=K) for e in rows}
    return rowsP, xs, list(range(1, d - 1)) + [d], units, low, high

# ================================================================= d = 4 exact
d = 4; s3 = sqrt(3); K = QQ.algebraic_field(s3)
w = 2 * s3; lam = (3 + 2 * w) / (12 - 16 * d); k = 6 - 8 * d
check("d=4 lambda = (3+2w)/(12-16d), w^2 = 12, solves k lam^2 - 3 lam + 3/8 = 0",
      expand(k * lam**2 - 3 * lam + Rational(3, 8)) == 0)
rows, xs, wts, units, low, high = build_rows(d, K.from_sympy(lam), K)
check("d=4 every descending pivot is a nonzero scalar of K (unit at both roots)", all(u != K.zero for u in units))
check("d=4 [y^0..y^3]E and the solved high coefficients vanish identically", all(l == 0 for l in low) and all(h_ == 0 for h_ in high))
check("d=4 rows are w-homogeneous of weight e", all(all(sum(m[i] * wts[i] for i in range(len(xs))) == e for m in rows[e].monoms()) for e in rows))
c = xs[-1]; q1 = xs[0]
def c_parts(P):
    """split a Poly in xs over K by c-exponent: dict k -> Poly in xs (c-exponent 0)"""
    parts = {}
    for m, cf in P.terms():
        parts.setdefault(m[-1], {})[m[:-1] + (0,)] = cf
    return {k_: Poly.from_dict(v, *xs, domain=K) for k_, v in parts.items()}
p8 = c_parts(rows[8])
check("d=4 R_8 quadratic in c with scalar nonzero c^2 coefficient eta",
      max(p8) == 2 and p8[2].is_ground and p8[2].LC() != 0)
etaK = K.from_sympy(p8[2].LC())
eta = p8[2].LC()
Neta = expand(eta * eta.subs(s3, -s3))
Nform = Rational(-(d - 3) * (27 * d**3 - 64 * d**2 + 48 * d - 9), 4 * (3 * d - 4)**2 * (4 * d - 3))
check("d=4 N(eta) equals the miner's Section 8 formula", Neta == Nform)
phiP = rows[8].mul_ground(K.quo(K.one, etaK))
pp = c_parts(phiP); ellP = pp.get(1, Poly(0, *xs, domain=K)); hP = pp.get(0, Poly(0, *xs, domain=K))
cP = Poly(c, *xs, domain=K)
check("d=4 phi = c^2 + ell c + h monic, wt(ell)=4, wt(h)=8", pp[2].is_ground and pp[2].LC() == 1
      and all(sum(m[i]*wts[i] for i in range(3)) == 4 for m in ellP.monoms()) and all(sum(m[i]*wts[i] for i in range(3)) == 8 for m in hP.monoms()))
def reduce_mod_phi(P):
    while not P.is_zero:
        dc = max(m[-1] for m in P.monoms())
        if dc < 2: return P
        top = c_parts(P)[dc]
        P = P - top * cP**(dc - 2) * phiP
    return P
def monos_w(vars_w, T):
    out = []
    def rec(i, rem, cur):
        if i == len(vars_w):
            if rem == 0: out.append(tuple(cur))
            return
        for e_ in range(rem // vars_w[i] + 1): rec(i + 1, rem - e_ * vars_w[i], cur + [e_])
    rec(0, T, []); return sorted(out)
monos = lambda T: monos_w(wts, T)

def macaulay(T):
    cols = monos(T); idx = {m: i for i, m in enumerate(cols)}; Mrows = []
    for e, P in rows.items():
        if T - e < 0: continue
        for bm in monos(T - e):
            v = [S.Zero] * len(cols)
            for m, cf in P.terms():
                v[idx[tuple(m[i] + bm[i] for i in range(len(xs)))]] = cf
            Mrows.append(v)
    return cols, Mrows
def rank_K(Mrows, n):
    """rank over K = Q(sqrt3) via the regular representation a + b s -> [[a,3b],[b,a]] over Q (rank doubles)"""
    if not Mrows: return 0
    big = []
    for row in Mrows:
        r1 = []; r2 = []
        for x_ in row:
            xe = x_ if hasattr(x_, 'free_symbols') else K.to_sympy(x_)
            co = list(expand(xe).as_coefficients_dict().items()) if xe != 0 else []
            a_ = QQ.zero; b_ = QQ.zero
            for term, coef in co:
                if term == 1: a_ = QQ.from_sympy(coef)
                elif term == s3: b_ = QQ.from_sympy(coef)
                else: raise ValueError(term)
            r1 += [a_, 3 * b_]; r2 += [b_, a_]
        big.append(r1); big.append(r2)
    rk = DomainMatrix(big, (2 * len(Mrows), 2 * n), QQ).rank()
    assert rk % 2 == 0
    return rk // 2

HF = {}; I_rank = {}; MAC = {}
for T in range(0, 20):
    cols, Mr = macaulay(T); MAC[T] = (cols, Mr)
    I_rank[T] = rank_K(Mr, len(cols)); HF[T] = len(cols) - I_rank[T]
print("d=4 HF:", [HF[T] for T in range(20)])
HB = [1, 1, 2, 2, 4, 4, 6, 6, 8, 7, 8, 6, 6, 3, 2]
check("d=4 HF equals hilbert-betti (1), zero at 15..19 (full column rank), colength 66",
      [HF[T] for T in range(15)] == HB and all(HF[T] == 0 for T in range(15, 20)) and sum(HF.values()) == 66)
z = symbols('z')
ser = series(prod([1 - z**e for e in range(8, 13)]) / prod([1 - z**wt for wt in wts]), z, 0, 20).removeO()
fro = [ser.coeff(z, T) for T in range(20)]; cut = next(i for i, v in enumerate(fro) if v <= 0)
check("d=4 HF is the truncated Froeberg series (T9 (Frob_4)), truncation at weight 15", cut == 15 and fro[:15] == HB)
print("time %.1f s" % (time.time() - t0), flush=True)

# ---- beta_1: every row R_e (e = 8..12) is a minimal generator: rank(all rows at e) = rank(rows x^b R_f, f<e) + 1
def macaulay_below(T):
    cols = monos(T); idx = {m: i for i, m in enumerate(cols)}; Mrows = []
    for e, P in rows.items():
        if T - e <= 0: continue
        for bm in monos(T - e):
            v = [S.Zero] * len(cols)
            for m, cf in P.terms():
                v[idx[tuple(m[i] + bm[i] for i in range(len(xs)))]] = cf
            Mrows.append(v)
    return cols, Mrows
b1 = all(I_rank[e] == rank_K(macaulay_below(e)[1], len(monos(e))) + 1 for e in range(8, 13))
check("d=4 beta_1 = 5: each of R_8..R_12 is a minimal generator (hilbert-betti F1, P2); with the socle this fixes (3) by Euler", b1)
# ---- socle of A = R/I_4 by ranks only: dim Soc_T = dim{x in R_T: x_i x in I_(T+w_i) all i} - dim I_T.
# {x : x_i x in I_U for all i} = preimage; its dimension = n_T - rank of the map R_T -> prod_i R_U_i / I_U_i.
# rank of that map = rank([stacked mult rows ; I_U rows blocks]) - sum_i rank(I_U_i)   (column-space argument)
soc = {}
for T in range(0, 15):
    src = monos(T); n = len(src)
    blocks = []; tot_I = 0; ncols = 0
    for i in range(len(xs)):
        U = T + wts[i]; dst = monos(U); di = {m: j for j, m in enumerate(dst)}
        blocks.append((i, dst, di)); ncols += len(dst); tot_I += I_rank[U]
    # build matrix with rows: for each source monomial the concatenated images; plus for each i the I_U rows padded
    rowsM = []
    for j, m in enumerate(src):
        v = [S.Zero] * ncols; off = 0
        for (i, dst, di) in blocks:
            mm = list(m); mm[i] += 1; v[off + di[tuple(mm)]] = S.One; off += len(dst)
        rowsM.append(v)
    off = 0
    for (i, dst, di) in blocks:
        for r_ in MAC[T + wts[i]][1]:
            v = [S.Zero] * ncols; v[off:off + len(dst)] = r_; rowsM.append(v)
        off += len(dst)
    rk = rank_K(rowsM, ncols)
    map_rank = rk - tot_I
    soc[T] = (n - map_rank) - I_rank[T]
print("d=4 socle dims by weight:", [soc[T] for T in range(15)])
check("d=4 socle series t^12 + t^13 + 2t^14 (type 4): apolarity Thm 4 row d=4, hilbert-betti (2)",
      [soc[T] for T in range(15)] == [0] * 12 + [1, 1, 2])
HA = sum(HB[T] * z**T for T in range(15))
rhs = 1 - z**8 - z**9 - z**10 - z**11 - z**12 + 2*z**15 + 2*z**16 + 3*z**17 + z**18 - z**19 - z**20 - 2*z**21
check("d=4 Euler numerator (4) of hilbert-betti matches the displayed Betti shifts (1,5,8,4)",
      expand((1 - z) * (1 - z**2) * (1 - z**4) * HA - rhs) == 0)

# ---- apolarity Theorem 1 at d = 4: dim Psi_4(T) = HF(T) with sigma_e, rho_e from OUR rows
qsv = xs[:-1]; wS = wts[:-1]
monosS = lambda T: monos_w(wS, T) if T >= 0 else []
def contraction(f, T):
    """matrix of f(D): (D_S)_T -> (D_S)_(T-wt f); q^a acts on X^[b] as X^[b-a] or 0"""
    P = f
    if P.is_zero: return None
    wf = sum(P.monoms()[0][i] * wS[i] for i in range(len(qsv)))
    src = monosS(T); dst = monosS(T - wf); di = {m: j for j, m in enumerate(dst)}
    M = [[S.Zero] * len(src) for _ in dst]
    for j, bm in enumerate(src):
        for am, cf in P.terms():
            df = tuple(bm[i] - am[i] for i in range(len(qsv)))
            if all(x_ >= 0 for x_ in df): M[di[df]][j] = M[di[df]][j] + cf
    return M
sig = {}; rho = {}
for e in rows:
    if e == 8: continue
    rem = reduce_mod_phi(rows[e]); parts = c_parts(rem)
    sig[e] = parts.get(0, Poly(0, *xs, domain=K)); rho[e] = parts.get(1, Poly(0, *xs, domain=K))
check("d=4 rows e>8 reduce mod phi to sigma_e + rho_e c (deg_c <= 1)", all(max(c_parts(reduce_mod_phi(rows[e])), default=0) <= 1 for e in sig))
psi = {}
for T in range(0, 20):
    nU = len(monosS(T)); nV = len(monosS(T - d)); conds = []
    for e in sig:
        for fU, fV in ((sig[e], rho[e]), (-hP * rho[e], sig[e] - ellP * rho[e])):
            MU = contraction(fU, T); MV = contraction(fV, T - d) if T >= d else None
            nr = max(len(MU) if MU else 0, len(MV) if MV else 0)
            for r_ in range(nr):
                rU = MU[r_] if (MU and r_ < len(MU)) else [S.Zero] * nU
                rV = MV[r_] if (MV and r_ < len(MV)) else [S.Zero] * nV
                conds.append(list(rU) + list(rV))
    ncol = nU + nV
    psi[T] = ncol - (rank_K(conds, ncol) if conds and ncol else 0)
print("d=4 dim Psi_4 by weight:", [psi[T] for T in range(20)])
check("d=4 apolarity Theorem 1: dim Psi_4(T) = HF(T), T = 0..19 (bijection Psi_d -> I_d^perp)", all(psi[T] == HF[T] for T in range(20)))

# ---- groebner Proposition 1 supports at d = 4 (nonzero in K = nonzero at both embeddings)
ok = True
for e in rows:
    ok &= rows[e].coeff_monomial(q1**e) != 0 and rows[e].coeff_monomial(q1**(e - d) * c) != 0
ok &= rows[8].coeff_monomial(c**2) != 0 and rows[12].coeff_monomial(c**3) != 0
check("d=4 Prop 1 supports: [q1^e]R_e, [q1^(e-4)c]R_e (e=8..12), [c^2]R_8, [c^3]R_12 nonzero", ok)
# Prop 2 at d=4: (I_4)_8 is one-dimensional, nothing below weight 8
check("d=4 Prop 2 input: dim (I_4)_8 = 1 and (I_4)_T = 0 for T < 8", I_rank[8] == 1 and all(I_rank[T] == 0 for T in range(8)))
print("time %.1f s" % (time.time() - t0), flush=True)

# ================================================================= d = 3, both rational roots
d = 3; u, zz = symbols('u z')
for lam3, name in ((Rational(-1, 4), "minus"), (Rational(1, 12), "plus")):
    check("d=3 lambda=%s solves the leading equation" % lam3, expand((6 - 8 * d) * lam3**2 - 3 * lam3 + Rational(3, 8)) == 0)
    rows3, xs3, wts3, units3, low3, high3 = build_rows(d, QQ.from_sympy(lam3), QQ)
    check("d=3 root %s: pivots nonzero, low and high coefficients vanish" % name,
          all(u_ != 0 for u_ in units3) and all(l == 0 for l in low3) and all(h_ == 0 for h_ in high3))
    q1_, c_ = xs3
    if name == "minus":
        gens = [expand(rows3[e].as_expr().subs({q1_: u, c_: zz - Rational(59, 1375) * u**3})) for e in (6, 7, 8)]
        G = groebner(gens, u, zz, order='grevlex', domain=QQ)
        Gt = groebner([u**7, u**3 * zz, u**2 * zz**2], u, zz, order='grevlex', domain=QQ)
        check("d=3 minus root: (R6,R7,R8) after z = c + 59/1375 u^3 equals (u^7, u^3 z, u^2 z^2) (Thm 2)", set(G.exprs) == set(Gt.exprs))
        check("d=3 minus root: every row vanishes on the z-axis u = 0 (positive dimension, exceptional family)", all(expand(g.subs(u, 0)) == 0 for g in gens))
    else:
        delta = Rational(3206051, 26097856); alpha = Rational(-3309635, 13048928); beta = Rational(10277733430975, 681098087796736)
        gens = [expand(rows3[e].as_expr().subs({q1_: u, c_: zz - delta * u**3})) for e in (6, 7, 8)]
        phi3 = zz**2 + alpha * u**3 * zz + beta * u**6
        G = groebner(gens, u, zz, order='grevlex', domain=QQ)
        Gt = groebner([phi3, u**4 * zz, u**8], u, zz, order='grevlex', domain=QQ)
        check("d=3 plus root: (R6,R7,R8) after the shift equals (phi, u^4 z, u^8) (Thm 3)", set(G.exprs) == set(Gt.exprs))
        lms = [Poly(g_, u, zz).monoms(order='grevlex')[0] for g_ in G.exprs]
        std = [(a_, b_) for a_ in range(12) for b_ in range(12) if not any(a_ >= m[0] and b_ >= m[1] for m in lms)]
        check("d=3 plus root: colength 12", len(std) == 12)
        socle = sorted(a_ + 3 * b_ for (a_, b_) in std if all(G.contains(expand(v * u**a_ * zz**b_)) for v in (u, zz)))
        print("d=3 plus root socle weights (standard monomials killed by u, z):", socle)
        check("d=3 plus root: socle weights 6 and 7, one each (Thm 3)", socle == [6, 7])

# ================================================================= controls
xx, cc = symbols('x c')
for dd in (4, 5, 7):
    phiH = cc**2 - xx**(2 * dd); fH = xx**(dd + 1) * (cc - xx**dd)
    rem = Poly(fH, cc).rem(Poly(phiH, cc)); sg = rem.coeff_monomial(1); rh = rem.coeff_monomial(cc)
    hH = -xx**(2 * dd); Tv = (-hH * rh, sg)
    check("hostile homogeneous control d=%d (groebner Sec 5): Delta = 0, quotient infinite via c = x^d, entry ideal (x^(d+1))" % dd,
          expand(sg * Tv[1] - rh * Tv[0]) == 0 and expand(phiH.subs(cc, xx**dd)) == 0 and expand(fH.subs(cc, xx**dd)) == 0
          and Poly(sg, xx).monoms()[0][0] == 2 * dd + 1 and Poly(rh, xx).monoms()[0][0] == dd + 1)
X, Y = symbols('X Y'); C = X**2 * Y * (Y + 1)**3; Dd = X * Y * (Y + 1)
check("Abhyankar weight-(1,0) control: dC^dD = C dx^dy", expand(C.diff(X) * Dd.diff(Y) - C.diff(Y) * Dd.diff(X) - C) == 0)
nfail = sum(1 for _, ok_ in PASS if not ok_)
print("ORACLE SUMMARY: %d PASS, %d FAIL, %.1f s" % (len(PASS) - nfail, nfail, time.time() - t0))
sys.exit(1 if nfail else 0)
