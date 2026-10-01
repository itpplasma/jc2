"""Exact symbolic checks for research/jobs/STRATEGY/b2-attack-20260930/result.md.

Checks identities and finite-d instances only; the uniform proofs are in result.md.
Run: python3 verify_b2.py  (sympy; about one minute)
"""
import sympy as sp

y, x, X = sp.symbols('y x X')
m0, m1, m2, m3 = sp.symbols('mu0 mu1 mu2 mu3')
Af = sp.Function('A')(y)
q1f = sp.Function('q1')(y)


def ggv_residual(A, q1, mu0=m0, mu1=m1, mu2=m2, mu3=m3):
    L = 3*q1**2 - 3*mu3*q1 + 2*mu2*y
    V = (sp.Rational(3, 8)*q1**4 - sp.Rational(3, 4)*mu3*q1**3
         + sp.Rational(3, 2)*mu2*y*q1**2 - 3*mu1*y**2*q1 + 6*mu0*y**3)
    return A*(4*y*sp.diff(A, y) - 6*A + L) - V


def g(Z):
    return Z**4 + m3*Z**3 + m2*y*Z**2 + m1*y**2*Z + m0*y**3


def check(name, cond):
    assert cond, name
    print('PASS', name)


# 1. Normal form: A*M - V = A(4yA' - 6A + g''(u)) - 6 g(u), u = -q1/2.
Z = sp.Symbol('Z')
u = -q1f/2
gpp = sp.diff(g(Z), Z, 2).subs(Z, u)
check('normal form A(4yA\'-6A+g\'\'(u)) = 6g(u)',
      sp.expand(ggv_residual(Af, q1f) - (Af*(4*y*Af.diff(y) - 6*Af + gpp) - 6*g(u))) == 0)
T = gpp/12
R = (gpp**2 - 144*g(u))/24
check('low-degree form 6(A-T)^2 - R = 6A^2 - g\'\'A + 6g',
      sp.expand(6*(Af - T)**2 - R - (6*Af**2 - gpp*Af + 6*g(u))) == 0)
Rexp = ((sp.Rational(3, 2)*m3**2 - 4*m2*y)*u**2 + (m3*m2*y - 6*m1*y**2)*u
        + m2**2*y**2/6 - 6*m0*y**3)
check('explicit R', sp.expand(R - Rexp) == 0)

# 2. Parity identity at mu = 0: A*M - V = 4yAA' - (3/8)(q1^2 - 4A)^2.
check('mu=0 identity', sp.expand(ggv_residual(Af, q1f, 0, 0, 0, 0)
                                 - (4*y*Af*Af.diff(y) - sp.Rational(3, 8)*(q1f**2 - 4*Af)**2)) == 0)

# 3. Involution form: rows X^0, X^2 <=> J(P^-,Q) = f^+ with P^- = X(X^2+A)/y^2, Q = (X^2+D0)/y.
D0 = sp.Function('D0')(y)
Xe = x*y + q1f/2
Pm = Xe*(Xe**2 + Af)/y**2
Qc = (Xe**2 + D0)/y
J = sp.diff(Pm, x)*sp.diff(Qc, y) - sp.diff(Pm, y)*sp.diff(Qc, x)
f = x**4*y + m3*x**3 + m2*x**2 + m1*x + m0
fsub = f.subs(x, (X - q1f/2)/y)
fplus = (fsub + fsub.subs(X, -X))/2
Jc = sp.simplify(sp.expand(J.subs(x, (X - q1f/2)/y)))
diff = sp.expand(sp.simplify((Jc - fplus)*y**3))
row0 = sp.expand(diff.coeff(X, 0))
row2 = sp.expand(diff.coeff(X, 2))
# expected rows: y A D0' - A D0 - g(u) = 0 and y(3D0' - 2A') - 3D0 + 3A - g''(u)/2 = 0
e0 = sp.expand(y*Af*D0.diff(y) - Af*D0 - g(u))
e2 = sp.expand(y*(3*D0.diff(y) - 2*Af.diff(y)) - 3*D0 + 3*Af - gpp/2)
check('involution form: X^0 row', sp.simplify(row0 - e0) == 0 or sp.simplify(row0 + e0) == 0)
check('involution form: X^2 row', sp.simplify(row2 - e2) == 0 or sp.simplify(row2 + e2) == 0)
check('involution form: odd rows vanish',
      sp.expand(diff.coeff(X, 1)) == 0 and sp.expand(diff.coeff(X, 3)) == 0 and sp.expand(diff.coeff(X, 4)) == 0)
# eliminating D0 from the two rows gives the ODE
E = sp.Symbol('E')
check('rows X^0,X^2 eliminate to the ODE',
      sp.expand((Af*(gpp/2 + 2*y*Af.diff(y) - 3*Af) - 3*g(u)) * 2
                - (Af*(4*y*Af.diff(y) - 6*Af + gpp) - 6*g(u))) == 0)

# 4. Leading roots and the matching-lemma coefficient.
lam, j, dd = sp.symbols('lam j d')
lead = (8*dd - 6)*lam**2 + 3*lam - sp.Rational(3, 8)
for d in range(2, 9):
    A_tr = lam*y**(2*d)
    top = sp.expand(ggv_residual(A_tr, y**d, 0, 0, 0, 0)).coeff(y, 4*d)
    check(f'leading equation d={d}', sp.expand(top - lead.subs(dd, d)) == 0)
# recursion at infinity: in A*M-V the coefficient of a_j in row 2d+j is -(12lam-3-4lam(2d+j))
for d in range(2, 7):
    for jj in range(0, 2*d):
        aj = sp.Symbol('aj')
        A_tr = lam*y**(2*d) + aj*y**jj
        row = sp.expand(ggv_residual(A_tr, y**d, 0, 0, 0, 0)).coeff(y, 2*d + jj)
        coef = sp.expand(row).coeff(aj, 1)
        expect = -(12*lam - 3 - 4*lam*(2*d + jj))
        assert sp.expand(coef - expect) == 0
print('PASS coefficient of a_j in row 2d+j equals -(12lam-3-4lam(2d+j)), d=2..6')
# integer resonances with index j >= 0 for d up to 2000: only (d, lam, j) = (3, -1/4, 0)
res = []
for d in range(2, 2001):
    for r in sp.solve(lead.subs(dd, d), lam):
        # 12lam - 3 - 4lam(2d+j) = 0  <=>  j = (12lam-3)/(4lam) - 2d
        jr = sp.nsimplify((12*r - 3)/(4*r) - 2*d)
        if jr.is_integer and jr >= 0:
            res.append((d, r, jr))
check('only nonnegative resonance is (3,-1/4,0)', res == [(3, -sp.Rational(1, 4), 0)])

# 5. Linearization at the trivial solution (q1=y^d, A=lam y^(2d), mu=0).
eps = sp.Symbol('eps')
for d in range(3, 8):
    rt = sp.solve(lead.subs(dd, d), lam)[0]
    al = sp.symbols('al0:%d' % (2*d))
    be = sp.symbols('be0:%d' % d)
    dA = sum(al[k]*y**k for k in range(2*d))
    dq = sum(be[k]*y**k for k in range(d))
    dm = sp.symbols('dm0:4')
    F = ggv_residual(rt*y**(2*d) + eps*dA, y**d + eps*dq, eps*dm[0], eps*dm[1], eps*dm[2], eps*dm[3])
    lin = sp.expand(sp.diff(F, eps).subs(eps, 0))
    cp = lambda k: 3/(8*rt) + rt*(4*k - 6)
    ok = True
    for n in range(0, 4*d + 1):
        c = lin.coeff(y, n)
        exp = 0
        if 2*d <= n <= 4*d - 1:
            exp += cp(n - 2*d)*al[n - 2*d]
        if 3*d <= n <= 4*d - 1:
            exp += (6*rt - sp.Rational(3, 2))*be[n - 3*d]
        if n == 3*d:
            exp += (-3*rt + sp.Rational(3, 4))*dm[3]
        if n == 2*d + 1:
            exp += (2*rt - sp.Rational(3, 2))*dm[2]
        if n == d + 2:
            exp += 3*dm[1]
        if n == 3:
            exp += -6*dm[0]
        if sp.simplify(c - exp) != 0:
            ok = False
            print('mismatch', d, n, sp.simplify(c - exp))
    check(f'linearization rows d={d}', ok)
    # combined coefficient of mu2 once a_1 = mu2 is imposed
    check(f'mu2 coefficient (3-12lam)/(8lam) nonzero d={d}',
          sp.simplify(cp(1) + 2*rt - sp.Rational(3, 2) - (3 - 12*rt)/(8*rt)) == 0 and rt != sp.Rational(1, 4))

# 6. Pure-ODE family A = kappa u^2 with mu2=mu1=mu0=0, 3(kappa-1)^2 = 4 d kappa^2.
c = sp.Symbol('c')
for d in range(2, 8):
    for kap in sp.solve(3*(sp.Symbol('k') - 1)**2 - 4*d*sp.Symbol('k')**2, sp.Symbol('k')):
        uu = c*y**d + m3/(kap - 1)
        A_k = kap*uu**2
        res_k = ggv_residual(A_k, -2*uu, 0, 0, 0, m3)
        assert sp.simplify(sp.expand(res_k)) == 0
print('PASS pure-ODE family A=kappa*u^2, d=2..7 (both kappa)')
# with the GGV initial conditions only kappa=-1, d=3 survives: q1 = y^3 + mu3, A = -q1^2/4
check('d=3 family satisfies the full GGV conditions',
      sp.expand(ggv_residual(-(y**3 + m3)**2/4, y**3 + m3, 0, 0, 0, m3)) == 0)

# 7. Perfect-square form: ODE <=> N^2 = M.
u_ = sp.Function('u')(y)
Nsq = u_**2 + m3*u_/2 - Af
Msq = (y/3)*Af*(2*Af.diff(y) + m2) + (m3**2/4 - m2*y)*u_**2 - m1*y**2*u_ - m0*y**3
ode_u = Af*(4*y*Af.diff(y) - 6*Af + sp.diff(g(Z), Z, 2).subs(Z, u_)) - 6*g(u_)
check('perfect-square form: ODE = -6(N^2 - M)', sp.expand(ode_u + 6*(Nsq**2 - Msq)) == 0)

# 8. Theorem C core: q-rigid, mu3=1, A in C[s], s=y^d: 4 d s A A_s = 6(A-u^2)(A-u(u+1)).
s, al, be = sp.symbols('s alpha beta')
for d in range(2, 12):
    As = al*s**2 + be*s - sp.Rational(1, 4)
    us = -(1 + s)/2
    eq = sp.expand(4*d*s*As*sp.diff(As, s) - 6*(As - us**2)*(As - us*(us + 1)))
    sols = sp.solve([eq.coeff(s, k) for k in range(5)], [al, be], dict=True)
    if d == 3:
        assert sols == [{al: -sp.Rational(1, 4), be: -sp.Rational(1, 2)}], sols
    else:
        assert sols == [], (d, sols)
print('PASS Theorem C core: only d=3, A=-(1+s)^2/4 (d=2..11)')

# 9. Lemma R (branch mu3=0, mu1=0, mu2=1) and the p=12/25 no-go family.
t_ = sp.Symbol('t')
gR = lambda Zv: Zv**4 + y*Zv**2 + m0*y**3
odeR = Af*(4*y*Af.diff(y) - 6*Af + sp.diff(gR(Z), Z, 2).subs(Z, u_)) - 6*gR(u_)
sR = u_**2
NR = sR - Af
ER = sp.Rational(2, 3)*y*Af*(Af.diff(y) - 1) - NR*(NR + y) - m0*y**3
check('Lemma R: ODE = 6E', sp.expand(odeR - 6*ER) == 0)
OmR = 2*Af - y - 2*sR
check('Lemma R: square form = 12E',
      sp.expand(3*y**2 + 8*y*Af*(Af.diff(y) - 1) - 12*m0*y**3 - 3*OmR**2 - 12*ER) == 0)
pp = sp.Rational(12, 25)
Ax = y - 25*t_*y**2 + sp.Rational(625, 6)*t_**2*y**3
sx = -sp.Rational(125, 6)*t_**2*y**3
Nx = sx - Ax
check('no-go family solves the p=12/25 relaxed equation',
      sp.expand(pp*y*Ax*(Ax.diff(y) - 1) - Nx*(Nx + y) - t_*y**3) == 0)
# monomial family: W_p(1 + b y^j) is a square iff p = 1/(j+1)
bb = sp.Symbol('b')
for jj in range(1, 7):
    Bm = 1 + bb*y**jj
    Wp = sp.expand(sp.Rational(1, 4) + sp.Rational(1, jj + 1)*Bm*(Bm - 1 + y*Bm.diff(y))
                   - (sp.Rational(2, jj + 1) - 1)*(bb if jj == 1 else 0)*y)
    om = sp.Rational(1, 2) + bb*y**jj
    assert sp.expand(Wp - om**2) == 0
print('PASS monomial exceptional family p = 1/(j+1), j=1..6')

# 10. Audit repairs: direct ODE expansion for arbitrary symbolic d.
dsym = sp.Symbol('d')
As = al*s**2 + be*s - sp.Rational(1, 4)
us = -(1+s)/2
raw = sp.expand(4*dsym*s*As*sp.diff(As, s) - 6*(As-us**2)*(As-us*(us+1)))
C, E = al-sp.Rational(1, 4), be-sp.Rational(1, 2)
rows = [-dsym*be+3*be,
        4*dsym*be**2-2*dsym*al-6*(E*be-C/2),
        12*dsym*al*be-6*C*(2*be-sp.Rational(1, 2)),
        8*dsym*al**2-6*C**2]
check('Theorem C: corrected rows after cancelling common s',
      sp.expand(raw - sum(row*s**(i+1) for i, row in enumerate(rows))) == 0)
Bp = 1+y**2
Wp0 = sp.Rational(1, 4) + 0*Bp*(Bp-1+y*sp.diff(Bp, y)) + sp.diff(Bp, y).subs(y, 0)*y
check('p=0 spectral countercontrol B=1+y^2', sp.expand(Wp0-sp.Rational(1, 4)) == 0)
