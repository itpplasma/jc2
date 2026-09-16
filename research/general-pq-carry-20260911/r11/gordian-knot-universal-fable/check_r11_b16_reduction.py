"""Independent oracle for R11-10 (B16 m0=0: the cover system is one equation).

Predictions stated BEFORE running (see 10-b16-m0-zero-single-divisibility.md):
 P1 Lifts along y=(z^2-1)/4 are EVEN in z; and L = 1-2U+G, V = 4(U-1)/(z^2-1)
    + 2U'/z are the literal lifts of ell = y^3 cpoly^2/2 - 2u + 1 and
    v = (u-1+y u_y)/y.  V is automatically a polynomial.
 P2 Theorem 2.1: with M=(L+z)/(z-1) and L EVEN, P2 and P3 hold IDENTICALLY.
    Checked for a general even L, so it is not a fixture artefact.
 P3 Corollary 2.2: M(z)M(-z) = (z^2-L^2)/(z^2-1), and P1 is the lift of
    P = 3(ell^2-1-4y) - 8u(u-1+y u_y) = 0.
 P4 Identities (10)-(13): M=(1+z)N(s)-z, M(-1)=1, M(1)=2N(1)-1,
    M(z)M(-z)=(1-s)N^2+2sN-s, 2U=1+s+(1-s)N+G, U(+-1)=1,
    (1-s)(M M~) = T^2-z^2.
 P5 kappa identities (14)-(18) at d=5,6,7, including deg Psi = 8d-6 and
    lc(W)=2(4d-3)lc(G).
 P6 Theorem 5.1: 2 lc(U) = -lc(N) + lc(Cbar)^2/128 holds identically in d and
    theta for R10-06's leading marks, and numerically at d=5..11 on both
    branches theta = +- sqrt(d/3).
 P7 Corollary 2.4: deg_y P = 4d-2, so 4d-1 equations against 3d-5 free
    coefficients: overdetermined by d+4.
 P8 The fact that refutes the withdrawn claim W2: V is DETERMINED by U, so P1
    cannot be read as a definition of V.
No Groebner basis over Q.
"""
import sympy as sp

y, z, s = sp.symbols('y z s')
fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

YOFZ = (z**2 - 1)/4

def lift(f):
    return sp.expand(f.subs(y, YOFZ))

# ---- P1 / P8: the lifts, and V determined by U ------------------------------
ok1 = ok8 = True
for coeffs_u, coeffs_c in [([3, -1, 2, 1, -2, 4, 1, 1, -1, 2], [2, -1, 3]),
                           ([1, 2, -1, 1, 1, -3, 2], [1, 1, -2, 1])]:
    u = sum(sp.Rational(c)*y**i for i, c in enumerate(coeffs_u))
    u = u + (1 - u.subs(y, 0))                     # u(0)=1
    cpoly = sum(sp.Rational(c)*y**i for i, c in enumerate(coeffs_c))
    ell = sp.expand(y**3*cpoly**2/2 - 2*u + 1)
    v = sp.cancel((u - 1 + y*sp.diff(u, y))/y)
    U, L, V, Cb = lift(u), lift(ell), lift(v), lift(cpoly)
    G = sp.expand(((z**2 - 1)**3/128)*Cb**2)
    ok1 = ok1 and all(sp.simplify(sp.expand(X - X.subs(z, -z))) == 0
                      for X in (U, L, V, Cb))            # all even
    ok1 = ok1 and sp.simplify(sp.expand(L - (1 - 2*U + G))) == 0
    Vf = sp.cancel(4*(U - 1)/(z**2 - 1) + 2*sp.diff(U, z)/z)
    ok1 = ok1 and sp.simplify(sp.expand(V - Vf)) == 0 \
        and sp.simplify(sp.denom(sp.cancel(Vf))) == 1
    ok8 = ok8 and sp.simplify(sp.expand(V - Vf)) == 0
report(ok1, 'P1 lifts are even; L=1-2U+G and V=4(U-1)/(z^2-1)+2U /z are the '
            'literal lifts; V is a polynomial')
report(ok8, 'P8 V is DETERMINED by U (refutes the withdrawn claim W2 that V may '
            'be treated as a free unknown defined by P1)')

# ---- P2: Theorem 2.1 for a GENERAL even L ----------------------------------
Lg = sp.Function('Lg')(z**2)                  # a general even function of z
Mg = (Lg + z)/(z - 1)
Mgm = Mg.subs(z, -z)
p2 = sp.simplify(sp.expand(sp.together((z - 1)*Mg + (z + 1)*Mgm - 2*z)))
report(sp.simplify(p2) == 0, 'P2a P2 holds identically for any even L')
Ug = sp.Symbol('Ug'); Gg = sp.Symbol('Gg')
# P3 with L = 1 - 2U + G substituted
p3 = sp.simplify(sp.expand(2*Ug - (1 + z) + (z - 1)*((1 - 2*Ug + Gg + z)/(z - 1)) - Gg))
report(sp.simplify(p3) == 0, 'P2b P3 holds identically once L=1-2U+G')

# ---- P3/P4: M M~ and the N-identities ---------------------------------------
ok34 = True
for coeffs_u, coeffs_c in [([3, -1, 2, 1, -2, 4, 1, 1, -1, 2], [2, -1, 3])]:
    u = sum(sp.Rational(c)*y**i for i, c in enumerate(coeffs_u))
    u = u + (1 - u.subs(y, 0))
    cpoly = sum(sp.Rational(c)*y**i for i, c in enumerate(coeffs_c))
    ell = sp.expand(y**3*cpoly**2/2 - 2*u + 1)
    U, L, Cb = lift(u), lift(ell), lift(cpoly)
    G = sp.expand(((z**2 - 1)**3/128)*Cb**2)
    M = sp.cancel((L + z)/(z - 1))
    ok34 = ok34 and sp.simplify(sp.denom(M)) == 1
    prod = sp.expand(M*M.subs(z, -z))
    ok34 = ok34 and sp.simplify(sp.expand(prod - (z**2 - L**2)/(z**2 - 1))) == 0
    T = sp.expand(-L)
    N = sp.cancel((T - z**2)/(1 - z**2))
    ok34 = ok34 and sp.simplify(sp.denom(N)) == 1
    ok34 = ok34 and sp.simplify(sp.expand(M - ((1 + z)*N - z))) == 0
    ok34 = ok34 and sp.simplify(M.subs(z, -1) - 1) == 0
    ok34 = ok34 and sp.simplify(sp.expand(prod - ((1 - z**2)*N**2 + 2*z**2*N - z**2))) == 0
    ok34 = ok34 and sp.simplify(sp.expand(2*U - (1 + z**2 + (1 - z**2)*N + G))) == 0
    ok34 = ok34 and sp.simplify(U.subs(z, 1) - 1) == 0 \
        and sp.simplify(U.subs(z, -1) - 1) == 0
    ok34 = ok34 and sp.simplify(sp.expand((1 - z**2)*prod - (T**2 - z**2))) == 0
    # P1 is the lift of P=0
    v = sp.cancel((u - 1 + y*sp.diff(u, y))/y)
    P_plane = sp.expand(3*(ell**2 - 1 - 4*y) - 8*u*(u - 1 + y*sp.diff(u, y)))
    P1_cover = sp.expand(2*U*lift(v)*(z**2 - 1) + 3*(z**2 - L**2))
    # lift(P) = -P1_cover: the same equation, opposite sign
    ok34 = ok34 and sp.simplify(sp.expand(lift(P_plane) + P1_cover)) == 0
report(ok34, 'P3/P4 M M~=(z^2-L^2)/(z^2-1), identities (10)-(13), and P1 is '
             'exactly the lift of the plane equation P=0')

# ---- P5: kappa identities ---------------------------------------------------
ok5 = True
for dd, Cc in [(5, [2, -1, 3, 1]), (6, [1, 1, -1, 2, 3]),
               (7, [1, -1, 2, 1, 3, 1])]:   # deg_y cpoly = d-2
    cpoly = sum(sp.Rational(c)*y**i for i, c in enumerate(Cc))
    assert sp.degree(cpoly, y) == dd - 2, ('bad cpoly fixture', dd)
    Cb = lift(cpoly)
    kap = sp.expand((z**2 - 1)*Cb/8)
    Q = sp.expand(kap**2)
    G = sp.expand(((z**2 - 1)**3/128)*Cb**2)
    A, B = sp.expand(1 + z + G), sp.expand(1 - z + G)
    ok5 = ok5 and sp.simplify(sp.expand(G - (z**2 - 1)*Q/2)) == 0
    ok5 = ok5 and sp.simplify(sp.expand(A.subs(z, -z) - B)) == 0
    ok5 = ok5 and sp.simplify(sp.expand(2*A - ((z**2 - 1)*Q + 2*(1 + z)))) == 0
    Ah, Bh = sp.cancel(A/(z + 1)), sp.cancel(B/(z - 1))
    ok5 = ok5 and sp.simplify(sp.expand(2*Ah - ((z - 1)*Q + 2))) == 0
    Psi = sp.expand((z**2 - 1)*Q**2 + 4*Q - 4)
    ok5 = ok5 and sp.simplify(sp.expand(4*Ah*Bh - Psi)) == 0
    ok5 = ok5 and sp.simplify(sp.expand((z**2 - 1)*Psi
                                        - (((z**2 - 1)*Q + 2)**2 - 4*z**2))) == 0
    Wr = sp.expand(A*sp.diff(B, z) - sp.diff(A, z)*B)
    ok5 = ok5 and sp.simplify(sp.expand(Wr - 2*(z*sp.diff(G, z) - (1 + G)))) == 0
    ok5 = ok5 and sp.degree(Wr, z) == 4*dd - 2 \
        and sp.simplify(sp.LC(sp.Poly(Wr, z)) - 2*(4*dd - 3)*sp.LC(sp.Poly(G, z))) == 0
report(ok5, 'P5 kappa identities (14)-(18) at d=5,6,7 including deg and lc of W')

# ---- P6: Theorem 5.1 --------------------------------------------------------
dd_, th_ = sp.symbols('dd_ th_', positive=True)
xi_ = (dd_ + th_)/(2*(2*dd_ - 1)); lam_ = 1/(4*(2*th_ + 1)); b_ = xi_**2
lcC = (1/xi_)*sp.Rational(1, 4)**(dd_ - 2)
lcU = (lam_/b_)*sp.Rational(1, 4)**(2*dd_ - 1)
lcN = ((sp.Rational(1, 2) - 2*lam_)/b_)*sp.Rational(1, 4)**(2*dd_ - 1)
resid = sp.simplify(sp.powsimp(sp.expand(2*lcU - (-lcN + lcC**2/128)), force=True))
report(sp.simplify(resid) == 0,
       'P6a Theorem 5.1: 2lc(U) = -lc(N)+lc(Cbar)^2/128 identically in d,theta')
ok6b = all(sp.simplify(sp.radsimp((2*lcU - (-lcN + lcC**2/128)).subs(
    {dd_: dv, th_: sg*sp.sqrt(sp.Rational(dv, 3))}))) == 0
    for dv in range(5, 12) for sg in (1, -1))
report(ok6b, 'P6b (20) verified numerically at d=5..11 on both theta branches')

# ---- P7: the corrected count ------------------------------------------------
ok7 = True
for dd in range(5, 15):
    eqs = 4*dd - 1                 # coefficients of P, deg_y P = 4d-2
    free = 2*dd + (dd - 1) - 4     # u (2d coeffs) + cpoly (d-1) - 4 marks
    ok7 = ok7 and (eqs - free) == dd + 4
report(ok7, 'P7 Corollary 2.4: 4d-1 equations vs 3d-5 free coefficients, '
            'overdetermined by d+4 (grows with d)')

# ---- P9: Corollary 2.5, the top coefficient of (9) is theta^2 = d/3 ---------
th2 = sp.Symbol('th2')
lam2 = 1/(4*(2*th2 + 1))
lhs_lc = 3*(sp.Rational(1, 2) - 2*lam2)**2
rhs_lc = 16*sp.Symbol('dv')*lam2**2
rel = sp.simplify(sp.together(sp.expand(lhs_lc - rhs_lc)))
num = sp.numer(sp.cancel(rel))
report(sp.simplify(sp.expand(num - (3*th2**2 - sp.Symbol('dv')))) == 0
       or sp.simplify(sp.factor(num)/(3*th2**2 - sp.Symbol('dv'))).is_number,
       'P9a Corollary 2.5: equating the degree-(4d-2) coefficients of (9) gives '
       'exactly 3 theta^2 = d  (numerator %s)' % sp.factor(num))
ok9b = True
for dv in range(5, 12):
    for sg in (1, -1):
        tv = sg*sp.sqrt(sp.Rational(dv, 3))
        ok9b = ok9b and sp.simplify(sp.radsimp(
            rel.subs({th2: tv, sp.Symbol('dv'): dv}))) == 0
report(ok9b, 'P9b the top coefficient of (9) is automatically satisfied at '
             'd=5..11 on both theta branches')
ok9c = all((4*dd - 2) - (2*dd + (dd - 1) - 4) == dd + 3 for dd in range(5, 15))
report(ok9c, 'P9c sharpened count: 4d-2 effective equations vs 3d-5 free, '
             'overdetermined by d+3')
# lc(ell) is forced, not assumed
xi2 = sp.Symbol('xi2'); b2 = xi2**2
report(sp.simplify((1/(2*b2) - 2*lam2/b2) - (sp.Rational(1, 2) - 2*lam2)/b2) == 0,
       'P9d lc(ell)=(1/2-2 lambda)/b is forced by lc(cpoly)=1/xi and lc(u)=lambda/b')

# ---- P10: Theorems 7.1-7.3, the triangular elimination ----------------------
def elim_test(dv):
    th = sp.Symbol('th'); lam = 1/(4*(2*th + 1))
    xi = (dv + th)/(2*(2*dv - 1)); bb = xi**2
    us = sp.symbols('u0:%d' % (2*dv)); cs = sp.symbols('c0:%d' % (dv - 1))
    uu = sum(us[i]*y**i for i in range(2*dv))
    cp = sum(cs[i]*y**i for i in range(dv - 1))
    el = sp.expand(y**3*cp**2/2 - 2*uu + 1)
    Pp = sp.Poly(sp.expand(3*(el**2 - 1 - 4*y)
                           - 8*uu*(uu - 1 + y*sp.diff(uu, y))), y)
    subs0 = {us[2*dv - 1]: lam/bb, cs[dv - 2]: 1/xi}
    ok = True
    for k in range(1, 2*dv):
        tgt = us[2*dv - 1 - k]
        coef = sp.expand(Pp.coeff_monomial(y**(4*dv - 2 - k)))
        ok = ok and sp.simplify(sp.expand(sp.diff(coef, tgt, 2))) == 0   # linear
        lin = sp.simplify(sp.together(sp.diff(coef, tgt).subs(subs0)))
        pred = -(1/bb)*(6 + lam*(32*dv - 8*k - 24))
        ok = ok and sp.simplify(sp.together(lin - pred)) == 0
    return ok

report(all(elim_test(dv) for dv in (5, 6)),
       'P10a Theorem 7.1: the y^(4d-2-k) coefficient is LINEAR in u_(2d-1-k) '
       'with pivot -(1/b)[6+lambda(32d-8k-24)], verified at d=5,6 for all k')

# Theorem 7.2: pivots never vanish
thv = sp.Symbol('thv'); dv_ = sp.Symbol('dv_'); kv = sp.Symbol('kv')
lam_ = 1/(4*(2*thv + 1))
zero_cond = sp.numer(sp.together(6 + lam_*(32*dv_ - 8*kv - 24)))
kroots = sp.solve(zero_cond, kv)
report(len(kroots) == 1 and sp.simplify(kroots[0] - (4*dv_ + 6*thv)) == 0,
       'P10b Theorem 7.2: pi_k = 0 iff k = 4d + 6 theta')
ok10c = True
for dvv in range(2, 60):
    for sg in (1, -1):
        kb = 4*dvv + 6*sg*sp.sqrt(sp.Rational(dvv, 3))
        ok10c = ok10c and not (0 <= sp.N(kb) <= 2*dvv - 1)
report(ok10c, 'P10c no admissible k solves it, d=2..59, both branches')
ok10d = all(4*dvv**2 - 8*dvv + 1 > 0 for dvv in range(2, 2000))
report(ok10d, 'P10d the uniform inequality 4d^2-8d+1>0 holds for d>=2 '
              '(checked to 1999; it is increasing, so it holds for all d>=2)')
ok10e = all((2*dvv - 1) + 2 == 2*dvv + 1 and (2*dvv + 1) - (dvv - 2) == dvv + 3
            for dvv in range(5, 30))
report(ok10e, 'P10e Corollary 7.3 count: 2d+1 equations in d-2 unknowns, '
              'overdetermined by d+3, matching Corollary 2.4')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-10; B16 is NOT proved, no stratum is '
      'excluded, the m0!=0 sector is untouched; claims W1 and W2 are withdrawn.')
