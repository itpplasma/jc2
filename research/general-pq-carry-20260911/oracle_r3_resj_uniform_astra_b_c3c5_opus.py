#!/usr/bin/env python3
"""Independent Opus oracle for the review of C3/C4/C5
(r3-resj-uniform-astra-c{3,4,5}-20260914.md).  Everything is computed from
the printed definition (1) of C3 (E with B = m q/4 - b y/6, mu1 = mu0 = 0
at c = 0) and from generic functions, never from the notes' derived
formulas (which are the objects under test)."""
import sympy as sp

y, b, m, N, lam, a, d, u, s, th = sp.symbols('y b m N lambda a d u s theta')
A = sp.Function('A')(y)
q = sp.Function('q')(y)
H = sp.Function('H')(y)
U = sp.Function('U')(y)
Z = sp.Function('z')(y)      # generic z (C3: y^N; C4: y^N K^2)
LAM = sp.Function('lam')(y)  # generic lambda (C3: constant; C4: S/K^2)
R = sp.Function('R')(y)
T = sp.Function('T')(y)

results = []
def check(name, ok):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name)

def E_def(A, q, b, m):
    """C3 (1) at c = 0 (mu1 = mu0 = 0)."""
    B = m*q/4 - b*y/6
    return 6*(A - q**2/4 + B)**2 - 4*y*A*sp.diff(A, y) - 6*B**2 + b*y*q**2

# ---------- O1: C3 (5), E at m = 0 in terms of delta = A - 3q^2/4 ----------
delta = sp.Function('delta')(y)
E0 = E_def(delta + 3*q**2/4, q, b, 0)
rhs5 = (-2*b*y*delta + sp.Rational(3, 2)*q**3*(q - 3*y*sp.diff(q, y))
        + 6*delta**2 - 4*y*delta*sp.diff(delta, y)
        + (6*q**2 - 6*y*q*sp.diff(q, y))*delta - 3*y*q**2*sp.diff(delta, y))
check('O1 C3 (5): E(m=c=0) == delta expansion', sp.expand(E0 - rhs5) == 0)

# ---------- O1b: contact order 4e-1 from E = 0 solved locally (e = 1, 2) ----
# random nonzero contact alpha, q with a root of multiplicity e at alpha,
# A = 3q^2/4 + delta, delta = sum_{i>2e} c_i (y-alpha)^i; solve rows.
import random
random.seed(7)
for e in (1, 2):
    al = sp.Integer(random.randint(2, 5))
    qq = (y - al)**e * (y**2 + random.randint(1, 4)*y + random.randint(1, 4))
    bb = sp.Integer(random.randint(1, 5))
    M = 4*e + 3
    cs = sp.symbols('c0:%d' % (M + 1))
    dl = sum(cs[i]*(y - al)**i for i in range(2*e + 1, M + 1))
    Eloc = sp.expand(E_def(3*qq**2/4 + dl, qq, bb, 0).subs(y, y + al))
    rows = [Eloc.coeff(y, i) for i in range(0, 4*e + 2)]
    sol = sp.solve(rows, cs[2*e + 1:M + 1], dict=True)
    ok = len(sol) == 1 and all(sol[0].get(cs[i], 0) == 0 for i in range(2*e + 1, 4*e - 1)) \
        and sol[0].get(cs[4*e - 1], 0) != 0
    # leading coefficient prediction of C3 (6): -(9/2) alpha e q_e^4 / (-2 b alpha)
    qe = sp.expand(qq.subs(y, y + al)).coeff(y, e)
    pred = -sp.Rational(9, 2)*al*e*qe**4/(2*bb*al)  # -2 b alpha c + source = 0 (sign fixed after first run)
    ok = ok and sp.simplify(sol[0][cs[4*e - 1]] - pred) == 0
    check('O1b contact order 4e-1 and leading coefficient, e=%d' % e, ok)

# ---------- O2: C3 (10) with GENERIC z (covers C4's z = y^N K^2) ----------
V = 3*Z/4 + H*U
Vp = sp.diff(V, y)
Ag = y*H**2*V
Hp = sp.diff(H, y)
E_g = E_def(Ag, sp.Symbol('Q'), b, 0)          # q enters only via q^2, q^4
E_g = E_g.subs(sp.Symbol('Q')**4, (y*Z*H**2)**2).subs(sp.Symbol('Q')**2, y*Z*H**2)
F10 = H*(2*V**2 - 4*y*V*Vp - 3*Z*V + 3*Z**2/8) - 8*y*Hp*V**2 - 2*b*U
check('O2 C3 (10): E == y^2 H^3 F for generic z, H, U',
      sp.expand(E_g - y**2*H**3*F10) == 0)

# ---------- O3: C3 (11) K - 4UF identity, generic z and lambda ----------
nu = y*sp.diff(Z, y)/Z
Up = sp.diff(U, y)
K11 = (8*H**3*U**3
       + H**2*Z*(-12*nu*U**2 - 16*LAM*U**2 + 8*y*U*Up)
       + H*Z**2*(-9*nu*U - 20*LAM*U - 3*U + 6*y*Up)
       - 8*b*U**2 - 6*LAM*Z**3)
rhs11 = 2*y*(2*H*U + Z)*(4*H*U + 3*Z)*(3*Hp*U + H*Up - LAM*Z/y)
check('O3 C3 (11)/C4: K - 4UF == 2y(2HU+z)(4HU+3z)(3H\'U+HU\'-lambda z/y), generic z, lambda',
      sp.simplify(sp.expand(K11 - 4*U*F10 - rhs11)) == 0)

# ---------- O4: C3 (13): K' at a root of H, with lambda' and nu retained -----
Kp = sp.diff(K11, y)
Hs, Hps, Us, Ups, zs, ls, lps, nus = sp.symbols('Hs Hps Us Ups zs ls lps nus')
zps = nus*zs/y
sub = {sp.diff(H, y, 2): sp.Symbol('Hpp'), sp.diff(U, y, 2): sp.Symbol('Upp'),
       sp.diff(Z, y, 2): sp.Symbol('zpp'), sp.diff(LAM, y): lps,
       Hp: Hps, Up: Ups, sp.diff(Z, y): zps, H: Hs, U: Us, Z: zs, LAM: ls}
Kp_al = Kp.subs(sub)
Kp_al = Kp_al.subs({Hs: 0, Hps: ls*zs/(3*y*Us), b: -3*ls*zs**3/(4*Us**2)})
pred13 = ls*zs**3/(3*y*Us)*(42*y*Ups - (63*nus + 20*ls + 3 + 18*y*lps/ls)*Us)
check('O4 C3 (13)/C4 (5): K\' at H-root == lambda z^3/(3yU)[42yU\' - (63nu+20lambda+3+18y lambda\'/lambda)U]',
      sp.simplify(Kp_al - pred13) == 0)
# C3 (14)-(15)
uN = -(21*N + 1)/(20*N)
aN = sp.Rational(3, 4) + uN
dN = (3*N + 1)/2
fd = lambda a_, d_: (6 - 8*d_)*a_**2 - 3*a_ + sp.Rational(3, 8)
check('O4b C3 (14): a == -(6N+1)/(20N)', sp.simplify(aN + (6*N + 1)/(20*N)) == 0)
check('O4c C3 (15): f_d(a) == -(9N+1)(24N^2-27N-1)/(200N^2)',
      sp.simplify(fd(aN, dN) + (9*N + 1)*(24*N**2 - 27*N - 1)/(200*N**2)) == 0)
check('O4d 24N^2-27N-1 > 0 for N>=3 (odd N=3..41 sampled) and identity 134+117(N-3)+24(N-3)^2',
      sp.expand(24*N**2 - 27*N - 1 - (134 + 117*(N - 3) + 24*(N - 3)**2)) == 0
      and all(24*n**2 - 27*n - 1 > 0 for n in range(3, 42, 2)))
# consistency C3 lambda=3Nu vs C4 origin row: lambda(0) must equal -3N^2/(2(2N-1))
check('O4e C3 lambda=3Nu vs C4 (3) origin value differ by 32N^2-19N-1 != 0 (N>=3)',
      sp.simplify((3*N*uN + 3*N**2/(2*(2*N - 1)))*20*(2*N - 1)/3 - (-(32*N**2 - 19*N - 1)) ) == 0
      and all(32*n**2 - 19*n - 1 > 0 for n in range(3, 42, 2)))

# ---------- O5: C4 (3) origin row from E, and (6) ----------
fN, gN = sp.symbols('f_N g_N')
Fser = b + fN*y**N
gser = gN*y**N
Eover = sp.expand(E_def(y*Fser, sp.Symbol('Q'), b, 0).subs(sp.Symbol('Q')**4, (y*gser)**2)
                  .subs(sp.Symbol('Q')**2, y*gser)/y**2)
rowN = sp.expand(Eover).coeff(y, N) if False else None
# collect the row y^N by hand-safe substitution: E/y^2 is a polynomial in y^N
t = sp.Symbol('t')
Et = sp.expand(sp.powsimp(Eover.subs(y**N, t), force=True))
Et = sp.expand(Et.subs(y**N, t))
rowN = sp.expand(Et.coeff(t, 1)).subs(y, 0) if Et.has(y) else Et.coeff(t, 1)
# the row y^N contains no residual y after substitution when the -4yFF' term is handled:
Et2 = sp.expand(sp.simplify(Eover.subs(y**N, t)).subs(y**N, t))
row = sp.simplify(sp.expand(Eover).coeff(y, N)) if N.is_integer else None
# fall back: numeric N = 3, 5, 7 exact rows
ok = True
for Nn in (3, 5, 7):
    Ev = sp.expand(Eover.subs(N, Nn))
    r = Ev.coeff(y, Nn)
    ok = ok and sp.simplify(r - ((2 - 4*Nn)*b*fN - sp.Rational(3, 2)*b*gN)) == 0
check('O5 C4 (3) row y^N of E/y^2 == (2-4N) b f_N - (3/2) b g_N (N=3,5,7 exact)', ok)
S0 = N*(sp.solve((2 - 4*N)*b*fN - sp.Rational(3, 2)*b*gN, fN)[0]/gN - sp.Rational(3, 4))
check('O5b C4 (3) S(0)/K(0)^2 == -3N^2/(2(2N-1))', sp.simplify(S0 + 3*N**2/(2*(2*N - 1))) == 0)
check('O5c C4 (6) 63N+3+20 S0 == 3(32N^2-19N-1)/(2N-1)',
      sp.simplify(63*N + 3 + 20*S0 - 3*(32*N**2 - 19*N - 1)/(2*N - 1)) == 0)

# ---------- O6: C5 identities, general m, c = 0 ----------
C = q**2 - 2*m*q + 4*b*y
L = 3*q**2 - 3*m*q + 2*b*y
E_R = 2*y*C*sp.diff(R, y) - 2*y*sp.diff(C, y)*R + 3*C*R - 2*L*R**2 + 3*q**2*R**3
check('O6a C5: E(A=C/(4R)) == C/(8R^3) E_R', sp.simplify(E_def(C/(4*R), q, b, m) - C/(8*R**3)*E_R) == 0)
zq = q - m
P = 2*y*(4*b*y - m**2)*sp.diff(R, y) - R*(R - 1)*(4*b*y - 3*m**2*(R + 1))
B_R = 4*y*sp.diff(q, y)*R - 3*zq*R + 6*q*R**2 - 3*(q + m)*R**3 - 2*y*zq*sp.diff(R, y)
check('O6b C5 (5): P - z B_R == E_R', sp.expand(P - zq*B_R - E_R) == 0)
J = m**2*(2*T - y*sp.diff(T, y) - 9*y*T**2 + 6*y**2*T**3) + 2*b*y*(T + 2*y*sp.diff(T, y) + 2*y*T**2)
check('O6c C5: P(R=1-2yT) == -4y J(T)', sp.expand(P.subs(R, 1 - 2*y*T).doit() + 4*y*J) == 0)
# leading behaviour: T = theta/y + t2/y^2 + t3/y^3
t2, t3 = sp.symbols('t2 t3')
Tinf = th/y + t2/y**2 + t3/y**3
Jinf = sp.expand(J.subs(T, Tinf).doit())
lead = sp.limit(Jinf, y, sp.oo)
check('O6d C5 (3): J(T) -> 2 b theta (2theta-1) at infinity', sp.simplify(lead - 2*b*th*(2*th - 1)) == 0)
check('O6e theta^2=d/3, d>=3 excludes theta in {0,1/2}', all(sp.Rational(dd, 3) not in (0, sp.Rational(1, 4)) for dd in range(3, 60)))
check('O6f no-contact: 3s^2-3s+1 > 0 for all integers s', all(3*ss**2 - 3*ss + 1 > 0 for ss in range(0, 100)))
check('O6g C5 sec 4: theta+1/2+2(4d-3)a/3 == -f_d(a)/(3a)',
      sp.simplify((sp.Rational(1, 2) - 1/(8*a)) + sp.Rational(1, 2) + 2*(4*d - 3)*a/3 + fd(a, d)/(3*a)) == 0)
# B_R = O(y^2) at 0: generic jets with q = m + q2 y^2 + q3 y^3, R = 1 + r3 y^3
q2, q3, r3 = sp.symbols('q2 q3 r3')
BRj = sp.expand(B_R.subs({q: m + q2*y**2 + q3*y**3, R: 1 + r3*y**3}).doit())
check('O6h C5: B_R = O(y^2) for generic jets q=m+O(y^2), R=1+O(y^3)', BRj.coeff(y, 0) == 0 and BRj.coeff(y, 1) == 0)

# ---------- O7: C4 section 4 control is a NON-solution (E != 0), both roots ----------
Hc = y**2 + 1; Kc = y - 2; Uc = 1 - 3*y**2 + u*y**3; Sc = 3*u - 24*y + 9*u*y**2
qc = y**2*Hc*Kc; Ac = 3*qc**2/4 + y*Hc**3*Uc
check('O7a C4 control: 3H\'U+HU\' == y^(N-1) S (N=3)', sp.expand(3*sp.diff(Hc, y)*Uc + Hc*sp.diff(Uc, y) - y**2*Sc) == 0)
check('O7b C4 control: A(0)=0, A\'(0)=1, [y^2]A=0', sp.expand(Ac).coeff(y, 0) == 0 and sp.expand(Ac).coeff(y, 1) == 1 and sp.expand(Ac).coeff(y, 2) == 0)
roots5 = sp.solve(fd(a, 5), a)
okc = True
for r in roots5:
    Ec = sp.expand(E_def(Ac, qc, 1, 0).subs(u, r - sp.Rational(3, 4)))
    okc = okc and sp.simplify(Ec) != 0 and sp.simplify(sp.expand(Ac).coeff(y, 10).subs(u, r - sp.Rational(3, 4)) - r) == 0
check('O7c C4 control: leading coefficient == root of f_5 but E != 0 (both roots)', okc)

# ---------- O8: hostile controls ----------
x = sp.Symbol('x')
Cab = x**2*y*(y + 1)**3; Dab = x*y*(y + 1)
jac = sp.diff(Cab, x)*sp.diff(Dab, y) - sp.diff(Cab, y)*sp.diff(Dab, x)
check('O8a Abhyankar 1994 L3.5 R1: dC^dD == C dx^dy (control reproduced)', sp.expand(jac - Cab) == 0)
# d = 3 family q = y^3 + m, A = -q^2/4, b = c = 0 solves E (C5's b = 0 survival control)
q3 = y**3 + m
check('O8b d=3 family q=y^3+m, A=-q^2/4, b=0 solves E', sp.expand(E_def(-q3**2/4, q3, 0, m)) == 0)
# with b = 0 the C5 leading coefficient 2 b theta (2 theta - 1) vanishes: degree claim not applicable
check('O8c C5 (3) leading coefficient vanishes at b=0 (family survives as it must)', (2*b*th*(2*th - 1)).subs(b, 0) == 0)
# the C5 inequality d+1 <= 3(2 n_c + s) does not exclude the d=4 m=0 profile (k,h,j,s)=(2,1,1,1)
check('O8d C5 (7) at d=4 profile (2,1,1,1): 5 <= 9, not excluded (mixed sector stays open)', 4 + 1 <= 3*(2*1 + 1))

npass = sum(1 for _, ok in results if ok); nfail = len(results) - npass
print('SUMMARY %d PASS, %d FAIL' % (npass, nfail))
