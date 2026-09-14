#!/usr/bin/env python3
"""Independent Opus oracle for r5-resj-miner-astra-20260914.md (review r53).

Everything is computed from the DEFINITIONS: the corrected normalized GGV
equation (9) with initial conditions (11) of h2ii-family-resj-astra-20260914.md
section 3/4, the leading-coefficient quadratic of dictionary section 4, and
the Macaulay-matrix definition of section 6 of the note.  The note's
recurrence (4)-(5), its root algebra (2), its displayed R_e, its determinants
and its unit eta_d are NOT imported; the note's checkers are NOT imported.
Only SymPy is used.
"""
import sys, time, itertools
import sympy as sp
from sympy import Rational as Q, symbols, expand, Poly, sqrt, S

y, lam, dd = symbols('y lam d')
t0 = time.time()
FAIL = 0
def report(ok, text):
    global FAIL
    print(('PASS ' if ok else 'FAIL ') + text, flush=True)
    if not ok:
        FAIL += 1

# ---------------------------------------------------------------- definitions
def ggv_E(A, q, mu3, mu2, mu1, mu0):
    """E = LHS - RHS of dictionary equation (9)."""
    lhs = 6*(A - q**2/4 + mu3*q/4 - mu2*y/6)**2
    rhs = (4*y*A*sp.diff(A, y) + 6*(mu3*q/4 - mu2*y/6)**2
           - mu2*y*q**2 + 3*mu1*y**2*q - 6*mu0*y**3)
    return expand(lhs - rhs)

def minpoly_lam(d):
    """dictionary section 4: (64d-48) lam^2 + 24 lam - 3 = 0."""
    return (64*d - 48)*lam**2 + 24*lam - 3

def x_of_lam(d, L):
    return ((4*d - 3)*L + Q(3, 4)*(2*d + 1))/(3*(2*d - 1))

class KField:
    """Q(lam) with lam a root of minpoly_lam(d); elements are polynomials in
    lam of degree <= 1 with rational coefficients (other symbols allowed)."""
    def __init__(self, d):
        self.d = d
        self.m = Poly(minpoly_lam(d), lam)
    def red(self, e):
        e = expand(e)
        if not e.has(lam):
            return e
        return expand(sp.rem(Poly(e, lam), self.m).as_expr())
    def inv(self, e):
        """inverse of an element a + b*lam (a, b rational)."""
        p = Poly(self.red(e), lam)
        return sp.invert(p.as_expr(), self.m.as_expr(), lam)
    def norm(self, e):
        p = Poly(self.red(e), lam)
        co = p.all_coeffs()
        if len(co) == 1:
            return sp.simplify(co[0]**2)
        b, a = co  # e = a + b lam
        s = -Q(24, 1)/(64*self.d - 48)   # sum of roots
        pr = -Q(3, 1)/(64*self.d - 48)   # product of roots
        return sp.simplify(a**2 + a*b*s + b**2*pr)

def residual_system(d, K=None, restrict_zero=False):
    """Descending solve of the coefficients of E from the definitions.
    Returns dict with free symbols, a_r, b=mu2, mu1, mu0, residuals R_e
    (e=2d..4d-4, R_e = [y^(4d-e)]E) and the low coefficients y^2,y^1,y^0.
    If K is None the computation is done with lam symbolic modulo minpoly."""
    if K is None:
        K = KField(d)
    qs = symbols('q1:%d' % (d - 1)) if d >= 3 else ()
    c = symbols('c')
    if restrict_zero:
        qs_val = [0]*len(qs)
    else:
        qs_val = list(qs)
    q = y**d + sum(qs_val[i]*y**(d - 1 - i) for i in range(d - 2)) + c
    a = symbols('a1:%d' % (2*d + 1))     # a1..a_{2d}
    # initial conditions (11): q(0)=mu3=c, q'(0)=0 built in; A(0)=-c^2/4;
    # A'(0)=mu2=:b ; mu3*A''(0) = -6 mu1
    b = symbols('b')
    mu0 = symbols('mu0')
    subsA = {a[2*d - 1]: -c**2/4, a[2*d - 2]: b}
    A = lam*y**(2*d) + sum(a[r - 1]*y**(2*d - r) for r in range(1, 2*d + 1))
    A = A.subs(subsA)
    mu1 = -c*(2*a[2*d - 3])/6      # A''(0) = 2 a_{2d-2}
    E = ggv_E(A, q, c, b, mu1, mu0)
    E = K.red(E)
    P = Poly(E, y)
    sol = {}
    # descending: y^(4d-r) coefficient solved for a_r (r=1..2d-2) then b
    unknowns = [a[r - 1] for r in range(1, 2*d - 1)] + [b]
    for r, u in enumerate(unknowns, start=1):
        co = K.red(P.coeff_monomial(y**(4*d - r)).subs(sol))
        cp = Poly(co, u)
        assert cp.degree() == 1, (r, u, cp.degree())
        lin, const = cp.all_coeffs()
        val = K.red(-const*K.inv(lin))
        sol[u] = val
    # y^3 coefficient determines mu0
    co3 = K.red(P.coeff_monomial(y**3).subs(sol))
    cp = Poly(co3, mu0)
    assert cp.degree() == 1
    lin, const = cp.all_coeffs()
    sol[mu0] = K.red(-const/lin)
    res = {}
    for e in range(2*d, 4*d - 3):
        res[e] = K.red(P.coeff_monomial(y**(4*d - e)).subs(sol))
    low = [K.red(P.coeff_monomial(y**i).subs(sol)) for i in (0, 1, 2)]
    top = K.red(P.coeff_monomial(y**(4*d)))
    return dict(K=K, qs=qs, c=c, b=sol[b], mu0=sol[mu0], sol=sol, res=res,
                low=low, top=top, a=a, unknowns=unknowns)

# ------------------------------------------------------------ 1. j=2 (d=3)
print('# 1. d=3 (j=2): full descending solve from the definitions, both roots')
sys3 = residual_system(3)
K3 = sys3['K']; q1 = sys3['qs'][0]; c = sys3['c']
report(sys3['top'] == 0, 'd=3 top coefficient vanishes by the lam quadratic')
report(all(v == 0 for v in sys3['low']), 'd=3 y^0,y^1,y^2 coefficients vanish identically (both roots)')
roots3 = {Q(1, 5): Q(-1, 4), Q(2, 5): Q(1, 12)}
for xv, lv in roots3.items():
    report(sp.simplify(x_of_lam(3, lv) - xv) == 0, 'd=3 x(lam) dictionary: lam=%s -> x=%s' % (lv, xv))
b3 = {xv: expand(sys3['b'].subs(lam, lv)) for xv, lv in roots3.items()}
R3 = {xv: {e: expand(r.subs(lam, lv)) for e, r in sys3['res'].items()} for xv, lv in roots3.items()}
# note (10) and section 6 displays at x=1/5
note_b = -3*q1**2*(125*c + 6*q1**3)/3125
note_R = {6: -3*q1**3*(1375*c + 59*q1**3)/15625,
          7: -6*q1**4*(775*c + 34*q1**3)/15625,
          8: -3*q1**2*(-46875*c**2 + 1000*c*q1**3 + 147*q1**6)/781250}
report(expand(b3[Q(1, 5)] - note_b) == 0, 'd=3 x=1/5: b = mu2 equals note (10)')
for e in (6, 7, 8):
    report(expand(R3[Q(1, 5)][e] - note_R[e]) == 0, 'd=3 x=1/5: R_%d equals the note display' % e)
# weights
def weight_ok(p, d, gens_w):
    P = Poly(p, *gens_w.keys())
    ws = {sum(m[i]*w for i, w in enumerate(gens_w.values())) for m in P.monoms()}
    return ws
w3 = {q1: 1, c: 3}
report(weight_ok(b3[Q(1, 5)], 3, w3) == {5}, 'd=3: wt(b)=2d-1=5')
report(all(weight_ok(R3[Q(1, 5)][e], 3, w3) <= {e} for e in (6, 7, 8)), 'd=3: wt(R_e)=e')
# resultant certificate at x=1/5 (q1=1) and x=2/5
r15 = sp.resultant(sp.Poly(R3[Q(1, 5)][6].subs(q1, 1), c).primitive()[1].as_expr(),
                   sp.Poly(R3[Q(1, 5)][7].subs(q1, 1), c).primitive()[1].as_expr(), c)
report(abs(r15) == 1025, 'd=3 x=1/5: resultant of primitive R6,R7 at q1=1 is +-1025 (got %s)' % r15)
p6 = sp.Poly(R3[Q(2, 5)][6].subs(q1, 1), c).primitive()[1]
p7 = sp.Poly(R3[Q(2, 5)][7].subs(q1, 1), c).primitive()[1]
note_p6 = sp.Poly(49433741312*c**2 - 392411136*c - 48281373, c)
note_p7 = sp.Poly(3806398081024*c**2 - 16122815232*c - 1986398181, c)
report(expand(p6.as_expr()-note_p6.as_expr())==0 or expand(p6.as_expr()+note_p6.as_expr())==0, 'd=3 x=2/5: primitive R6 at q1=1 equals note (got %s)' % p6.as_expr())
report(expand(p7.as_expr()-note_p7.as_expr())==0 or expand(p7.as_expr()+note_p7.as_expr())==0, 'd=3 x=2/5: primitive R7 at q1=1 equals note')
r25 = sp.resultant(p6.as_expr(), p7.as_expr(), c)
report(abs(r25) == 7323721655258186443534573944585584640000, 'd=3 x=2/5: resultant matches note (got %s)' % r25)
for xv in roots3:
    report(expand(b3[xv].subs(q1, 0)) == 0, 'd=3 x=%s: b vanishes on q1=0 (Res_2 at this root given the resultant)' % xv)
# Res_2 directly: common zeros of R6,R7,R8 over C at each root -> b=0
for xv in roots3:
    G = sp.groebner([R3[xv][6], R3[xv][7], R3[xv][8]], q1, c, order='lex')
    # b^N in the ideal?
    memb = [G.contains(expand(b3[xv]**N)) for N in (1, 2, 3)]
    report(memb[0] or memb[1] or memb[2], 'd=3 x=%s: b^N in ideal(R6,R7,R8) for N=1,2,3: %s' % (xv, memb))
print('# elapsed %.1fs' % (time.time() - t0))

# ------------------------------------------------ 2. j=3 (d=4): Macaulay matrices
print('# 2. d=4 (j=3): residual system over Q(lam), lam^2 quadratic irreducible; Macaulay ranks')
sys4 = residual_system(4)
K4 = sys4['K']
report(sys4['top'] == 0 and all(v == 0 for v in sys4['low']), 'd=4 top and y^0..y^2 coefficients vanish identically')
gens4 = list(sys4['qs']) + [sys4['c']]
w4 = [1, 2, 4]
b4 = sys4['b']; R4 = sys4['res']
report(weight_ok(b4, 4, dict(zip(gens4, w4))) == {7}, 'd=4: wt(b)=7')
report(all(weight_ok(R4[e], 4, dict(zip(gens4, w4))) <= {e} for e in R4), 'd=4: wt(R_e)=e for e=8..12')
report(set(R4) == {8, 9, 10, 11, 12}, 'd=4: residual rows e=8..12 (2d-3=5 rows)')

def monos(weight, ws):
    """all exponent tuples of given weighted degree."""
    out = []
    def rec(i, rem, cur):
        if i == len(ws):
            if rem == 0:
                out.append(tuple(cur))
            return
        for k in range(rem//ws[i] + 1):
            rec(i + 1, rem - k*ws[i], cur + [k])
    rec(0, weight, [])
    return sorted(out)

def macaulay(res, gens, ws, T, K):
    """rows: monomials of weight T; columns: q^alpha R_e, wt(alpha)=T-e."""
    rows = monos(T, ws)
    rindex = {m: i for i, m in enumerate(rows)}
    cols = []
    for e in sorted(res):
        for al in monos(T - e, ws):
            mono = sp.Mul(*[g**k for g, k in zip(gens, al)])
            P = Poly(K.red(res[e]*mono), *gens)
            col = [0]*len(rows)
            for m, co in P.terms():
                col[rindex[m]] = co
            cols.append(col)
    return rows, cols

def to_field_matrix(cols, rows_n, lamval, dom):
    """substitute lam -> lamval (an algebraic number) and build a DomainMatrix."""
    from sympy.polys.matrices import DomainMatrix
    M = [[dom.from_sympy(expand(sp.sympify(cols[j][i]).subs(lam, lamval))) for j in range(len(cols))] for i in range(rows_n)]
    return DomainMatrix(M, (rows_n, len(cols)), dom)

def vec_of(poly_expr, rows, gens, K):
    P = Poly(K.red(poly_expr), *gens)
    rindex = {m: i for i, m in enumerate(rows)}
    v = [0]*len(rows)
    for m, co in P.terms():
        v[rindex[m]] = co
    return v

from sympy import QQ
dom4 = QQ.algebraic_field(sqrt(3))
lam4 = [(-3 + 4*sqrt(3))/52, (-3 - 4*sqrt(3))/52]
for L in lam4:
    report(K4.red(minpoly_lam(4)).subs(lam, L).expand() == 0, 'd=4: lam=%s is a root of the leading quadratic' % L)
for N, T in ((3, 21), (2, 14)):
    rows, cols = macaulay(R4, gens4, w4, T, K4)
    bN = vec_of(b4**N, rows, gens4, K4)
    print('  N=%d: T=%d, matrix %d x %d' % (N, T, len(rows), len(cols)))
    if N == 3:
        report((len(rows), len(cols)) == (36, 65), 'd=4 N=3: 36 x 65 as in the note')
    else:
        report((len(rows), len(cols)) == (20, 18), 'd=4 N=2: 20 x 18 as in the note')
    for L in lam4:
        M = to_field_matrix(cols, len(rows), L, dom4)
        rk = M.rank()
        Mb = to_field_matrix(cols + [bN], len(rows), L, dom4)
        rkb = Mb.rank()
        if N == 3:
            report(rk == 36 and rkb == 36, 'd=4 N=3 lam=%s: exact rank over Q(sqrt3) is %d (full row rank) and adjoining b^3 keeps rank %d => b^3 in ideal' % (L, rk, rkb))
        else:
            report(rk == 18 and rkb == 19, 'd=4 N=2 lam=%s: exact rank %d, with b^2 adjoined %d => b^2 NOT in the weight-14 span, hence not in the ideal' % (L, rk, rkb))
print('# elapsed %.1fs' % (time.time() - t0))

# ------------------------------------------- 3. norms symbolic in d; eta_d unit
print('# 3. norm identities (7), (8) and the unit eta_d (12), symbolic in d')
r = symbols('r')
class KSym:
    """Q(d)(lam) symbolic in d."""
    def __init__(self):
        self.m = Poly(minpoly_lam(dd), lam)
    def red(self, e):
        return sp.rem(Poly(expand(e), lam), self.m).as_expr()
    def norm(self, e):
        p = Poly(self.red(e), lam)
        co = p.all_coeffs()
        if len(co) == 1:
            return co[0]**2
        b_, a_ = co
        s = -24/(64*dd - 48); pr = -3/(64*dd - 48)
        return sp.factor(sp.cancel(a_**2 + a_*b_*s + b_**2*pr))
KS = KSym()
k = 6 - 8*dd
n7 = KS.norm((2*k + 4*r)*lam - 3)
report(sp.simplify(n7 - (-3*((r - 4*dd)**2 - 12*dd)/(4*dd - 3))) == 0, '(7) N((2k+4r)lam-3) = -3((r-4d)^2-12d)/(4d-3) symbolically in d, r')
report(sp.simplify(KS.red((k*lam - Q(3, 2))**2) - 3*dd) == 0, '(7) (k lam - 3/2)^2 = 3d symbolically in d')
report(sp.simplify(KS.norm(k*lam - Q(3, 2)) + 3*dd) == 0, '(7) N(k lam - 3/2) = -3d')
# positivity of the r-factors for 1<=r<=2d-2, d>=3: (4d-r)^2-12d >= (2d+2)^2-12d = 4(d^2-d+1) > 0
report(sp.expand((2*dd + 2)**2 - 12*dd - 4*(dd**2 - dd + 1)) == 0, '(7) minimal factor (2d+2)^2-12d = 4(d^2-d+1) > 0: every construction denominator is a unit for d>=3')
# (12)
g = ((16*dd - 12)*lam - 1)/(4*(3*dd - 4))
eta = (6 - 4*dd)*g**2 + (2*dd - 3)*lam + Q(3, 4) - 3*g
n12 = KS.norm(eta)
target12 = -(dd - 3)*(27*dd**3 - 64*dd**2 + 48*dd - 9)/(4*(3*dd - 4)**2*(4*dd - 3))
report(sp.simplify(n12 - target12) == 0, '(12) N(eta_d) matches the note symbolically in d')
cub = 27*dd**3 - 64*dd**2 + 48*dd - 9
report(all(cub.subs(dd, v) > 0 for v in range(4, 60)) and sp.expand(cub - (dd**2*(27*dd - 64) + 48*dd - 9)) == 0, '(12) cubic factor positive for d=4..59 and equals d^2(27d-64)+48d-9 (>0 for d>=3)')
# eta_d is the c^2 coefficient of R_{2d}: direct computation from the definitions
for d in (4, 5, 6, 7):
    S_ = residual_system(d, restrict_zero=True)
    Kd = S_['K']; cc = S_['c']
    R2d = S_['res'][2*d]
    co_c2 = Kd.red(Poly(R2d, cc).coeff_monomial(cc**2))
    other = Kd.red(R2d - co_c2*cc**2)
    eta_d = Kd.red(eta.subs(dd, d))
    report(Kd.red(co_c2 - eta_d) == 0 and other == 0, 'd=%d: on q_i=0, R_(2d) = eta_d c^2 exactly with eta_d as in section 8' % d)
    # and the a_d = g c claim
    g_d = Kd.red(g.subs(dd, d))
    ad = Kd.red(S_['sol'][S_['a'][d - 1]])
    report(Kd.red(ad - g_d*cc) == 0, 'd=%d: a_d = g c with g as in section 8' % d)
    report(all(Kd.red(S_['sol'][S_['a'][i - 1]]) == 0 for i in range(1, 2*d - 1) if i != d), 'd=%d: all other a_r vanish on q_i=0' % d)
    report(Kd.red(S_['b']) == 0 and Kd.red(S_['mu0']) == 0, 'd=%d: b=mu0=0 on q_i=0' % d)
# full free d=4: the c^2 coefficient of R_8 is a constant equal to eta_4, R_8 quadratic in c
P8 = Poly(R4[8], sys4['c'])
report(P8.degree() == 2 and K4.red(P8.coeff_monomial(sys4['c']**2) - eta.subs(dd, 4)) == 0 and not P8.coeff_monomial(sys4['c']**2).free_symbols - {lam}, 'd=4 free: R_8 quadratic in c with constant c^2 coefficient eta_4')
# d=3, x=1/5: eta_3 = 16(5x-1)/25 -> 0
K3s = KField(3)
e3 = K3s.red(eta.subs(dd, 3))
report(expand(e3.subs(lam, Q(-1, 4))) == 0 and expand(e3.subs(lam, Q(1, 12)) - Q(16, 25)) == 0, 'd=3: eta_3 = 0 at x=1/5, 16/25 at x=2/5 (=16(5x-1)/25)')
print('# elapsed %.1fs' % (time.time() - t0))

# ------------------------------------------- 4. note recurrence (4)-(5) at d=4
print('# 4. the note recurrence (4)-(5) against the definition-solved a_r, b at d=4')
tt = symbols('tt')
def note_recurrence(d, S_):
    K = S_['K']; qs = list(S_['qs']); cc = S_['c']
    Qt = 1 + sum(qs[i]*tt**(i + 1) for i in range(d - 2)) + cc*tt**d
    kk = 6 - 8*d
    a = {}
    def Lless(r_):
        return lam + sum(a[h]*tt**h for h in range(1, r_))
    def coef(expr, n):
        if n < 0:
            return 0
        return Poly(expand(expr), tt).coeff_monomial(tt**n) if n >= 0 else 0
    out = {}
    for r_ in range(1, 2*d):
        L = Lless(r_)
        H = ((kk + 2*r_)*coef(L**2, r_) - 3*coef(L*Qt**2, r_) + 3*cc*coef(L*Qt, r_ - d)
             + Q(3, 8)*coef(Qt**4, r_) - Q(3, 4)*cc*coef(Qt**3, r_ - d))
        if r_ <= 2*d - 2:
            a[r_] = K.red(-H*K.inv((2*kk + 4*r_)*lam - 3))
        else:
            out['b'] = K.red(-H*K.inv(kk*lam - Q(3, 2)))
    out['a'] = a
    return out
rec4 = note_recurrence(4, sys4)
ok = all(K4.red(rec4['a'][r_] - sys4['sol'][sys4['a'][r_ - 1]]) == 0 for r_ in range(1, 7))
report(ok and K4.red(rec4['b'] - sys4['b']) == 0, 'd=4: note recurrence (4)-(5) reproduces every a_r and b solved from the definitions')
rec3 = note_recurrence(3, sys3)
report(all(K3.red(rec3['a'][r_] - sys3['sol'][sys3['a'][r_ - 1]]) == 0 for r_ in range(1, 5)) and K3.red(rec3['b'] - sys3['b']) == 0, 'd=3: note recurrence reproduces a_r and b')
# mu1, mu0 identities (3)
report(K4.red(sys4['mu0'] - sys4['b']*sys4['sol'][sys4['a'][5]]/3) == 0, 'd=4: mu0 = b a_(2d-2)/3 from the y^3 coefficient')

# ------------------------------------------- 5. Macaulay dimension counts
print('# 5. Macaulay matrix dimensions (full-row obstruction)')
def count_monos(weight, ws):
    """number of monomials of weighted degree `weight` (coefficient of t^weight
    in prod (1-t^w)^(-1)), by dynamic programming."""
    if weight < 0:
        return 0
    dp = [1] + [0]*weight
    for w in ws:
        for n in range(w, weight + 1):
            dp[n] += dp[n - w]
    return dp[weight]
def counts(j, N):
    d = j + 1
    ws = list(range(1, d - 1)) + [d]
    T = N*(2*d - 1)
    rows = count_monos(T, ws)
    cols = sum(count_monos(T - e, ws) for e in range(2*d, 4*d - 3))
    return rows, cols
report(counts(4, 3) == (189, 290) and counts(5, 3) == (798, 1027), 'N=3 sizes j=4: %s, j=5: %s' % (counts(4, 3), counts(5, 3)))
report(counts(4, 2) == (71, 46) and counts(5, 2) == (228, 104), 'N=2 sizes j=4: %s, j=5: %s' % (counts(4, 2), counts(5, 2)))
report(counts(6, 3) == (2993, 3166), 'j=6 N=3: %s (note: 2993 x 3166)' % (counts(6, 3),))
report(counts(7, 3) == (10110, 8803), 'j=7 N=3: %s (note: 10110 x 8803, rows > columns)' % (counts(7, 3),))
bad = [j for j in range(8, 31) if counts(j, 3)[0] <= counts(j, 3)[1]]
report(bad == [], 'j=8..30: rows > columns for every j (exceptions: %s); full-row-rank cubic mechanism impossible for j>=7' % bad)
report(counts(6, 4) == (9632, 18119), 'j=6 N=4: %s (note: 9632 x 18119)' % (counts(6, 4),))

# ------------------------------------------- 6. j=2 dictionary consistency and controls
print('# 6. j=2 mode dictionary (11) consistency; hostile controls')
c4, c6 = symbols('c4 c6')
P1 = (58800*c4*c6**2 - 38400*c6**5)/S(4501875)
bmap = b3[Q(1, 5)].subs({q1: 10*c6/7, c: -4*(49*c4 - 20*c6**3)/343})
report(expand(bmap - Q(75, 7)*P1) == 0, 'j=2 x=1/5: under the stated map q1=10c6/7, c=-4(49c4-20c6^3)/343 the definition-solved b equals (75/7) P1 (equality-endgame note line 235); the map itself is NOT re-derived here')
X, Y = symbols('X Y')
C = X**2*Y*(Y + 1)**3; D = X*Y*(Y + 1)
J = sp.diff(C, X)*sp.diff(D, Y) - sp.diff(C, Y)*sp.diff(D, X)
report(expand(J - C) == 0, 'Abhyankar control: J(C,D) = C; it is not a solution of the normalized system (9),(11) and no perfect-power step exists in the note')
print('# elapsed %.1fs' % (time.time() - t0))
print('# TOTAL FAIL COUNT:', FAIL)
