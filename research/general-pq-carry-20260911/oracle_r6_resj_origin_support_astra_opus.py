#!/usr/bin/env python3
"""Independent oracle for review r63b (r6-resj-origin-support-astra-20260915.md).

Built from the dictionary's definitions only (h2ii-family-resj-astra-20260914.md,
equation (9) with (11)): q monic of degree d, q'(0)=0, q(0)=c, A(0)=-c^2/4,
A'(0)=b, A''(0)=2a, mu3=c, mu2=b, mu1=-c a/3, mu0=b a/3.  Nothing is imported
from the note, its checker or T9's tables except the T9 Hilbert lists used as
comparison targets in part C.  SymPy only.
"""
import sys, time
import sympy as sp
from sympy import Rational as Q, symbols, expand, Poly, groebner

PASS = []
def check(name, ok, info=""):
    PASS.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("  [" + str(info) + "]" if info != "" else ""))

y = symbols('y')

def ggv_E(q, A, c, b, mu1, mu0):
    """Left minus right side of dictionary equation (9), B=q, mu3=c, mu2=b."""
    L = 6*(A - q**2/4 + c*q/4 - b*y/6)**2
    Rr = 4*y*A*sp.diff(A, y) + 6*(c*q/4 - b*y/6)**2 - b*y*q**2 + 3*mu1*y**2*q - 6*mu0*y**3
    return expand(L - Rr)

def quad(d, lam):
    return (64*d - 48)*lam**2 + 24*lam - 3

# ---------------------------------------------------------------- Part A
# c-axis specialization with symbolic d, via T = y^d (y d/dy acts as d T d/dT).
print("== Part A: c-axis row R_(2d) with symbolic d, from (9) directly")
T, c, lam, g, dd = symbols('T c lambda g d')
qT = T + c
AT = lam*T**2 + g*c*T - c**2/4
yAT = 2*dd*lam*T**2 + dd*g*c*T          # y*A'(y) written in T
E_T = expand(6*(AT - qT**2/4 + c*qT/4)**2 - (4*AT*yAT + 6*(c*qT/4)**2))
PE = Poly(E_T, T)
co = {k: expand(PE.coeff_monomial(T**k)) for k in range(5)}
check("A1 T^4 coefficient is the leading quadratic (scaled by -1/8)",
      expand(co[4] + quad(dd, lam)/8) == 0, co[4])
gsol = sp.solve(co[3], g)
check("A2 T^3 coefficient is linear in g with a unique solution", len(gsol) == 1)
g_my = sp.simplify(gsol[0])
print("   my g =", g_my)
# note's g: ((16d-12)lambda-1)/(4(3d-4)); compare modulo the quadratic
g_note = ((16*dd - 12)*lam - 1)/(4*(3*dd - 4))
diff_g = sp.together(g_my - g_note)
num_g = sp.numer(diff_g)
check("A3 my g equals the note's g modulo the leading quadratic",
      sp.rem(Poly(expand(num_g), lam), Poly(quad(dd, lam), lam)).is_zero)
eta_my = sp.together(co[2].subs(g, g_my)/c**2)
num_eta, den_eta = sp.fraction(eta_my)
qd = Poly(quad(dd, lam), lam, domain='QQ(d)')
den_inv = sp.invert(Poly(expand(den_eta), lam, domain='QQ(d)').as_expr(), qd.as_expr(), lam)
red = sp.rem(Poly(expand(num_eta*den_inv), lam, domain='QQ(d)'), qd)
e0, e1 = sp.simplify(red.coeff_monomial(1)), sp.simplify(red.coeff_monomial(lam))
print("   eta_d = e0 + e1*lambda in K_d:", sp.factor(e0), "+ (", sp.factor(e1), ")*lambda")
s12 = -24/(64*dd - 48); p12 = -3/(64*dd - 48)
norm_my = sp.factor(sp.together(e0**2 + e0*e1*s12 + e1**2*p12))
print("   Norm(eta_d) (mine) =", norm_my)
norm_note = -(dd - 3)*(27*dd**3 - 64*dd**2 + 48*dd - 9)/(4*(3*dd - 4)**2*(4*dd - 3))
check("A4 Norm(eta_d) equals the note's formula (4)", sp.simplify(norm_my - norm_note) == 0)
# note's eta_d expression, with my g, modulo the quadratic
eta_note = (6 - 4*dd)*g_note**2 + (2*dd - 3)*lam + Q(3, 4) - 3*g_note
dn = sp.numer(sp.together(eta_my - eta_note))
check("A5 my eta_d equals the note's eta_d expression modulo the quadratic",
      sp.rem(Poly(expand(dn), lam), Poly(quad(dd, lam), lam)).is_zero)
cub = 27*dd**3 - 64*dd**2 + 48*dd - 9
check("A6 cubic 27d^3-64d^2+48d-9 positive for d>=4 (value at 4 and derivative sign)",
      cub.subs(dd, 4) > 0 and all(sp.diff(cub, dd).subs(dd, k) > 0 for k in range(4, 40))
      and all(cub.subs(dd, k) > 0 for k in range(4, 200)), cub.subs(dd, 4))
check("A7 Norm(eta_3) = 0 (the d=3 exception) and Norm(eta_d) != 0 for 4<=d<=60",
      norm_note.subs(dd, 3) == 0 and all(norm_note.subs(dd, k) != 0 for k in range(4, 61)))

# ---------------------------------------------------------------- Part B
# Descending construction of the residual rows at fixed d from (9),(11) alone.
print("== Part B: residual rows at fixed d, both roots (lambda symbolic mod its quadratic)")

def rows_at(d, lam_val=None, restrict=None):
    """Return (qvars, rows dict e->poly, b, a) for degree d.
    lam_val: None (work in K_d = Q[lam]/(quad)) or a rational root (d=3).
    restrict: dict of variables to set to zero before the solve (a coordinate stratum)."""
    qs = symbols('q1:%d' % (d - 1))          # q1..q_(d-2), weight r
    cc = symbols('c')
    a_ = symbols('a1:%d' % (2*d))            # a1..a_(2d-1), weight k
    lm = symbols('lambda')
    qpoly = y**d + sum(qs[r-1]*y**(d-r) for r in range(1, d-1)) + cc
    Apoly = lm*y**(2*d) + sum(a_[k-1]*y**(2*d-k) for k in range(1, 2*d)) - cc**2/4
    if restrict:
        qpoly = qpoly.subs(restrict)
    b = a_[2*d-2]; a = a_[2*d-3]
    E = ggv_E(qpoly, Apoly, cc, b, -cc*a/3, b*a/3)
    PE = Poly(E, y)
    qd = quad(d, lm)
    def reduce(expr):
        if lam_val is not None:
            return expand(expr.subs(lm, lam_val))
        return sp.rem(Poly(expand(expr), lm), Poly(qd, lm)).as_expr()
    sol = {}
    top = reduce(PE.coeff_monomial(y**(4*d)))
    if lam_val is None:
        assert top == 0
    else:
        assert top == 0, top
    for k in range(1, 2*d):
        ck = PE.coeff_monomial(y**(4*d-k)).subs(sol)
        ck = expand(ck)
        lin = Poly(ck, a_[k-1])
        assert lin.degree() == 1, (d, k, lin.degree())
        piv, rest = lin.coeff_monomial(a_[k-1]), lin.coeff_monomial(1)
        piv = reduce(piv)
        # pivot must be a unit of K_d: invert modulo the quadratic
        if lam_val is None:
            inv = sp.invert(piv, qd, lm)
        else:
            assert piv != 0; inv = 1/piv
        sol[a_[k-1]] = reduce(-rest*inv)
    rows = {}
    for e in range(2*d, 4*d-3):
        rows[e] = reduce(PE.coeff_monomial(y**(4*d-e)).subs(sol))
    low = [reduce(PE.coeff_monomial(y**j).subs(sol)) for j in range(4)]
    return qs, cc, rows, reduce(b.subs(sol)), reduce(a.subs(sol)), low, sol, lm

t0 = time.time()
for d in (3, 4, 5):
    qs, cc, rows, b, a, low, sol, lm = rows_at(d)
    check("B0 d=%d: coefficients y^0..y^3 vanish identically after (11) (no hidden rows)" % d,
          all(l == 0 for l in low))
    # weight homogeneity of rows and of b (wt q_r = r, wt c = d)
    wts = {qs[r-1]: r for r in range(1, d-1)}; wts[cc] = d
    def is_hom(f, e):
        if f == 0: return True
        P = Poly(f, *list(wts))
        return all(sum(m[i]*wts[v] for i, v in enumerate(P.gens)) == e for m in P.monoms())
    check("B1 d=%d: R_e homogeneous of weight e, b of weight 2d-1" % d,
          all(is_hom(rows[e], e) for e in rows) and is_hom(b, 2*d-1))
    # c-axis: R_(2d) restricted equals my eta_d c^2 (Part A) in K_d
    zero_q = {v: 0 for v in qs}
    r2d_axis = expand(rows[2*d].subs(zero_q))
    eta_here = expand((e0 + e1*lm).subs(dd, d))
    diffc = sp.rem(Poly(expand(r2d_axis - eta_here*cc**2), lm), Poly(quad(d, lm), lm))
    check("B2 d=%d: R_(2d)|c-axis = eta_d c^2 with eta_d of Part A" % d, diffc.is_zero)
    check("B3 d=%d: b and a vanish on the c-axis" % d,
          expand(b.subs(zero_q)) == 0 and expand(a.subs(zero_q)) == 0)
    if d == 3:
        # the exception: at lambda=-1/4 every row vanishes on the c-axis; at 1/12 not
        allz = all(expand(rows[e].subs(zero_q).subs(lm, -Q(1, 4))) == 0 for e in rows)
        some = any(expand(rows[e].subs(zero_q).subs(lm, Q(1, 12))) != 0 for e in rows)
        check("B4 d=3: c-axis is in V(I_3) at lambda=-1/4 and not at lambda=1/12", allz and some)
    # single-axis restrictions (Corollary 3 and the resonant axes, for information)
    for r in range(1, d-1):
        keep = {v: 0 for v in qs if v != qs[r-1]}; keep[cc] = 0
        res = {e: expand(rows[e].subs(keep)) for e in rows}
        nz = [e for e in res if res[e] != 0]
        resonant = ((2*d-1) % r == 0)
        # nonzero restricted row as unit * q_r^(e/r) in BOTH factors? check norm of scalar
        units = []
        for e in nz:
            sc = expand(res[e]/qs[r-1]**(e//r))
            sc_p = Poly(sc, lm)
            n0, n1 = sc_p.coeff_monomial(1), sc_p.coeff_monomial(lm)
            s12 = Q(-24, 64*d-48); p12 = Q(-3, 64*d-48)
            units.append((e, n0**2 + n0*n1*s12 + n1**2*p12 != 0))
        print("   d=%d axis q%d (%s): nonzero restricted rows at weights %s; unit scalars %s"
              % (d, r, "resonant" if resonant else "nonresonant", nz, [u for u in units if u[1]]))
        if not resonant:
            check("B5 d=%d axis q%d: some restricted row nonzero with unit scalar (Thm 2(ii)/Cor 3)" % (d, r),
                  any(u[1] for u in units))
print("   part B time %.1fs" % (time.time() - t0))

# B6: mixed supports, rows built directly on the stratum (restriction commutes with the
# unit-pivot solve), torus emptiness decided by a Groebner basis with 1 - z*prod(S).
print("== Part B6: mixed maximal supports (Theorem 2(ii) beyond single axes)")
z = symbols('z')
def torus_empty(d, S_idx, timeout_note=""):
    qs_all = symbols('q1:%d' % (d - 1)); cc = symbols('c'); lm = symbols('lambda')
    restrict = {v: 0 for i, v in enumerate(qs_all, start=1) if i not in S_idx}
    restrict[cc] = 0
    qs, cc_, rows, b, a, low, sol, lm = rows_at(d, restrict=restrict)
    # rows now live in the S variables (others were set to zero before solving); also set c=0
    R = [expand(rows[e].subs(restrict)) for e in rows]
    R = [r for r in R if r != 0]
    Sv = [qs_all[i-1] for i in S_idx]
    bS = expand(b.subs(restrict))
    G = groebner(R + [quad(d, lm), 1 - z*sp.prod(Sv)], *Sv, lm, z, order='grevlex')
    return list(G.exprs) == [1], bS, len(R)
t0 = time.time()
for d, S in ((6, (2, 4)), (5, (2, 3)), (4, (1, 2)), (6, (3,)), (6, (2, 3))):
    p = 2*d - 1
    # monoid membership of p in <S>
    reach = {0}
    for _ in range(p):
        reach |= {x + s for x in reach for s in S if x + s <= p}
    resonant = p in reach
    empty, bS, nR = torus_empty(d, S)
    tag = "resonant" if resonant else "nonresonant (covered by Thm 2(ii))"
    print("   d=%d S=%s [%s]: restricted b == 0: %s; %d nonzero rows; torus empty (exact GB): %s  (%.1fs)"
          % (d, S, tag, bS == 0, nR, empty, time.time() - t0))
    if not resonant:
        check("B6 d=%d S=%s: restricted b vanishes identically and no torus zero" % (d, S), bS == 0 and empty)
    else:
        check("B6 d=%d S=%s (resonant, not covered by the note): torus empty at fixed d" % (d, S), empty)

# ---------------------------------------------------------------- Part C
# The Koszul Euler series F_d and its positive truncation, exact integer arithmetic.
print("== Part C: [F_d]_+ arithmetic (independent implementation, integer series)")
def series_mul(a, f, N):
    out = [0]*(N+1)
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j, fj in enumerate(f):
            if i + j > N: break
            out[i+j] += ai*fj
    return out
def inv_one_minus(power, N):
    s = [0]*(N+1)
    for k in range(0, N+1, power): s[k] = 1
    return s
def F_series(d, N):
    s = [1] + [0]*N
    for r in list(range(1, d-1)) + [d]:
        s = series_mul(s, inv_one_minus(r, N), N)
    for e in range(2*d, 4*d-3):
        f = [0]*(N+1); f[0] = 1; f[e] = -1
        s = series_mul(s, f, N)
    return s
def trunc_plus(s):
    out = []
    for v in s:
        if v <= 0: break
        out.append(v)
    return out
T9 = {4: [1,1,2,2,4,4,6,6,8,7,8,6,6,3,2],
      5: [1,1,2,3,4,6,8,10,13,16,19,22,25,27,29,30,29,28,25,20,14,6],
      6: [1,1,2,3,5,6,10,12,17,21,28,33,43,49,60,68,80,87,100,105,115,118,124,120,121,109,100,80,61,29,1],
      7: [1,1,2,3,5,7,10,14,19,25,33,42,54,67,83,101,122,145,171,199,230,262,296,330,365,399,431,460,485,504,516,519,512,493,460,413,349,269,170,54]}
fp = {}
for d in range(3, 10):
    s = F_series(d, 140)
    tp = trunc_plus(s)
    top = len(tp) - 1
    fp[d] = (top, sum(tp), tp[-1], s[top+1])
    print("   d=%d: top weight %d, colength %d, HF(top) %d, next coefficient %d" % ((d,) + fp[d]))
for d in (4, 5, 6, 7):
    check("C1 d=%d: [F_d]_+ equals T9's mod-p Hilbert list coefficientwise" % d, trunc_plus(F_series(d, 140)) == T9[d])
check("C2 d=8 prediction (49, 43133, 468, -8) reproduced", fp[8] == (49, 43133, 468, -8))
check("C3 d=9 prediction (61, 215702, 1228, -844) reproduced", fp[9] == (61, 215702, 1228, -844))
check("C4 d=8 arithmetic matches the controller's cluster result 49 / 43133 / 468 (as quoted in the packet)",
      fp[8][:3] == (49, 43133, 468))

# ---------------------------------------------------------------- Part D
# Theorem 4: exact partition counts, g(d), and the inequalities used.
print("== Part D: counting bound g(d) (Theorem 4), exact integers")
import math
from functools import lru_cache
def partitions_parts_le(k, N):
    P = [1] + [0]*N
    for part in range(1, k+1):
        for n in range(part, N+1): P[n] += P[n-part]
    return P
def p_all(N):
    return partitions_parts_le(N, N)
def rows_cols(d, N):
    P = partitions_parts_le(d-2, N)
    Pd = lambda n: P[n] if n >= 0 else 0
    rows = [Pd(t) + Pd(t-d) for t in range(N+1)]
    cols = [sum(Pd(t-e) + Pd(t-d-e) for e in range(2*d+1, 4*d-3)) for t in range(N+1)]
    return rows, cols
def g_of(d):
    N = 60*d
    rows, cols = rows_cols(d, N)
    pos = [t for t in range(N+1) if rows[t] > cols[t]]
    assert pos[-1] < N - 5*d, "search window too small"
    return pos[-1]
gs = {d: g_of(d) for d in range(4, 13)}
print("   g(d), d=4..12:", [gs[d] for d in range(4, 13)])
check("D1 g(d) for d=4..12 equals T9's table 14 21 29 38 48 58 70 82 94", [gs[d] for d in range(4, 13)] == [14,21,29,38,48,58,70,82,94])
pa = p_all(400)
ok = True
for d in range(4, 30):
    P = partitions_parts_le(d-2, 400)
    for n in range(0, 400):
        lhs = pa[n] - P[n]
        rhs = n*pa[n-d+1] if n-d+1 >= 0 else 0
        if not (0 <= lhs <= rhs): ok = False
check("D2 0 <= p(n)-P_d(n) <= n p(n-d+1) for d<=29, n<400", ok)
ok = True
for d in range(4, 200):
    n = int(math.floor(d*d/(4*math.log(d)**2)))
    rows, cols = rows_cols(d, n)
    if not rows[n] > cols[n]: ok = False; print("   fails at d", d, n)
check("D3 rows_d(n) > cols_d(n) at n=floor(d^2/(4 log^2 d)) for 4<=d<200 (kappa=1/4)", ok)
thr = {}
for N in (2, 3, 4, 5):
    first_ok = None; ok = True
    for d in range(4, 160):
        n = N*(2*d-1)
        rows, cols = rows_cols(d, n)
        if rows[n] > cols[n]:
            if first_ok is None: first_ok = d
        else:
            if first_ok is not None: ok = False
    thr[N] = (first_ok, ok)
print("   weight N(2d-1) not spanned by counting from d0(N) on, up to d=159:", thr)
ok = all(v[1] for v in thr.values())
check("D4 for N=2..5 rows_d(N(2d-1)) > cols_d(N(2d-1)) holds for all d0(N)<=d<160 (finite evidence for the asymptotic claim)", ok)

# ---------------------------------------------------------------- Part E
# What the fingerprint is: Hilbert functions and Koszul homology from my own rows.
print("== Part E: Hilbert functions of B_d and Koszul homology, from the rows of Part B")
def hilb_exact_d3(lam_val, N=25):
    qs, cc, rows, b, a, low, sol, lm = rows_at(3, lam_val=lam_val)
    G = groebner([rows[e] for e in rows], qs[0], cc, order='grevlex')
    lead = [Poly(gg, qs[0], cc).monoms(order='grevlex')[0] for gg in G.exprs]
    hf = []
    for n in range(N+1):
        cnt = 0
        for i in range(n+1):
            j, rem = divmod(n - i, 3)
            if rem: continue
            if not any(i >= l[0] and j >= l[1] for l in lead): cnt += 1
        hf.append(cnt)
    return hf
h_m = hilb_exact_d3(-Q(1, 4)); h_p = hilb_exact_d3(Q(1, 12))
F3 = trunc_plus(F_series(3, 40))
print("   d=3 exact HF at lambda=-1/4:", h_m); print("   d=3 exact HF at lambda= 1/12:", h_p); print("   [F_3]_+ =", F3)
check("E1 d=3: the fingerprint FAILS at lambda=-1/4 (B_3 not Artinian: HF nonzero at weights 24, 25) while agreeing with [F_3]_+ up to the socle weight 7",
      h_m[24] > 0 and h_m[25] > 0 and h_m[:8] == F3)
check("E1b d=3: at lambda=1/12 B_3 is Artinian; HF vs [F_3]_+ : %s" % (h_p[:len(F3)+2] == F3 + [0, 0]), h_p[20:] == [0]*6)

# modular linear algebra (sparse Gaussian elimination mod p)
def rank_mod(rows_sparse, p):
    pivots = {}
    rk = 0
    for row in rows_sparse:
        r = dict(row)
        while r:
            col = min(r)
            if col in pivots:
                prow, = [pivots[col]]
                f = r[col]
                for k2, v2 in prow.items():
                    r[k2] = (r.get(k2, 0) - f*v2) % p
                    if r[k2] == 0: del r[k2]
            else:
                inv = pow(r[col], -1, p)
                r = {k2: (v2*inv) % p for k2, v2 in r.items()}
                pivots[col] = r; rk += 1
                break
    return rk
def monomials_of_weight(wts, n):
    """all exponent tuples with sum e_i*w_i == n"""
    out = []
    def rec(i, rem, cur):
        if i == len(wts):
            if rem == 0: out.append(tuple(cur))
            return
        for k in range(rem//wts[i] + 1):
            cur.append(k); rec(i+1, rem - k*wts[i], cur); cur.pop()
    rec(0, n, [])
    return out
def modular_rows(d, p):
    qs, cc, rows, b, a, low, sol, lm = rows_at(d)
    gens = list(qs) + [cc]; wts = [i for i in range(1, d-1)] + [d]
    lam_roots = sp.ntheory.residue_ntheory.sqrt_mod(24*24 + 4*(64*d-48)*3, p, all_roots=True)
    inv2a = pow(2*(64*d-48), -1, p)
    lroots = [((-24 + s) * inv2a) % p for s in lam_roots]
    out = []
    for lr in lroots:
        R = {}
        for e in rows:
            P = Poly(rows[e].subs(lm, lr), *gens)
            R[e] = {m: int(sp.Rational(cf).p * pow(int(sp.Rational(cf).q), -1, p)) % p for m, cf in zip(P.monoms(), P.coeffs())}
        out.append((lr, R))
    return gens, wts, out
def hf_mod(d, p, N):
    gens, wts, roots = modular_rows(d, p)
    res = []
    for lr, R in roots:
        hf = []; h1 = []; h2 = []
        es = sorted(R)
        for n in range(N+1):
            mons_n = monomials_of_weight(wts, n); idx = {m: i for i, m in enumerate(mons_n)}
            # d1: K_1 -> K_0
            d1rows = []
            for e in es:
                for m in monomials_of_weight(wts, n - e) if n >= e else []:
                    d1rows.append({idx[tuple(a+b for a, b in zip(m, mm))]: cf for mm, cf in R[e].items()})
            rk1 = rank_mod(d1rows, p)
            hf.append(len(mons_n) - rk1)
            # d2: K_2 -> K_1 ; basis of K_1 in weight n indexed by (e, monomial of weight n-e)
            k1idx = {}
            for e in es:
                for m in (monomials_of_weight(wts, n - e) if n >= e else []):
                    k1idx[(e, m)] = len(k1idx)
            d2rows = []
            pairs = [(e, f) for i, e in enumerate(es) for f in es[i+1:] if n >= e + f]
            for e, f in pairs:
                for m in monomials_of_weight(wts, n - e - f):
                    row = {}
                    for mm, cf in R[e].items():   # R_e * u_f
                        key = (f, tuple(a+b for a, b in zip(m, mm))); row[k1idx[key]] = (row.get(k1idx[key], 0) + cf) % p
                    for mm, cf in R[f].items():   # - R_f * u_e
                        key = (e, tuple(a+b for a, b in zip(m, mm))); row[k1idx[key]] = (row.get(k1idx[key], 0) - cf) % p
                    d2rows.append({k: v for k, v in row.items() if v})
            rk2 = rank_mod(d2rows, p)
            dimK1 = len(k1idx); dimK2 = len(d2rows)
            h1.append(dimK1 - rk1 - rk2)
            # d3 : K_3 -> K_2 (only needed when triples fit)
            triples = [(e, f, g_) for i, e in enumerate(es) for j, f in enumerate(es[i+1:], start=i+1) for g_ in es[j+1:] if n >= e+f+g_]
            dimK3 = sum(len(monomials_of_weight(wts, n - sum(t))) for t in triples)
            rk3 = None
            if dimK3 == 0:
                h2.append(dimK2 - rk2)
            else:
                h2.append(None)  # not computed (beyond the weights of interest)
        res.append((lr, hf, h1, h2))
    return res
p = 30071
for d, N in ((4, 20), (5, 24)):
    t0 = time.time()
    out = hf_mod(d, p, N)
    Fd = trunc_plus(F_series(d, 60))
    for lr, hf, h1, h2 in out:
        print("   d=%d root %d mod %d: HF   =" % (d, lr, p), hf)
        print("                          h1(K)=", h1)
        print("                          h2(K)=", h2)
        check("E2 d=%d root %d: mod-p HF equals [F_d]_+ (my rows, my linear algebra)" % (d, lr), hf[:len(Fd)] == Fd and all(v == 0 for v in hf[len(Fd):]))
        check("E3 d=%d root %d: Koszul H_1 vanishes in every weight <= s(d)=%d, and is nonzero at s(d)+1" % (d, lr, len(Fd)-1),
              all(v == 0 for v in h1[:len(Fd)]) and h1[len(Fd)] > 0)
    print("   (%.1fs)" % (time.time() - t0))

# ---------------------------------------------------------------- Part F
print("== Part F: Abhyankar control and the square-form step")
X, Y = symbols('x y')
Cc = X**2*Y*(Y+1)**3; Dd = X*Y*(Y+1)
J = expand(sp.diff(Cc, X)*sp.diff(Dd, Y) - sp.diff(Cc, Y)*sp.diff(Dd, X))
check("F1 Abhyankar: J(C,D) = C", expand(J - Cc) == 0)
# the note's only perfect-power step is (5): with b=c=0 (mu1=mu0=0) E is 3/8 (q^2-4A)^2 - 4 y A A'
qq, AA = sp.Function('q')(y), sp.Function('A')(y)
E0 = ggv_E(qq, AA, 0, 0, 0, 0)
check("F2 at b=c=0 equation (9) is (3/8)(q^2-4A)^2 - 4 y A A' (square form used in Thm 2(ii))",
      sp.simplify(E0 - (Q(3, 8)*(qq**2 - 4*AA)**2 - 4*y*AA*sp.diff(AA, y))) == 0)
bb = symbols('b')
E1 = ggv_E(qq, AA, 0, bb, 0, 0)
check("F3 with b != 0 (c=0) the equation is not of that square form (extra terms linear in b)",
      sp.simplify(sp.diff(E1, bb).subs(bb, 0)) != 0)
print("== SUMMARY: %d PASS, %d FAIL" % (sum(PASS), len(PASS) - sum(PASS)))
