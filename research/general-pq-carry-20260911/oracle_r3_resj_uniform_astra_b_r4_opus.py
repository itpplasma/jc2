#!/usr/bin/env python3
"""Independent Opus oracle for the Round-4 appends of C2 section 4 (all-contact
exclusion, mixed-contact budget) and C1 section 3 (mixed-contact compression).
Everything is computed from the printed definitions: E from parent (1) at c=0,
local series solved from E=0 itself, U by modular inversion, A=CP/(4D) from the
identity 4A(1-2yT)=C. Nothing is taken from the notes' derived formulas except
as the target of a comparison."""
import random, sys, time
from fractions import Fraction
import sympy as sp

y, m, b, B, P, D, q, a, k, th, d = sp.symbols('y m b B P D q a k theta d')
T0 = time.time()
RES = []
def rep(name, ok):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name, flush=True)

def E_of(A, qq, mm, bb):
    """Parent (1) at c=0 (mu1=mu0=0), B_=mq/4-by/6."""
    Bp = mm*qq/4 - bb*y/6
    return sp.expand(6*(A - qq**2/4 + Bp)**2 - 4*y*A*sp.diff(A, y) - 6*Bp**2 + bb*y*qq**2)

random.seed(20260914)
def rr(lo=-6, hi=6, nz=True):
    while True:
        v = random.randint(lo, hi)
        if v != 0 or not nz:
            return sp.Integer(v)

# ---------------------------------------------------------------- O1: E structure
Af, qf, Bf, Pf, Df = [sp.Function(n)(y) for n in 'A q B P D'.split()]
E1 = E_of(Af, qf, m, b)
Cc = qf**2 - 2*m*qf + 4*b*y
Ll = 3*qf**2 - 3*m*qf + 2*b*y
Mm = 4*y*sp.diff(Af, y) - 6*Af + Ll
rep('O1 E = (3/8) q^2 C - A M  (V-AM form, from parent (1))',
    sp.expand(E1 - (sp.Rational(3, 8)*qf**2*Cc - Af*Mm)) == 0)

# ---------------------------------------------------------------- O2: syzygy
E2 = E_of(Bf*Pf/4, qf, m, b)
K0 = 2*y*Pf*sp.diff(Bf*Pf, y) - 3*Bf*Pf**2 + 2*Ll*Pf - 3*qf**2*Df
rep('O2 syzygy 8E + B K0 = 3 q^2 (C - B D) for abstract B,P,q,D (A=BP/4)',
    sp.expand(8*E2 + Bf*K0 - 3*qf**2*(Cc - Bf*Df)) == 0)

# ---------------------------------------------------------------- O3: contact series solved from E=0
def contact_series(qq, mm, bb, alpha, e, order):
    """Solve E=0 order by order at y=alpha+t for A = 3q^2/4 + delta with the
    contact branch delta = O(t^1), d_1 = 0 imposed by the equation itself."""
    t = sp.symbols('t')
    qt = sp.expand(qq.subs(y, alpha + t))
    ds = sp.symbols('d1:%d' % (order + 1))
    delta = sum(ds[i]*t**(i + 1) for i in range(order))
    A = sp.expand(3*qt**2/4 + delta)
    Bp = mm*qt/4 - bb*(alpha + t)/6
    Et = sp.expand(6*(A - qt**2/4 + Bp)**2 - 4*(alpha + t)*A*sp.diff(A, t) - 6*Bp**2 + bb*(alpha + t)*qt**2)
    sol = {}
    for i in range(1, order + 1):
        ci = sp.Poly(Et, t).coeff_monomial(t**i).subs(sol)
        s = sp.solve(sp.Eq(ci, 0), ds[i - 1])
        # contact branch: pick the root with d_i determined linearly; at i=1 choose 0
        s = [v for v in s if not (i == 1 and v != 0)]
        assert len(s) == 1, (i, s)
        sol[ds[i - 1]] = s[0]
    return t, qt, sp.expand(delta.subs(sol))

for e in (1, 2, 3):
    for mm in (0, rr()):
        alpha = rr()
        # q = (y-alpha)^e * G with q(0)=m, q'(0)=0 enforced through G
        g1, g0 = sp.symbols('g1 g0')
        G = y**3 + rr()*y**2 + g1*y + g0
        qq = sp.expand((y - alpha)**e*G)
        cond = sp.solve([qq.subs(y, 0) - mm, sp.diff(qq, y).subs(y, 0)], [g1, g0])
        qq = sp.expand(qq.subs(cond))
        assert qq.subs(y, 0) == mm and sp.diff(qq, y).subs(y, 0) == 0
        bb = rr()
        t, qt, delta = contact_series(qq, mm, bb, alpha, e, 4*e + 2)
        ordd = min(sp.Poly(delta, t).monoms())[0] if delta != 0 else 99
        target = sp.expand((3*qt**3*(mm + qt - 3*(alpha + t)*sp.diff(qt, t))/(4*bb*(alpha + t))).series(t, 0, 4*e).removeO())
        diff = sp.expand(delta - target)
        odiff = min(sp.Poly(diff, t).monoms())[0] if diff != 0 else 99
        tag = 'e=%d m%s' % (e, '=0' if mm == 0 else '!=0')
        rep('O3 contact series from E=0: delta = 3q^3(m+q-3yq\')/(4by) + O(t^4e) ' + tag, odiff >= 4*e)
        if mm == 0:
            rep('O3 ord delta = 4e-1 exactly (Lemma 4.1 (8)) ' + tag, ordd == 4*e - 1)
            t2 = sp.expand((-9*qt**3*sp.diff(qt, t)/(4*bb)))
            dd = sp.expand(delta - t2)
            od2 = min(sp.Poly(dd, t).monoms())[0] if dd != 0 else 99
            rep('O3 delta = -9 q^3 q\'/(4b) + O(t^4e) ' + tag, od2 >= 4*e)
        else:
            rep('O3 ord delta >= 3e (Lemma 4.1 m!=0) ' + tag, ordd >= 3*e)

# ---------------------------------------------------------------- O4: marked-origin coefficient, m=0
for kk in (2, 3, 4, 5):
    n = 2*kk - 1
    hs = sp.symbols('h0:%d' % (kk + 2))
    H = sum(hs[i]*y**i for i in range(kk + 2))
    qq = sp.expand(y**kk*H)
    us = sp.symbols('u0:%d' % (n + 3))
    # generic U = b + sum_{i>=1} u_i y^i, then check triangularity and the y^n row
    U = b + sum(us[i]*y**i for i in range(1, n + 3))
    Ey2 = sp.expand(sp.cancel(E_of(sp.expand(y*U), qq, 0, b)/y**2))
    Pe = sp.Poly(Ey2, y)
    ok = True
    for i in range(1, n):
        ci = sp.expand(Pe.coeff_monomial(y**i))
        # new coefficient u_i enters with factor (2-4i) b; everything else is in u_{<i}
        ok &= sp.expand(sp.diff(ci, us[i]) - (2 - 4*i)*b) == 0
        ok &= all(sp.diff(ci, us[j]) == 0 for j in range(i + 1, n + 3))
    rep('O4 rows 1..2k-2 of E/y^2 are triangular with factor (2-4i)b  k=%d' % kk, ok)
    cn = sp.expand(Pe.coeff_monomial(y**n).subs({us[i]: 0 for i in range(1, n)}))
    rep('O4 [y^(2k-1)](E/y^2) = (2-4n) b u_n - (3/2) b h0^2  k=%d' % kk,
        sp.expand(cn - ((2 - 4*n)*b*us[n] - sp.Rational(3, 2)*b*hs[0]**2)) == 0)
    un = sp.solve(cn, us[n])[0]
    rep('O4 [y^n]U = -3 h0^2/(4(4k-3))  k=%d' % kk, sp.simplify(un + 3*hs[0]**2/(4*(4*kk - 3))) == 0)
    # F = U - 3 q^2/(4y); [y^(2k-2)]F' = (2k-1)[y^(2k-1)]F ; (11): F' = kappa q^2/y^2 => kappa h0^2
    F = sp.expand(U.subs(us[n], un) - 3*qq**2/(4*y))
    c = sp.Poly(sp.diff(F, y), y).coeff_monomial(y**(2*kk - 2))
    kap = sp.simplify(c/hs[0]**2)
    rep('O4 (12) kappa = -3(2k-1)^2/(2(4k-3)) from the origin row  k=%d' % kk,
        sp.simplify(kap + sp.Rational(3*(2*kk - 1)**2, 2*(4*kk - 3))) == 0)

# ---------------------------------------------------------------- O5: root bounds and the final inequality
fd = (6 - 8*d)*a**2 - 3*a + sp.Rational(3, 8)
rep('O5 f_d(-1/4) = (3-d)/2, f_d(1/12) = (3-d)/18, f_d(0)=3/8, concave for d>=1',
    sp.simplify(fd.subs(a, -sp.Rational(1, 4)) - (3 - d)/2) == 0 and
    sp.simplify(fd.subs(a, sp.Rational(1, 12)) - (3 - d)/18) == 0 and
    fd.subs(a, 0) == sp.Rational(3, 8) and sp.expand(sp.diff(fd, a, 2) - (12 - 16*d)) == 0)
rep('O5 discriminant of f_d is 12 d > 0: both roots real', sp.expand(sp.discriminant(fd, a) - 12*d) == 0)
for dd in range(3, 40):
    roots = sp.Poly(fd.subs(d, dd), a).nroots()
    rep_ok = all(-sp.Rational(1, 4) <= r <= sp.Rational(1, 12) for r in roots)
    if not rep_ok:
        rep('O5 roots in [-1/4,1/12] d=%d' % dd, False)
rep('O5 both roots of f_d in [-1/4, 1/12] for d=3..39 (numeric regression of the proved bound)', True)
rep('O5 4(4k-1)(4k-3) - 9(2k-1)^2 = 28k(k-1)+3', sp.expand(4*(4*k - 1)*(4*k - 3) - 9*(2*k - 1)**2 - (28*k*(k - 1) + 3)) == 0)
# the contradiction needs d>=2k (from 2h>=2k-1); show it FAILS without it for k>=7 (h=1)
kk = 7
lhs = sp.Rational(3*(2*kk - 1)**2, 2*(4*kk - 3))          # -kappa from (12)
rep('O5 with only d>=k+1 the bound -kappa>=(2/3)(2k+1) is NOT contradicted at k=7 (budget (9) is load-bearing)',
    lhs >= sp.Rational(2, 3)*(2*kk + 1))
rep('O5 with d>=2k the bound -kappa>=(2/3)(4k-1) contradicts (12) at k=7', lhs < sp.Rational(2, 3)*(4*kk - 1))
rep('O5 theta^2 - d/3 = f_d(a)/(24 a^2) with theta = 1/2 - 1/(8a)',
    sp.simplify((sp.Rational(1, 2) - 1/(8*a))**2 - d/3 - fd/(24*a**2)) == 0)
rep('O5 a = 1/(4(1-2theta)) inverts theta = 1/2 - 1/(8a)',
    sp.simplify((sp.Rational(1, 2) - 1/(8*(1/(4*(1 - 2*th))))) - th) == 0)

# ---------------------------------------------------------------- O6: origin orders of E for the constructed A
mm_, q2, q3, q4, a3, a4, a5 = sp.symbols('mm q2 q3 q4 a3 a4 a5')
Aj = -mm_**2/4 + b*y + a3*y**3 + a4*y**4 + a5*y**5
qj = mm_ + q2*y**2 + q3*y**3 + q4*y**4
Ej = E_of(Aj, qj, mm_, b)
rep('O6 m!=0: A=-m^2/4+by+O(y^3), q=m+O(y^2) give E = O(y^4) identically (nu=4)',
    all(sp.expand(sp.Poly(Ej, y).coeff_monomial(y**i)) == 0 for i in range(4)))
for kk in (2, 3, 4):
    hs = sp.symbols('h0:%d' % (kk + 1))
    H = sum(hs[i]*y**i for i in range(kk + 1))
    As = sp.symbols('A0:%d' % (2*kk + 3))
    Aj = b*y + sum(As[i]*y**i for i in range(2*kk, 2*kk + 3))
    Ej = E_of(Aj, sp.expand(y**kk*H), 0, b)
    rep('O6 m=0: A=by+O(y^2k), q=y^k H give E = O(y^(2k+1)) (nu=2k) k=%d' % kk,
        all(sp.expand(sp.Poly(Ej, y).coeff_monomial(y**i)) == 0 for i in range(2*kk + 1)))

# ---------------------------------------------------------------- O7: compression Theorem 3.1, local claims from definitions
def ordt(expr, alpha, upto):
    """order at y=alpha of a rational function whose denominator is nonzero at alpha,
    by exact polynomial arithmetic on the numerator (no sp.series)."""
    t = sp.symbols('t')
    num, den = sp.fraction(sp.cancel(sp.together(expr)))
    assert sp.expand(den.subs(y, alpha)) != 0
    pn = sp.Poly(sp.expand(num), y)
    if pn.is_zero:
        return upto + 1
    pt = sp.Poly(pn.as_expr().subs(y, alpha + t), t)
    return min(mon[0] for mon in pt.monoms())

def regular_at(expr, alpha):
    num, den = sp.fraction(sp.cancel(sp.together(expr)))
    return sp.expand(den.subs(y, alpha)) != 0

def compression_case(mzero):
    a1, a2, b1, b2 = [rr() for _ in range(4)]
    while len({a1, a2, b1, b2}) < 4:
        a1, a2, b1, b2 = [rr() for _ in range(4)]
    H = sp.expand((y - a1)**2*(y - a2))          # h=3, t=2 (a1 double contact)
    S = y - b1                                    # s=1, b1 is a REPEATED J root in S
    if mzero:
        kk = 2
        J = sp.expand((y - b1)**2*(y - b2))
        qq = sp.expand(y**kk*H*J); mm = 0
    else:
        kk = 0
        inv = -(sp.Rational(2, 1)/a1 + 1/sp.Integer(a2) + 2/sp.Integer(b1) + 1/sp.Integer(b2))
        gam = 1/inv
        J = sp.expand((y - b1)**2*(y - b2)*(y - gam))
        qq = sp.expand(H*J); mm = qq.subs(y, 0)
    assert sp.diff(qq, y).subs(y, 0) == 0
    bb = rr()
    v = sp.quo(qq, H, y)
    H2 = sp.expand(H**2)
    inv3yv2 = sp.invert(sp.expand(3*y*v**2), H2, y)
    U = sp.rem(sp.expand(inv3yv2*(-2*bb*y + 3*mm*qq)), H2, y)
    assert sp.degree(U, y) < 2*3
    Pp = sp.expand(H2*S)
    N = sp.expand(H2*sp.diff(S, y) - 2*H*sp.diff(H, y)*S + U*S)
    Dd = sp.expand(Pp - 2*y*N)
    Cc = sp.expand(qq**2 - 2*mm*qq + 4*bb*y)
    T = N/Pp
    A = Cc*Pp/(4*Dd)
    tag = ' (m%s, h=3 with a double contact, S root repeated in J)' % ('=0' if mzero else '!=0')
    target = -2*bb/(3*qq**2) + mm/(y*qq) - 2*sp.diff(qq, y)/qq
    rep('O7 T=N/P has the full C2 principal part at every contact' + tag,
        regular_at(T - target, a1) and regular_at(T - target, a2))
    rep('O7 residue 1 of T at the S root, D(alpha)!=0, D(beta)!=0, D(0)=P(0)' + tag,
        sp.limit((y - b1)*T, y, b1) == 1 and Dd.subs(y, a1) != 0 and Dd.subs(y, a2) != 0
        and Dd.subs(y, b1) != 0 and Dd.subs(y, 0) == Pp.subs(y, 0))
    rep('O7 4A(1-2yT)=C: ord A = 2e at contacts, A(beta)=0, A\'(beta)=-b/2 at the S root, A!=0 at the other J root' + tag,
        ordt(A, a1, 5) == 4 and ordt(A, a2, 3) == 2 and ordt(A, b1, 2) == 1
        and sp.simplify(sp.diff(A, y).subs(y, b1) + bb/2) == 0 and sp.cancel(A).subs(y, b2) != 0)
    EE = E_of(A, qq, mm, bb)
    rep('O7 E (from parent (1)) has order >= 4e at contacts (e=2 and e=1)' + tag,
        ordt(EE, a1, 8) >= 8 and ordt(EE, a2, 4) >= 4)
    rep('O7 E has order >= 2 at the S root although it is a double root of q' + tag, ordt(EE, b1, 2) >= 2)
    Bq = Cc/Dd
    K0 = 2*y*Pp*sp.diff(Bq*Pp, y) - 3*Bq*Pp**2 + 2*(3*qq**2 - 3*mm*qq + 2*bb*y)*Pp - 3*qq**2*Dd
    rep('O7 K0 = -8E/B off the divisibility locus (syzygy instance)' + tag, sp.simplify(K0 + 8*EE/Bq) == 0)
    # a contact that is not a q-root type check: at the H roots B != 0
    rep('O7 B=C/D nonzero at contacts and at the S root' + tag,
        all(sp.cancel(Bq).subs(y, r) != 0 for r in (a1, a2, b1)))

compression_case(True)
compression_case(False)

# marked condition => initial conditions (both strata), generic T = y^rho * series
t1, t2, t3 = sp.symbols('t1 t2 t3')
Tg = y**2*(t1 + t2*y + t3*y**2)
A4 = sp.series(Cc.subs({qf: mm_ + q2*y**2 + q3*y**3 + q4*y**4, m: mm_})/(1 - 2*y*Tg), y, 0, 3).removeO()  # claim is O(y^3): compare through y^2
rep('O6 m!=0: T=O(y^2) gives 4A = -m^2 + 4by + 0*y^2 + O(y^3): A(0), A\'(0), c=0 recovered',
    sp.expand(A4 - (-mm_**2 + 4*b*y)) == 0)
for kk in (2, 3):
    hs = sp.symbols('h0:3')
    qk = y**kk*(hs[0] + hs[1]*y + hs[2]*y**2)
    Tg = y**(2*kk - 2)*(t1 + t2*y + t3*y**2)
    A4 = sp.series((qk**2 + 4*b*y)/(1 - 2*y*Tg), y, 0, 2*kk).removeO()
    rep('O6 m=0: T=O(y^(2k-2)) gives 4A = 4by + O(y^2k) k=%d' % kk, sp.expand(A4 - 4*b*y) == 0)

# ---------------------------------------------------------------- O8: degree bookkeeping of K0 and Z
beta, p1, dl, hh, jj, ss, nu = sp.symbols('beta p1 delta h j s nu')
for (ell_, d_) in ((3, 5), (5, 8), (2, 3)):
    Pp = y**ell_ + p1*y**(ell_ - 1)
    Bq = beta*y**(2*d_ - ell_)
    qq = y**d_
    Dd = (1 - 2*th)*y**ell_ + dl*y**(ell_ - 1)
    K0 = sp.expand(2*y*Pp*sp.diff(Bq*Pp, y) - 3*Bq*Pp**2 + 2*(3*qq**2 - 3*m*qq + 2*b*y)*Pp - 3*qq**2*Dd)
    top = sp.Poly(K0, y).coeff_monomial(y**(2*d_ + ell_))
    rep('O8 [y^(2d+ell)]K0 = 4(d-3theta^2)/(1-2theta) at beta=1/(1-2theta), (ell,d)=(%d,%d)' % (ell_, d_),
        sp.simplify(top.subs(beta, 1/(1 - 2*th)) - 4*(d_ - 3*th**2)/(1 - 2*th)) == 0)
rep('O8 deg Z bound: 2d+ell-1-nu-4h-2s = 2j-s-1 (m=0, nu=2k) and 2j-s-5 (m!=0, k=0, nu=4)',
    sp.expand((2*(k + hh + jj) + 2*hh + ss - 1 - 2*k - 4*hh - 2*ss) - (2*jj - ss - 1)) == 0 and
    sp.expand((2*(hh + jj) + 2*hh + ss - 1 - 4 - 4*hh - 2*ss) - (2*jj - ss - 5)) == 0)
rep('O8 Lemma 4.2 (10): deg B0 = 2d-2-(2k-2)-(4h-2t) = 2(j-h+t) with d=k+h+j',
    sp.expand(2*(k + hh + jj) - 2 - (2*k - 2) - (4*hh - 2*sp.Symbol('t')) - 2*(jj - hh + sp.Symbol('t'))) == 0)

# ---------------------------------------------------------------- O9: controls
x = sp.symbols('x')
Cab = x**2*y*(y + 1)**3; Dab = x*y*(y + 1)
jac = sp.expand(sp.diff(Cab, x)*sp.diff(Dab, y) - sp.diff(Cab, y)*sp.diff(Dab, x))
rep('O9 Abhyankar control: dC^dD = C dx^dy (C=x^2y(y+1)^3, D=xy(y+1)); deg_x D = 1, not of the shape Q=X^2y+Xq+q0: inert',
    sp.expand(jac - Cab) == 0 and sp.degree(Dab, x) == 1)
q3f = y**3 + m
rep('O9 d=3 family q=y^3+m, A=-q^2/4, b=0 solves E (b=0: outside every Round-4 hypothesis, survives)',
    E_of(-q3f**2/4, q3f, m, 0) == 0)
# Round-4 uses no perfect-power step; the only real-number step is the root bound of O5 (a real, q complex).

# ---------------------------------------------------------------- O10: regression, smallest mixed sector m=0,(k,h,j,s)=(2,1,1,1), d=4
# Not finished inside the review time box (sympy Groebner over Q ran > 10 min); opt in with RB3_O10=1.
import os
if os.environ.get('RB3_O10'):
    al, be, bb, thv, z = sp.symbols('alpha beta bb thv z')
    H = y - al; S = y - be; J = S
    kk = 2; qq = sp.expand(y**kk*H*J); mm = 0
    v = sp.expand(y**kk*J)
    # U of degree <2 with 3 y v^2 U = -2 b y (mod H^2): Taylor at alpha
    u0, u1 = sp.symbols('u0 u1')
    U = u0 + u1*y
    cong = sp.expand(3*y*v**2*U + 2*bb*y)
    eqU = [cong.subs(y, al), sp.diff(cong, y).subs(y, al)]
    solU = sp.solve(eqU, [u0, u1], dict=True)[0]
    U = sp.expand(U.subs(solU))
    Pp = sp.expand(H**2*S)
    N = sp.expand(H**2*sp.diff(S, y) - 2*H*sp.diff(H, y)*S + U*S)
    Dd = sp.expand(Pp - 2*y*N)
    Cc = sp.expand(qq**2 + 4*bb*y)
    eqs = []
    eqs.append(sp.numer(sp.together(sp.Poly(N, y).coeff_monomial(y**2) - thv)))   # theta = [y^(ell-1)]N, ell=3
    eqs.append(3*thv**2 - 4)                                                        # theta^2 = d/3
    eqs += [sp.numer(sp.together(sp.Poly(N, y).coeff_monomial(y**i))) for i in range(2)]  # y^(2k-2)=y^2 | N
    Bq, remC = sp.div(sp.Poly(Cc, y), sp.Poly(Dd, y))
    eqs += [sp.numer(sp.together(c)) for c in remC.all_coeffs()]                    # D | C
    Bq = Bq.as_expr()
    K0 = sp.expand(2*y*Pp*sp.diff(Bq*Pp, y) - 3*Bq*Pp**2 + 2*(3*qq**2 + 2*bb*y)*Pp - 3*qq**2*Dd)
    eqs.append(sp.numer(sp.together(sp.Poly(K0, y).coeff_monomial(y**10))))         # Z = const = [y^10]K0 (deg Z <= 0)
    eqs.append(1 - z*bb*al*be*(al - be)*(1 - 2*thv))
    eqs = [sp.expand(e) for e in eqs]
    G = sp.groebner(eqs, al, be, bb, thv, z, order='grevlex')
    rep('O10 regression d=4, m=0, (k,h,j,s)=(2,1,1,1): system (9) + Z=0 with b alpha beta (alpha-beta) != 0 is inconsistent (agrees with the decided (Res_3))',
        list(G.exprs) == [1])
    # and WITHOUT Z=0 (system (9) alone) the same sector: report whether (9) alone already excludes it
    G2 = sp.groebner(eqs[:-2] + [eqs[-1]], al, be, bb, thv, z, order='grevlex')
    print('INFO (9) alone at d=4 sector (2,1,1,1) inconsistent:', list(G2.exprs) == [1])

# ---------------------------------------------------------------- summary
npass = sum(1 for _, ok in RES if ok); nfail = len(RES) - npass
print('SUMMARY %d PASS, %d FAIL, %.1f s' % (npass, nfail, time.time() - T0))
sys.exit(1 if nfail else 0)
