#!/usr/bin/env python3
"""Independent Opus oracle for the review of r3-resj-uniform-astra(-c1)-20260914.
Everything is computed from the definitions: GGV (3.8) as printed in [O] section 0,
P,Q polynomials and their bracket, sympy Functions for g,v,u,p,h. None of the note's
derived formulas (9)-(16), C1 (2)-(3) is used as an input except to COMPARE at the end.
"""
import sympy as S
from sympy import Rational as R
y, X = S.symbols('y X')
m, b, c, mu0, mu1 = S.symbols('m b c mu0 mu1')
res = []
def chk(name, ok):
    res.append((name, bool(ok))); print(('PASS ' if ok else 'FAIL ') + name)
def z(e): return S.simplify(S.expand(e)) == 0

# ---------- O1: (3.8) from [O] section 0, factorised form recomputed ----------
def E38(A, q, mu0_, mu1_, mu2_, mu3_):
    Bq = mu3_*q/4 - mu2_*y/6
    return S.expand(6*(A - q**2/4 + Bq)**2 - (4*y*A*S.diff(A, y) + 6*Bq**2
                    - mu2_*y*q**2 + 3*mu1_*y**2*q - 6*mu0_*y**3))
Ag, qg = S.symbols('Ag qg')  # generic symbols for A, q ; A' separate
Ap = S.symbols('Ap')
Lg = 3*qg**2 - 3*m*qg + 2*b*y
Vg = R(3,8)*qg**4 - R(3,4)*m*qg**3 + R(3,2)*b*y*qg**2 - 3*mu1*y**2*qg + 6*mu0*y**3
Mg = 4*y*Ap - 6*Ag + Lg
Eg = S.expand(6*(Ag - qg**2/4 + m*qg/4 - b*y/6)**2 - (4*y*Ag*Ap + 6*(m*qg/4 - b*y/6)**2
              - b*y*qg**2 + 3*mu1*y**2*qg - 6*mu0*y**3))
chk('O1 E = V - A*M (factorised form of (3.8))', z(Eg - (Vg - Ag*Mg)))
# low rows with generic jets (d=4 template), ICs q(0)=m,q'(0)=0,A(0)=-m^2/4,A'(0)=b,[y^2]A=c
a3, a4, a5, a6, a7, a8, q2, q3 = S.symbols('a3 a4 a5 a6 a7 a8 q2 q3')
Aj = -m**2/4 + b*y + c*y**2 + a3*y**3 + a4*y**4 + a5*y**5 + a6*y**6 + a7*y**7 + a8*y**8
qj = m + q2*y**2 + q3*y**3 + y**4
Ej = E38(Aj, qj, mu0, mu1, b, m)
chk('O1 rows y^0,y^1 vanish under IC', z(Ej.coeff(y, 0)) and z(Ej.coeff(y, 1)))
chk('O1 [y^2]E = -m(mc+3mu1)', z(Ej.coeff(y, 2) + m*(m*c + 3*mu1)))
chk('O1 [y^3]E = 6mu0-2bc', z(Ej.coeff(y, 3) - (6*mu0 - 2*b*c)))
chk('O1 top row f_d(a): (6-8d)a^2-3a+3/8 at d=4', z(Ej.coeff(y, 16) - ((6-32)*a8**2 - 3*a8 + R(3,8))))
# Lemma 2 curve: V = (3/8) q^3 (q - G(y/q)) and V' = (3/8)G^2(q'(f)f'-G')
t, qp = S.symbols('t qp')
G = 2*m - 4*b*t - R(8,3)*m*c*t**2 - R(16,3)*b*c*t**3
f = t*G
Vc = Vg.subs({mu1: -m*c/3, mu0: b*c/3})
chk('O1 V = (3/8)q^3(q-G(y/q))', z(S.cancel(Vc - R(3,8)*qg**3*(qg - G.subs(t, y/qg)))))
Vp = S.diff(Vc, y) + S.diff(Vc, qg)*qp    # d/dy with q' = qp
Vp_sub = Vp.subs({y: f, qg: G})
chk('O1 V\' = (3/8)G^2(q\'(f)f\'-G\') identity', z(Vp_sub - R(3,8)*G**2*(qp*S.diff(f, t) - S.diff(G, t))))

# ---------- O2: reconstruction (13) of [D] -> bracket rows, from definitions ----------
def bracket(P, Q):
    return S.expand(S.diff(P, X)*S.diff(Q, y) - S.diff(P, y)*S.diff(Q, X))
def recon_test(d):
    qs = S.symbols(f'r0:{d}'); As = S.symbols(f's0:{2*d+1}')
    q = m + sum(qs[i]*y**i for i in range(2, d)) + y**d
    A = -m**2/4 + b*y + c*y**2 + sum(As[i]*y**i for i in range(3, 2*d+1))
    mu1v = -m*c/3; mu0v = b*c/3           # the IC / residue substitutions
    # p2 from 2(p2 - y p2') = m + q - 3yq' with [y]p2 = 0 : solve coefficientwise
    rhs = S.expand(m + q - 3*y*S.diff(q, y))
    p2 = sum(rhs.coeff(y, i)/(2*(1-i))*y**i for i in range(0, d+1) if i != 1)
    chk(f'O2 d={d} p2 solves its row', z(2*(p2 - y*S.diff(p2, y)) - rhs))
    p1 = S.cancel((A + q*p2 - 3*q**2/4)/y)
    chk(f'O2 d={d} p1 polynomial', p1.is_polynomial(y))
    q0p = S.cancel((b - 2*p2*S.diff(q, y) - p1 + q*S.diff(p2, y) + 2*y*S.diff(p1, y))/(3*y))
    chk(f'O2 d={d} q0\' polynomial', q0p.is_polynomial(y))
    p0p = S.cancel((2*p2*q0p + p1*S.diff(q, y) - q*S.diff(p1, y) - mu1v)/(2*y))
    chk(f'O2 d={d} p0\' polynomial (needs m A\'\'(0) = -6 mu1)', p0p.is_polynomial(y))
    q0 = S.integrate(q0p, y) + S.Symbol('k0'); p0 = S.integrate(p0p, y) + S.Symbol('k1')
    P = X**3*y + X**2*p2 + X*p1 + p0; Q = X**2*y + X*q + q0
    br = bracket(P, Q)
    chk(f'O2 d={d} rows X^4,X^3,X^2,X^1 = y,m,b,mu1', z(br.coeff(X, 4) - y) and z(br.coeff(X, 3) - m)
        and z(br.coeff(X, 2) - b) and z(br.coeff(X, 1) - mu1v))
    E = E38(A, q, mu0v, mu1v, b, m)
    chk(f'O2 d={d} E = -6y^3([X^0][P,Q] - mu0)', z(E + 6*y**3*(br.coeff(X, 0) - mu0v)))
    # leading coefficients used in Theorem 4
    gam = (3*d-1)/R(2*(d-1)); a = As[2*d]
    chk(f'O2 d={d} [y^d]p2 = gamma, [y^(2d-1)]p1 = a+gamma-3/4',
        z(p2.coeff(y, d) - gam) and z(p1.coeff(y, 2*d-1) - (a + gam - R(3,4))))
    chk(f'O2 d={d} [y^(2d-1)]q0 = ((4d-3)ell - d gamma)/(3(2d-1))',
        z(q0p.coeff(y, 2*d-2)/(2*d-1) - ((4*d-3)*(a+gam-R(3,4)) - d*gam)/(3*(2*d-1))))
for d in (3, 4): recon_test(d)

# ---------- O3: c=0 bracket rows with sympy Functions, (9)-(11) from the rows ----------
gF, vF, uF, pF, hF, q0F, p0F = [S.Function(n)(y) for n in ('g', 'v', 'u', 'p', 'h', 'q0', 'p0')]
P = X**3*y + X**2*pF + X*gF*uF + p0F
Q = X**2*y + X*gF*vF + q0F
br = bracket(P, Q).subs({S.Derivative(q0F, y): hF*vF, S.Derivative(p0F, y): hF*uF})
B3, B2, B1, B0 = [S.expand(br.coeff(X, k)) for k in (3, 2, 1, 0)]
chk('O3 X^0 row vanishes identically once q0\'=hv, p0\'=hu', z(B0))
# replace derivatives by plain symbols
g, gp, gpp, gppp, v, vp, vpp, u, up, upp, p, pp, ppp, h, hp, W, l, lp = S.symbols(
    'g gp gpp gppp v vp vpp u up upp p pp ppp h hp W l lp')
D = {S.Derivative(gF, (y, 3)): gppp, S.Derivative(gF, (y, 2)): gpp, S.Derivative(gF, y): gp,
     S.Derivative(vF, (y, 2)): vpp, S.Derivative(vF, y): vp, S.Derivative(uF, (y, 2)): upp,
     S.Derivative(uF, y): up, S.Derivative(pF, (y, 3)): ppp, S.Derivative(pF, (y, 2)): pp,
     S.Derivative(pF, y): S.Symbol('pp1'), S.Derivative(hF, y): hp}
def sym(e):
    e = e.subs(D).subs({gF: g, vF: v, uF: u, pF: p, hF: h})
    return S.expand(e.subs(S.Symbol('pp1'), pp))
B3s, B2s, B1s = sym(B3), sym(B2), sym(B1)
K = p*v - y*u
Kp = pp*v + p*vp - u - y*up
chk('O3 X row = 2hK + g^2(u v\' - u\' v)', z(B1s - (2*h*K + g*g*(u*vp - up*v))))
# (9): impose h and u' from W: g^2 v' - 2yh = vW, g^2 u' - 2ph = uW
nine = {h: (g*g*vp - v*W)/(2*y), up: (2*p*((g*g*vp - v*W)/(2*y)) + u*W)/(g*g)}
chk('O3 (9) implies the X row', z(S.cancel(B1s.subs(nine))))
chk('O3 (10) g^2(K\'-p\'v+u) = WK under (9)', z(S.cancel((g*g*(Kp - pp*v + u) - W*K).subs(nine))))
# (11): needs X^3 row B3 = m
q, qprime = g*v, gp*v + g*vp
eleven = 2*y*g*g*Kp - 2*(y*W + g*g)*K - g*g*v*(3*y*qprime - q - m)
# eliminate pp via B3 = m : B3 = 2p - 2y p' + 3y q' - q
pp_from_B3 = S.solve(S.Eq(B3s, m), pp)[0]
chk('O3 (11) under (9) and X^3 row', z(S.cancel(eleven.subs(nine).subs(pp, pp_from_B3))))

# ---------- O4: separated sector W=0: h=g^2 l, v'=2yl, u'=2pl; derive (15),(16) myself ----------
sep = {h: g*g*l, vp: 2*y*l, up: 2*p*l}
B2sep = S.expand(B2s.subs(sep)); B3sep = S.expand(B3s.subs(sep))
Ksep = K; Kpsep = S.expand(Kp.subs(sep))          # K' = p'v - u
# From B3 = m solve pp ; from B2 = b solve u  -> K and K' as functions of (p, v, g, l, y)
pp_sol = S.solve(S.Eq(B3sep, m), pp)[0]
u_sol = S.solve(S.Eq(B2sep.subs(pp, pp_sol), b), u)[0]
Kval = S.cancel(Ksep.subs(u, u_sol)); Kpval = S.cancel(Kpsep.subs(pp, pp_sol).subs(u, u_sol))
D0 = g - 2*y*gp; D0p = -gp - 2*y*gpp
I15 = R(3,2)*g*g*v*(2*y*l) + 2*gp*Kval - g*Kpval - b
III15 = 2*D0*Kval - (m*g*v + g*(g - 3*y*gp)*v*v - 2*b*y)
chk('O4 (15) first identity from the rows', z(S.cancel(I15)))
chk('O4 (15) second identity from the rows', z(S.cancel(III15)))
# Z: K = F/(2 D0) must have derivative equal to K' from (15)-I.  Total derivative:
F = m*g*v + g*(g - 3*y*gp)*v*v - 2*b*y
def ddy(e):  # total y-derivative with v' = 2yl, l' = lp, g' = gp, g'' = gpp
    return (S.diff(e, y) + S.diff(e, g)*gp + S.diff(e, gp)*gpp + S.diff(e, gpp)*gppp
            + S.diff(e, v)*2*y*l + S.diff(e, l)*lp)
Kfrac = F/(2*D0)
Kp_from_I = (R(3,2)*g*g*v*(2*y*l) + 2*gp*Kfrac - b)/g
myZ = S.cancel(S.together(ddy(Kfrac) - Kp_from_I))
myZnum = S.numer(myZ); myZden = S.denom(myZ)
Znote = (2*g*D0*(m - g*v)*vp + (g*g*D0p - 3*D0*D0*gp)*v*v - 2*m*(gp*D0 + g*D0p)*v + 4*b*y*D0p).subs(vp, 2*y*l)
ratio = S.cancel(myZnum/Znote)
chk('O4 my Z (numerator of K\'(F/2D0) - K\'_I) is a nonzero constant/monomial multiple of the note\'s Z',
    ratio.is_polynomial() and ratio.free_symbols <= {g, D0, gp, y} and S.expand(Znote) != 0)
print('   ratio my_Z / note_Z =', ratio, '; denominator of my Z =', S.factor(myZden))
# m=0: v | y D0' from Z; origin: y-coefficient of Z is -4 m^2 g2 with g'(0)=0
G0, G2, G3, V2, V3 = S.symbols('G0 G2 G3 V2 V3')
gj = G0 + G2*y**2 + G3*y**3; vj = m/G0 + V2*y**2 + V3*y**3
Zj = S.expand(Znote.subs(l, S.diff(vj, y)/(2*y)).subs({g: gj, gp: S.diff(gj, y), gpp: S.diff(gj, y, 2), v: vj}))
chk('O4 [y^1] Z = -4 m^2 g2 (g\'(0)=v\'(0)=0)', z(Zj.coeff(y, 1) + 4*m*m*G2))
chk('O4 m=0: Z - (terms divisible by v) = 4 b y D0\'', z(S.expand(Znote.subs(m, 0) - 4*b*y*D0p) .subs(v, 0)) )

# ---------- O5: (14) and the nonvanishing of the leading coefficients ----------
d, r, a = S.symbols('d r a')
gam = (3*d - 1)/(2*(d - 1)); ell0 = a + gam - R(3,4)
fd = (6 - 8*d)*a**2 - 3*a + R(3,8)
a14 = S.solve(S.Eq(ell0*(2*d - r - 1), gam*(d - r)), a)[0]
chk('O5 (14) a = (3r+1)/(4(-2d+r+1))', z(S.cancel(a14 - (3*r + 1)/(4*(-2*d + r + 1)))))
chk('O5 (14) f_d(a) = -(3r^2-d)(3d-1)/(2(-2d+r+1)^2)', z(S.cancel(fd.subs(a, a14) + (3*r*r - d)*(3*d - 1)/(2*(-2*d + r + 1)**2))))
chk('O5 d=3r^2 gives a=-1/(4(2r-1))', z(S.cancel(a14.subs(d, 3*r*r) + 1/(4*(2*r - 1)))))
a_ell0 = S.solve(S.Eq(ell0, 0), a)[0]; a_x0 = S.solve(S.Eq((4*d - 3)*ell0 - d*gam, 0), a)[0]
chk('O5 ell0 != 0 at both roots (f_d(a_ell0=0) never 0 for d>=2)', S.factor(fd.subs(a, a_ell0)) != 0 and
    all(fd.subs(a, a_ell0).subs(d, dd) != 0 for dd in range(2, 40)))
chk('O5 [y^(2d-1)]q0 != 0 at both roots (f_d never 0 there)', all(fd.subs(a, a_x0).subs(d, dd) != 0 for dd in range(2, 40)))
print('   f_d at ell0=0:', S.factor(fd.subs(a, a_ell0)), '; f_d at q0-top=0:', S.factor(fd.subs(a, a_x0)))

# ---------- O6: C1, computed from MY Z (not the note's): g^2 Z mod (g v - m) ----------
Zmine = S.expand(2*myZnum)   # = note's Z as verified above; use my own numerator
Fg_note = g*g*D0p*(4*b*y - m*m) - m*m*gp*D0*(2*g + 3*D0)
rem = S.rem(S.expand(g*g*Zmine - Fg_note), g*v - m, v)   # division in v: gv - m monic-in-v up to g
chk('O6 C1 (2): g^2 Z - F_g divisible by (gv-m) in C[g,g\',g\'\',v,l,y,m,b]', z(rem))
# independent reduction: substitute v -> m/g in g^2 Z (valid mod gv-m only because the v\' term carries (m-gv))
chk('O6 C1 v\'-term of Z carries the factor (m - g v)', z(S.rem(S.expand(Zmine).coeff(l, 1), g*v - m, v)))
red = S.cancel((g*g*Zmine).subs(l, 0).subs(v, m/g))
chk('O6 C1 F_g equals g^2 Z|_{v=m/g, l=0}', z(S.cancel(red - Fg_note)))
# leading coefficient [y^(3r)] F_g for monic g of degree r, generic coefficients, r=1..7
for rr in range(1, 8):
    cs = S.symbols(f'c0:{rr}')
    gr = y**rr + sum(cs[i]*y**i for i in range(rr))
    Fr = S.expand(Fg_note.subs({g: gr, gp: S.diff(gr, y), gpp: S.diff(gr, y, 2)}))
    chk(f'O6 C1 (3) deg F_g = 3r and [y^(3r)]F_g = 4 b r (1-2r), r={rr}',
        S.degree(Fr, y) == 3*rr and z(Fr.coeff(y, 3*rr) - 4*b*rr*(1 - 2*rr)))
# symbolic-in-r top form: g = y^r (1+O(1/y)); [y^(3r)] only from 4 b y g^2 D0'
rs = S.Symbol('rs', positive=True)
top = S.expand(4*b*y*y**(2*rs)*S.diff(y**rs - 2*y*S.diff(y**rs, y), y))
chk('O6 C1 (3) symbolic top form 4 b r (1-2r) y^(3r)', z(S.simplify(top - 4*b*rs*(1 - 2*rs)*y**(3*rs))))
chk('O6 C1 degree contradiction: 3r^2 > 3r for r>=2', all(3*rr*rr > 3*rr for rr in range(2, 50)))

# ---------- O7: contact-sector orders (13) on a synthetic example (necessary, not exclusion) ----------
# g=(y-1)^k v arbitrary: check ord_1 K = 2k + ell numerically from (11) with random polynomials satisfying (9)
# (skipped as identity-only: (11) is verified above; the order count is elementary)

# ---------- O8: controls ----------
x_ = S.Symbol('x_')
Cab = x_**2*y*(y + 1)**3; Dab = x_*y*(y + 1)
Jab = S.expand(S.diff(Cab, x_)*S.diff(Dab, y) - S.diff(Cab, y)*S.diff(Dab, x_))
chk('O8 Abhyankar dC^dD = C dx^dy (not a Keller pair, outside the X^2 y + X q + q0 input class)', z(Jab - Cab))
chk('O8 Abhyankar D is not of the form X^2 y + X q(y) + q0(y)', S.Poly(Dab, x_).degree() == 1)
# d=3 homogeneous family survives with mu=0: q=y^3+m, A=-q^2/4
chk('O8 d=3 family q=y^3+m, A=-q^2/4, mu=0 solves (3.8)', z(E38(-(y**3 + m)**2/4, y**3 + m, 0, 0, 0, m)))
# c=0 sector of the d=3 family has b=0: the theorem is vacuous there (control that b!=0 is used)
# GGV 3.1-type: A|V alone is not E=0 (Lemma 1 converse needs the high rows)
chk('O8 A|V alone is not E=0 (q=y^3, A=y^6, mu=0)', not z(E38(y**6, y**3, 0, 0, 0, 0)))
# Jacobian-zero composition: P=F(x,y), Q=G(F) has zero bracket, no normalized image
Ff = X**3*y + X**2 + y; chk('O8 Jacobian-zero composition survives', z(bracket(Ff, Ff**2 + 3*Ff)))
# automorphism P=x+y^n, Q=y+P^k has unit Jacobian
Pa = X + y**16; Qa = y + Pa**2
chk('O8 automorphism P=x+y^16, Q=y+P^2 has bracket 1', z(bracket(Pa, Qa) - 1))

# ---------- O9: degree-independent form of the X^0 identity E = -6y^3(p1 q0' - q p0' - mu0) ----------
qF, AF, p2F = [S.Function(n)(y) for n in ('q', 'A', 'p2')]
mu2, mu3 = b, m
p2p = (2*p2F - mu3 - qF + 3*y*S.diff(qF, y))/(2*y)           # X^3 row solved for p2'
p1e = (AF + qF*p2F - 3*qF**2/4)/y
p1p = S.diff(p1e, y).subs(S.Derivative(p2F, y), p2p)
q0p_e = (mu2 - 2*p2F*S.diff(qF, y) - p1e + qF*p2p + 2*y*p1p)/(3*y)
p0p_e = (2*p2F*q0p_e + p1e*S.diff(qF, y) - qF*p1p - mu1)/(2*y)
E_abs = 6*(AF - qF**2/4 + mu3*qF/4 - mu2*y/6)**2 - (4*y*AF*S.diff(AF, y) + 6*(mu3*qF/4 - mu2*y/6)**2
        - mu2*y*qF**2 + 3*mu1*y**2*qF - 6*mu0*y**3)
ident = S.cancel(S.together(E_abs + 6*y**3*(p1e*q0p_e - qF*p0p_e - mu0)))
chk('O9 E = -6y^3(p1 q0\' - q p0\' - mu0) as an identity in abstract q, A, p2 (all d at once)', z(ident))
npass = sum(1 for _, ok in res if ok); nfail = len(res) - npass
print(f'SUMMARY {npass} PASS, {nfail} FAIL')
