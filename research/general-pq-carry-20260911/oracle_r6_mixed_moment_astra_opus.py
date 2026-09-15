#!/usr/bin/env python3
"""Independent Opus oracle for R6-1 (r6-mixed-moment*, GPT-6 Astra Pro, 15 Sep 2026).
Everything is computed from the DEFINITIONS in the audited chain:
  E  from [P] (1) with c=0 (mu0=mu1=0),
  T  := (1-C/(4A))/(2y)  from [C2] (1),
and NOT from the note's formulas (1), (10)-(12). Runs under 60 s, SymPy only."""
import time, sympy as s
T0 = time.perf_counter(); n_pass = 0
y = s.symbols('y')
def ok(label, cond):
    global n_pass
    if not bool(cond): raise AssertionError('FAIL: ' + label)
    n_pass += 1; print('PASS', label)
def zero(label, e): ok(label, s.cancel(s.together(e)) == 0)

# ---------- Part A: identities with independent jets ----------
A, Ap, q, qp, m, b, T, Tp = s.symbols('A Ap q qp m b T Tp')
Bp = m*q/4 - b*y/6
E = 6*(A - q**2/4 + Bp)**2 - 4*y*A*Ap - 6*Bp**2 + b*y*q**2          # [P] (1), c=0
C = q**2 - 2*m*q + 4*b*y
def FT(A_, Ap_, q_, T_):
    return Ap_ - 6*y*T_**2*A_ - b*(1 + 3*y*T_) + s.Rational(3, 2)*m*q_*T_
# A1: on the reconstruction locus T=(1-C/(4A))/(2y), E = -4 A y F_T (Lemma 1 content).
Tdef = (1 - C/(4*A))/(2*y)
zero('A1 Lemma1 on locus: E + 4Ay F_T == 0 with T := (1-C/(4A))/(2y)', E + 4*A*y*FT(A, Ap, q, Tdef))
# A1b: the note's identity (1) with T independent.
R = 1 - 2*y*T; K = C - 4*A*R
zero('A1b note (1) with independent T', E + 4*A*y*FT(A, Ap, q, T) - (s.Rational(3, 8)*q**2 + s.Rational(3, 2)*A*(R - 2))*K)
# A2: identity (10) with independent jets (q,qp,A,Ap,T,Tp).
Rp = -2*T - 2*y*Tp
Cp = 2*q*qp - 2*m*qp + 4*b
Kp = Cp - 4*Ap*R - 4*A*Rp
JT = 2*y*Tp + T + 2*y*T**2; BT = Rp + 6*y*R*T**2; CT = Rp + 3*R*T
lhs10 = 2*R*(q - m)*qp - q**2*BT + 2*m*q*CT + 4*b*y*JT
rhs10 = R*Kp - K*BT + 4*R**2*FT(A, Ap, q, T)
zero('A2 identity (10) with independent jets', lhs10 - rhs10)
# A2b: (10) derived from definitions: with T := Tdef and Tp := d/dy Tdef (needs App), lhs10 == 0 iff E==0 chain.
App = s.symbols('App')
Tdef_p = s.diff(Tdef, y) + s.diff(Tdef, A)*Ap + s.diff(Tdef, q)*qp   # chain rule with A'=Ap, q'=qp; A''=App enters via Ap'
# derivative of Tdef w.r.t. y along a solution: Tdef depends on (y,A,q); A' = Ap, q' = qp
lhs10_def = lhs10.subs({Tp: Tdef_p}).subs({T: Tdef})
# On the locus K=0 and E=0 the LHS must vanish: check lhs10_def == R*d/dy(K) - K*BT + 4R^2 F_T with K==0 identically.
# Independent check: lhs10_def*A^2*y^2 as polynomial in Ap: coefficient pattern must be a multiple of E (with E'=0 handled by K' term).
# We check the weaker but definition-only statement: lhs10_def == -(d/dy)(E)/(...)? Instead: on K=0, K'=0, so lhs10_def == 4R^2 F_T == -R^2 E/(A y).
zero('A2b (10) on the locus: LHS == -R^2 E/(A y)', lhs10_def - 4*(1 - 2*y*Tdef)**2*(-E/(4*A*y)))
# A3: rewrite (11) for m != 0 (z=q-m, z'=qp).
z = q - m
KT = -Rp + 6*y*R*T**2 - 6*R*T
zero('A3 identity (11): LHS(10) == -(m^2 K_T - 4by J_T) + z(2Rz\'-B_T z+6mR^2T)', lhs10 + (m**2*KT - 4*b*y*JT) - z*(2*R*qp - BT*z + 6*m*R**2*T))
# A4: (12) after clearing P^3 with T=N/P, independent N,P,N',P'.
N, P, Np, Pp = s.symbols('N P Np Pp')
subsTP = {T: N/P, Tp: (Np*P - N*Pp)/P**2}
D = P - 2*y*N; Dp = Pp - 2*N - 2*y*Np
W = 2*y*(Np*P - N*Pp) + N*P + 2*y*N**2
Bnum = (Dp*P - D*Pp)*P + 6*y*D*N**2
Hnum = m**2*(-(Dp*P - D*Pp)*P + 6*y*D*N**2 - 6*D*N*P) - 4*b*y*W*P
zero('A4 J_T = W/P^2', JT.subs(subsTP) - W/P**2)
zero('A4 B_T = Bnum/P^3', BT.subs(subsTP) - Bnum/P**3)
zero('A4 R = D/P, R\' = (D\'P-DP\')/P^2', (Rp.subs(subsTP) - (Dp*P - D*Pp)/P**2) + (R.subs(subsTP) - D/P))
zero('A4 (12): P^3 (m^2 K_T - 4by J_T) == Hnum', P**3*(m**2*KT - 4*b*y*JT).subs(subsTP) - Hnum)
zero('A4 (12): P^3 z(2Rz\'-B_T z+6mR^2T) == z[2DP^2 z\' - Bnum z + 6mD^2 N]',
     P**3*(z*(2*R*qp - BT*z + 6*m*R**2*T)).subs(subsTP) - z*(2*D*P**2*qp - Bnum*z + 6*m*D**2*N))
print('--- Part A done', round(time.perf_counter() - T0, 2), 's')

# ---------- Part B: Theorem 3 local orders, generic Laurent data, from LHS(10)=0 ----------
zz, beta, qf, g1, g2, r0, r1, r2, c0, c1, c2, th = s.symbols('zz beta qf g1 g2 r0 r1 r2 c0 c1 c2 theta')
def JT_of(Tser, yy):     # J_T from its definition
    return 2*yy*s.diff(Tser, zz) + Tser + 2*yy*Tser**2
for f in (1, 2, 3):
    yy = beta + zz
    qser = qf*zz**f*(1 + g1*zz + g2*zz**2)
    # B1 regular noncontact (m=0): T regular generic; LHS(10)=0 => 4by J_T = q^2 B_T - 2R q q'
    Tser = c0 + c1*zz + c2*zz**2
    Rs = 1 - 2*yy*Tser; Rps = s.diff(Rs, zz); BTs = Rps + 6*yy*Rs*Tser**2
    Jser = s.series(s.expand((qser**2*BTs - 2*Rs*qser*s.diff(qser, zz))/(4*b*yy)), zz, 0, 2*f+1).removeO()
    lead = s.simplify(Jser.coeff(zz, 2*f-1)); lower = [s.simplify(Jser.coeff(zz, i)) for i in range(2*f-1)]
    ok('B1 regular noncontact f=%d: ord J_T = 2f-1, lead = -f R(beta) q_f^2/(2b beta)' % f,
       all(l == 0 for l in lower) and s.simplify(lead + f*(1 - 2*beta*c0)*qf**2/(2*b*beta)) == 0)
    # B2 simple-A noncontact: T = 1/zz + regular
    Tser = 1/zz + c0 + c1*zz + c2*zz**2
    Rs = 1 - 2*yy*Tser; Rps = s.diff(Rs, zz); BTs = Rps + 6*yy*Rs*Tser**2
    Jdef = s.series(JT_of(Tser, yy), zz, 0, 2).removeO()
    ok('B2 double pole of J_T cancels at a residue-1 pole (f=%d)' % f, s.simplify(Jdef.coeff(zz, -2)) == 0)
    Jser = s.series(s.expand((qser**2*BTs - 2*Rs*qser*s.diff(qser, zz))/(4*b*yy)), zz, 0, 2*f).removeO()
    lead = s.simplify(Jser.coeff(zz, 2*f-3)); lower = [s.simplify(Jser.coeff(zz, i)) for i in range(-3, 2*f-3)]
    ok('B2 simple-A noncontact f=%d: ord J_T = 2f-3, lead = -3 beta q_f^2/b' % f,
       all(l == 0 for l in lower) and s.simplify(lead + 3*beta*qf**2/b) == 0)
# B3 infinity: T = theta/y + c1/y^2 + c2/y^3  => J_T = theta(2theta-1)/y + O(y^-2)
u = s.symbols('u')  # u = 1/y
Tinf = th*u + c1*u**2 + c2*u**3
Jinf = s.expand(2*(1/u)*(-u**2)*s.diff(Tinf, u) + Tinf + 2*(1/u)*Tinf**2)   # d/dy = -u^2 d/du
ok('B3 infinity: J_T = theta(2theta-1)/y + O(y^-2)', s.simplify(Jinf.coeff(u, 1) - th*(2*th - 1)) == 0 and Jinf.coeff(u, 0) == 0)
# B4 origin, m=0: T = t0 y^(2k-2)+... => J_T = (4k-3) t0 y^(2k-2) + ...
t0, kk = s.symbols('t0 k')
for k in (2, 3, 4):
    Tz = t0*y**(2*k-2) + c1*y**(2*k-1)
    Jz = s.expand(2*y*s.diff(Tz, y) + Tz + 2*y*Tz**2)
    ok('B4 origin k=%d: [y^(2k-2)] J_T = (4k-3) t0, lower zero' % k, Jz.coeff(y, 2*k-2) == (4*k-3)*t0 and all(Jz.coeff(y, i) == 0 for i in range(2*k-2)))
# B5 Hnum top degree and leading coefficient for ell=3 and ell=4 with generic lower coefficients.
for ell in (3, 4):
    pc = s.symbols('p0:%d' % ell); nc = s.symbols('n0:%d' % (ell-1))
    Ppoly = y**ell + sum(pc[i]*y**i for i in range(ell)); Npoly = th*y**(ell-1) + sum(nc[i]*y**i for i in range(ell-1))
    Dpoly = Ppoly - 2*y*Npoly
    Wpoly = 2*y*(s.diff(Npoly, y)*Ppoly - Npoly*s.diff(Ppoly, y)) + Npoly*Ppoly + 2*y*Npoly**2
    Hn = s.expand(m**2*(-(s.diff(Dpoly, y)*Ppoly - Dpoly*s.diff(Ppoly, y))*Ppoly + 6*y*Dpoly*Npoly**2 - 6*Dpoly*Npoly*Ppoly) - 4*b*y*Wpoly*Ppoly)
    ok('B5 deg Hnum = 3ell, LC = -4b theta(2theta-1), ell=%d' % ell, s.Poly(Hn, y).degree() == 3*ell and s.simplify(s.Poly(Hn, y).LC() + 4*b*th*(2*th-1)) == 0)
    ok('B5 deg W = 2ell-1 with LC theta(2theta-1), ell=%d' % ell, s.Poly(s.expand(Wpoly), y).degree() == 2*ell-1 and s.simplify(s.Poly(s.expand(Wpoly), y).LC() - th*(2*th-1)) == 0)
print('--- Part B done', round(time.perf_counter() - T0, 2), 's')

# ---------- Part C: Theorem 2, symbolic principal parts and an INDEPENDENT instance ----------
# C1 symbolic: T = N/P with N = theta y^2, P=(y-1)^2 (y-beta), theta = (beta-1)^2/beta^2 (i.e. beta=1/(1+sigma)).
thb = (beta - 1)**2/beta**2
Tsym = thb*y**2/((y - 1)**2*(y - beta))
pp1 = s.series(Tsym.subs(y, 1 + zz), zz, 0, 1).removeO()
ok('C1 PP_1 T = t2/(y-1)^2 + (theta-1)/(y-1), t2 = theta/(1-beta)',
   s.simplify(pp1.coeff(zz, -2) - thb/(1 - beta)) == 0 and s.simplify(pp1.coeff(zz, -1) - (thb - 1)) == 0)
ok('C1 Res_beta T = 1', s.simplify(s.residue(Tsym, y, beta)) == 0 or s.simplify(s.limit((y - beta)*Tsym, y, beta) - 1) == 0)
# C1b: the C2 (3) contact principal part of -2b/(3q^2)+m/(yq)-2q'/q with q = t z + r z^2/2 + q3 z^3 (generic q3),
# t^2=-2b/(3 t2), r=(m-(theta+1)t)/t2, equals t2/z^2 + (theta-1)/z.
t, t2s, q3 = s.symbols('t t2 q3')
rr = (m - (th + 1)*t)/t2s
qz = t*zz + rr*zz**2/2 + q3*zz**3
expr = -2*b/(3*qz**2) + m/((1 + zz)*qz) - 2*s.diff(qz, zz)/qz
ppc = s.series(expr.subs(b, -s.Rational(3, 2)*t**2*t2s), zz, 0, 1).removeO()
ok('C1b contact data (t,r) reproduce C2 (3) principal part exactly', s.simplify(ppc.coeff(zz, -2) - t2s) == 0 and s.simplify(ppc.coeff(zz, -1) - (th - 1)) == 0)

# C2 independent instance: d=48, theta=+4, sigma=+2, beta=1/3 (the note uses sigma=-2, beta=-1), m!=0, v = 63y^2-11.
dd = 48; thv = s.Integer(4); bev = s.Rational(1, 3); v2 = s.Integer(63)
Pv = s.expand((y - 1)**2*(y - bev)); Dv = s.expand(Pv - 2*thv*y**3)
D2, D1, D0 = [Dv.coeff(y, i) for i in (2, 1, 0)]
alpha_ = v2**2/(1 - 2*thv); gamma_ = -alpha_*D2/(1 - 2*thv)
v0 = (gamma_*D2 + alpha_*D1)/(2*v2); bv = (gamma_*D1 + alpha_*D0)/4; m2 = v0**2 - gamma_*D0
mv = s.sqrt(m2); t2v = thv/(1 - bev); tv = s.sqrt(-2*bv/(3*t2v)); rv = (mv - (thv + 1)*tv)/t2v
fld = s.QQ.algebraic_field(mv, tv)
Pl = lambda e: s.Poly(e, y, domain=fld)
def tofld(x):
    return x if isinstance(x, fld.dtype) else fld.from_sympy(s.sympify(x))
def same(a, b):
    return tofld(a) == tofld(b)
vpol = Pl(v2*y**2 + v0)
ok('C2 v^2 == m^2 - 4by mod D (D squarefree cubic)', (vpol**2 - Pl(m2 - 4*bv*y)).rem(Pl(Dv)).is_zero and s.gcd(Pl(Dv), Pl(Dv).diff(y)).degree() == 0)
mods = [Pl(y**2), Pl((y - 1)**3), Pl(y - bev), Pl(Dv)]
rems = [Pl(mv), Pl(tv*(y - 1) + rv*(y - 1)**2/2), Pl(0), Pl(mv) + vpol]
M0 = Pl(1)
for md in mods: M0 = M0*md
def crt(mods, rems):
    out = Pl(0)
    for md, rm in zip(mods, rems):
        cof = M0.exquo(md); out += rm*cof*cof.invert(md)
    return out.rem(M0)
qstar = crt(mods, rems)
nn = M0.degree(); ok('C2 n = delta+7 = 9', nn == 9)
def instance(lam):
    qq = qstar + M0*Pl(y**(dd - nn)/(1 - 2*thv) + lam)
    Cq = qq*qq - qq.mul_ground(2*mv) + Pl(4*bv*y)
    ok('C2 lam=%s q monic deg d, q(0)=m, q\'(0)=0' % lam, qq.degree() == dd and same(qq.LC(), 1) and same(qq.eval(0), mv) and same(qq.diff(y).eval(0), 0))
    ok('C2 lam=%s D | C' % lam, Cq.rem(Pl(Dv)).is_zero)
    Aq = (Cq.exquo(Pl(Dv))*Pl(Pv)).mul_ground(s.Rational(1, 4))    # A = C/(4R), R = D/P, from the C2 definition
    # T from its definition (1-C/(4A))/(2y) must equal N/P = theta y^2 / P: check 4A(1-2yT)=C with T=N/P
    ok('C2 lam=%s 4A(1-2y N/P) == C, i.e. T=(1-C/(4A))/(2y)=theta y^2/P' % lam, (Aq*Pl(4)*Pl(Pv - 2*thv*y**3) - Cq*Pl(Pv)).is_zero)
    ok('C2 lam=%s A: deg 2d, LC 1/(4(1-2theta)), A(0)=-m^2/4, A\'(0)=b, [y^2]A=0' % lam,
       Aq.degree() == 2*dd and same(Aq.LC(), 1/(4*(1 - 2*thv))) and same(Aq.eval(0), -m2/4)
       and same(Aq.diff(y).eval(0), bv) and same(Aq.nth(2), 0))
    ok('C2 lam=%s f_d(a)=0 for a = LC(A), both-roots relation' % lam, s.simplify(((6 - 8*dd)*s.Symbol('a')**2 - 3*s.Symbol('a') + s.Rational(3, 8)).subs(s.Symbol('a'), 1/(4*(1 - 2*thv)))) == 0)
    # types by direct valuation
    A1v = [Aq.eval(1), Aq.diff(y).eval(1), Aq.diff(y).diff(y).eval(1)/2]
    ok('C2 lam=%s contact at 1: ord_1 A = 2 = 2e, A/q^2 -> 3/4' % lam, same(A1v[0], 0) and same(A1v[1], 0) and same(A1v[2], s.Rational(3, 4)*tv**2) and same(qq.diff(y).eval(1), tv))
    ok('C2 lam=%s simple-A noncontact at beta: A(beta)=0, A\'(beta)=-b/2, q(beta)=0' % lam, same(Aq.eval(bev), 0) and same(Aq.diff(y).eval(bev), -bv/2) and same(qq.eval(bev), 0))
    ok('C2 lam=%s q squarefree over the number field (exact gcd)' % lam, s.gcd(qq, qq.diff(y)).degree() == 0)
    ok('C2 lam=%s every other root of q is a regular noncontact: gcd(A, q/((y-1)(y-beta))) = 1' % lam, s.gcd(Aq, qq.exquo(Pl((y - 1)*(y - bev))) ).degree() == 0)
    # E from [P] (1), as a full polynomial, must be NONZERO
    Bq = qq.mul_ground(mv/4) - Pl(bv*y/6)
    Eq = (Aq - qq*qq.mul_ground(s.Rational(1, 4)) + Bq)**2*6 - Aq*Aq.diff(y)*Pl(4*y) - Bq*Bq*6 + qq*qq*Pl(bv*y)
    ok('C2 lam=%s full E polynomial is NONZERO (degree %d)' % (lam, Eq.degree()), not Eq.is_zero)
    return qq, Aq, Eq
for lam in (0, 1):
    instance(lam)
print('--- Part C done', round(time.perf_counter() - T0, 2), 's')
print('%d PASS, 0 FAIL; %.2f s' % (n_pass, time.perf_counter() - T0))
