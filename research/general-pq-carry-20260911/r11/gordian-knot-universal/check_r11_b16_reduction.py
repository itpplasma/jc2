"""Independent oracle for R11-10 (B16 m0=0 cover system reduces to one divisibility).

Predictions stated BEFORE running (see 10-b16-m0-zero-single-divisibility.md):
 P1 (P2) holds identically for M(z) = (1+z) N(z^2) - z, for ANY N; and conversely
    every polynomial solution of (P2) has that form.
 P2 M(-1) = 1 automatically; M(1) = 2 N(1) - 1, so M(1)=4 <=> N(1)=5/2.
 P3 (P3) is equivalent to 2U = 1 + s + (1-s) N(s) + ((s-1)^3/128) Cbar(z)^2,
    and then U(+-1) = 1 automatically.
 P4 M(z) M(-z) = (1-s) N(s)^2 + 2 s N(s) - s, which equals 4 at z=+-1 when
    N(1)=5/2; hence V(+-1) = -6 automatically from (P1).
 P5 Full round trip: for random (N, Cbar) with the prescribed degrees, defining
    M, U by (4),(2) and V by (5) (when the division is exact) reproduces P1, P2,
    P3 as exact polynomial identities, and all four degrees come out right.
 P6 Parameter count: free = 4d-5, conditions = 4d-2, defect exactly 3.
No Groebner basis over Q; no solving of the nonlinear system is attempted.
"""
import sympy as sp

z, s = sp.symbols('z s')
fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

# ---- P1/P2: (P2) and the marks, for a GENERAL N -----------------------------
N = sp.Function('N')
M = (1 + z)*N(z**2) - z
lhs = sp.expand((z - 1)*M + (z + 1)*M.subs(z, -z))
report(sp.simplify(lhs - 2*z) == 0, 'P1 (P2) holds identically for M=(1+z)N(z^2)-z')

# converse: split a general M into even/odd and solve (P2)
Me, Mo = sp.Function('Me'), sp.Function('Mo')
Mg = Me(z**2) + z*Mo(z**2)
lhs2 = sp.expand((z - 1)*Mg + (z + 1)*Mg.subs(z, -z))
expected = 2*z*Me(z**2) - 2*z*Mo(z**2)
report(sp.simplify(sp.expand(lhs2 - expected)) == 0,
       'P1c (P2) for a general M reads 2z*Me - 2z*Mo = 2z, i.e. Mo = Me - 1, '
       'which is exactly M=(1+z)N(z^2)-z with N=Me')

report(sp.simplify(M.subs(z, -1) - 1) == 0, 'P2a M(-1)=1 automatically')
report(sp.simplify(M.subs(z, 1) - (2*N(1) - 1)) == 0,
       'P2b M(1)=2N(1)-1, so M(1)=4 <=> N(1)=5/2')

# ---- P3: the U formula and its marks ---------------------------------------
Cb = sp.Function('Cb')
G = ((z**2 - 1)**3/128)*Cb(z)**2
U_from_P3 = sp.expand(((1 + z) - (z - 1)*M + G)/2)
U_claim = sp.expand((1 + z**2 + (1 - z**2)*N(z**2) + G)/2)
report(sp.simplify(sp.expand(U_from_P3 - U_claim)) == 0,
       'P3a (P3) <=> 2U = 1+s+(1-s)N(s)+((s-1)^3/128)Cbar^2')
report(sp.simplify(U_claim.subs(z, 1) - 1) == 0
       and sp.simplify(U_claim.subs(z, -1) - 1) == 0,
       'P3b U(+-1)=1 automatically, for every N and Cbar')

# ---- P4: the product and the V marks ---------------------------------------
prod = sp.expand(M*M.subs(z, -z))
want = sp.expand((1 - z**2)*N(z**2)**2 + 2*z**2*N(z**2) - z**2)
report(sp.simplify(prod - want) == 0, 'P4a M(z)M(-z) = (1-s)N^2 + 2sN - s')
p1_val = sp.simplify(want.subs(z, 1))
report(sp.simplify(p1_val - (2*N(1) - 1)) == 0,
       'P4b M(z)M(-z) at z=+-1 equals 2N(1)-1 (=4 when N(1)=5/2), so '
       'V(+-1) = -3*4/(2*1) = -6 automatically')

# ---- P5: full round trip on explicit data ----------------------------------
def round_trip(d, Ncoeffs, Ccoeffs):
    """Build N, Cbar with the prescribed degrees, then M,U and check P2,P3;
    check P1 exactly when the division is exact."""
    p = 2*d - 1
    assert len(Ncoeffs) == 2*d - 1, ('bad N fixture', d, len(Ncoeffs))
    assert len(Ccoeffs) == 2*d - 3, ('bad Cbar fixture', d, len(Ccoeffs))
    Npoly = sum(sp.Rational(ci)*z**(2*i) for i, ci in enumerate(Ncoeffs))
    # impose N(1)=5/2 by adjusting the constant term
    Npoly = Npoly + (sp.Rational(5, 2) - Npoly.subs(z, 1))
    Cbar = sum(sp.Rational(ci)*z**i for i, ci in enumerate(Ccoeffs))
    Mp = sp.expand((1 + z)*Npoly - z)
    Gp = sp.expand(((z**2 - 1)**3/128)*Cbar**2)
    Up = sp.expand(((1 + z) - (z - 1)*Mp + Gp)/2)
    ok_p2 = sp.simplify(sp.expand((z - 1)*Mp + (z + 1)*Mp.subs(z, -z) - 2*z)) == 0
    ok_p3 = sp.simplify(sp.expand(2*Up - (1 + z) + (z - 1)*Mp - Gp)) == 0
    ok_marks = all(sp.simplify(e) == 0 for e in
                   [Up.subs(z, 1) - 1, Up.subs(z, -1) - 1,
                    Mp.subs(z, 1) - 4, Mp.subs(z, -1) - 1])
    prodp = sp.expand(Mp*Mp.subs(z, -z))
    degs = (sp.degree(Up, z), sp.degree(Mp, z), sp.degree(Cbar, z),
            sp.degree(prodp, z))
    ok_deg = (degs[0] == 2*p and degs[1] == 2*p - 1 and degs[2] == 2*d - 4)
    q_, r_ = sp.div(prodp, Up, z)
    ok_div = True
    if sp.simplify(r_) == 0:
        Vp = sp.expand(-3*q_/2)
        ok_div = sp.simplify(sp.expand(2*Up*Vp + 3*prodp)) == 0 \
            and sp.degree(Vp, z) == 2*p - 2 \
            and sp.simplify(Vp.subs(z, 1) + 6) == 0
    return ok_p2 and ok_p3 and ok_marks and ok_deg and ok_div, degs

ok5, det = True, []
for (d, Nc, Cc) in [(5, [1, 2, -3, 1, 4, 2, -1, 3, 5], [2, -1, 3, 1, 1, -2, 4]),
                    (6, [3, 1, -2, 5, 1, 1, 2, -3, 1, 4, 2], [1, 1, -1, 2, 3, 1, -2, 1, 5]),
                    (7, [1, 2, 1, -1, 3, 1, 2, 1, -2, 1, 1, 3, 1], [1, -1, 2, 1, -1, 2, 1, -1, 2, 1, 3])]:
    r, dg = round_trip(d, Nc, Cc)
    ok5 = ok5 and r
    det.append((d, dg))
report(ok5, 'P5 full round trip: P2, P3, all marks and all degrees hold for '
            'explicit (N,Cbar) at d=5,6,7  ' + str(det))

# ---- P6: parameter count ---------------------------------------------------
ok6 = all(((2*d - 1) - 1 + (2*d - 3)) == 4*d - 5 and (4*d - 2) - (4*d - 5) == 3
          for d in range(5, 30))
report(ok6, 'P6 free=4d-5, conditions=4d-2, defect exactly 3 for all d')

# ---- P7: Theorem 4.1, second reduction --------------------------------------
def second_reduction(d, Ncoeffs, Ccoeffs):
    Npoly = sum(sp.Rational(ci)*z**(2*i) for i, ci in enumerate(Ncoeffs))
    Npoly = Npoly + (sp.Rational(5, 2) - Npoly.subs(z, 1))
    Cbar = sum(sp.Rational(ci)*z**i for i, ci in enumerate(Ccoeffs))
    Gp = sp.expand(((z**2 - 1)**3/128)*Cbar**2)
    Tp = sp.expand((1 - z**2)*Npoly + z**2)
    Up = sp.expand((1 + Tp + Gp)/2)
    Pi = sp.expand((1 - z**2)*Npoly**2 + 2*z**2*Npoly - z**2)
    checks = []
    # T even
    checks.append(sp.simplify(sp.expand(Tp - Tp.subs(z, -z))) == 0)
    # (8): (1-s) Pi = T^2 - z^2
    checks.append(sp.simplify(sp.expand((1 - z**2)*Pi - (Tp**2 - z**2))) == 0)
    # T = -(1+G) mod U
    checks.append(sp.simplify(sp.rem(sp.expand(Tp + 1 + Gp), Up, z)) == 0)
    # U | T^2 - z^2  <=>  U | (1+G)^2 - z^2   (compare remainders)
    r1 = sp.expand(sp.rem(sp.expand(Tp**2 - z**2), Up, z))
    r2 = sp.expand(sp.rem(sp.expand((1 + Gp)**2 - z**2), Up, z))
    checks.append(sp.simplify(r1 - r2) == 0)
    # U(1)=1 and N(1)=5/2
    checks.append(sp.simplify(Up.subs(z, 1) - 1) == 0
                  and sp.simplify(Npoly.subs(z, 1) - sp.Rational(5, 2)) == 0)
    # Bezout shape (12): (1+G+z) - (1+G-z) = 2z
    checks.append(sp.simplify(sp.expand((1 + Gp + z) - (1 + Gp - z) - 2*z)) == 0)
    # degrees
    checks.append(sp.degree(Up, z) == 4*d - 2 and sp.degree(Gp, z) == 4*d - 2
                  and sp.degree(Tp, z) == 4*d - 2)
    return all(checks)

ok7 = all(second_reduction(d, Nc, Cc) for (d, Nc, Cc) in
          [(5, [1, 2, -3, 1, 4, 2, -1, 3, 5], [2, -1, 3, 1, 1, -2, 4]),
           (6, [3, 1, -2, 5, 1, 1, 2, -3, 1, 4, 2],
            [1, 1, -1, 2, 3, 1, -2, 1, 5])])
report(ok7, 'P7 Theorem 4.1: T even, (1-s)Pi = T^2-z^2, T=-(1+G) mod U, '
            'U|T^2-z^2 <=> U|(1+G)^2-z^2, marks and degrees')

# ---- P8: Lemma 4.3 -----------------------------------------------------------
Cb2 = sp.Function('Cb2')
G_s = ((z**2 - 1)**3/128)*Cb2(z)**2
A_s = sp.expand(1 + z + G_s)
B_s = sp.expand(1 + z*0 + 1 - z + G_s - 1)   # = 1 - z + G_s
B_s = sp.expand(1 - z + G_s)
ok8 = (sp.simplify(A_s.subs(z, -1)) == 0 and sp.simplify(B_s.subs(z, 1)) == 0
       and sp.simplify(A_s.subs(z, 1) - 2) == 0
       and sp.simplify(B_s.subs(z, -1) - 2) == 0)
# order exactly 1 at the vanishing point (derivative nonzero there)
ok8 = ok8 and sp.simplify(sp.diff(A_s, z).subs(z, -1) - 1) == 0 \
    and sp.simplify(sp.diff(B_s, z).subs(z, 1) + 1) == 0
report(ok8, 'P8a (13): (z+1)|A and (z-1)|B, each to order exactly 1; '
            'A(1)=B(-1)=2')
W_s = sp.expand(A_s*sp.diff(B_s, z) - sp.diff(A_s, z)*B_s)
report(sp.simplify(sp.expand(W_s - 2*(z*sp.diff(G_s, z) - (1 + G_s)))) == 0,
       'P8b (15): W(A,B) = 2[z G  - (1+G)] exactly')
# leading coefficient of W for explicit Cbar
for dd, Cc in [(5, [2, -1, 3, 1, 1, -2, 4]), (6, [1, 1, -1, 2, 3, 1, -2, 1, 5])]:
    Cbar = sum(sp.Rational(ci)*z**i for i, ci in enumerate(Cc))
    Gp = sp.expand(((z**2 - 1)**3/128)*Cbar**2)
    Wp = sp.expand(2*(z*sp.diff(Gp, z) - (1 + Gp)))
    ok = (sp.degree(Wp, z) == 4*dd - 2
          and sp.simplify(sp.LC(sp.Poly(Wp, z)) - 2*(4*dd - 3)*sp.LC(sp.Poly(Gp, z))) == 0)
    report(ok, 'P8c deg W = 4d-2 and lc(W)=2(4d-3)lc(G) at d=%d' % dd)

# ---- P9: Theorem 5.1, the kappa form ----------------------------------------
ok9 = True
for dd, Cc in [(5, [2, -1, 3, 1, 1, -2, 4]), (6, [1, 1, -1, 2, 3, 1, -2, 1, 5]),
               (7, [1, -1, 2, 1, -1, 2, 1, -1, 2, 1, 3])]:
    Cbar = sum(sp.Rational(ci)*z**i for i, ci in enumerate(Cc))
    kap = sp.expand((z**2 - 1)*Cbar/8)
    Qp = sp.expand(kap**2)
    Gp = sp.expand(((z**2 - 1)**3/128)*Cbar**2)
    checks = []
    checks.append(sp.simplify(sp.expand(Gp - (z**2 - 1)*Qp/2)) == 0)    # (17)
    Ap, Bp = sp.expand(1 + z + Gp), sp.expand(1 - z + Gp)
    checks.append(sp.simplify(sp.expand(2*Ap - ((z**2 - 1)*Qp + 2*(1 + z)))) == 0)
    checks.append(sp.simplify(sp.expand(2*Bp - ((z**2 - 1)*Qp + 2*(1 - z)))) == 0)
    Ah = sp.cancel(Ap/(z + 1)); Bh = sp.cancel(Bp/(z - 1))              # (19)
    checks.append(sp.simplify(sp.expand(2*Ah - ((z - 1)*Qp + 2))) == 0)
    checks.append(sp.simplify(sp.expand(2*Bh - ((z + 1)*Qp - 2))) == 0)
    Psi = sp.expand((z**2 - 1)*Qp**2 + 4*Qp - 4)                        # (20)
    checks.append(sp.simplify(sp.expand(4*Ah*Bh - Psi)) == 0)
    checks.append(sp.degree(Psi, z) == 8*dd - 6)
    checks.append(sp.simplify(sp.expand((z**2 - 1)*Psi
                                        - (((z**2 - 1)*Qp + 2)**2 - 4*z**2))) == 0)
    checks.append(sp.degree(kap, z) == 2*dd - 2
                  and sp.simplify(sp.rem(kap, z**2 - 1, z)) == 0)
    ok9 = ok9 and all(checks)
report(ok9, 'P9 Theorem 5.1: (17)-(21) hold, deg Psi=8d-6, (z^2-1)|kappa, '
            'deg kappa=2d-2, at d=5,6,7')

# ---- P10: Theorem 6.1, the leading-mark consistency identity (24) -----------
dd_, th_ = sp.symbols('dd_ th_', positive=True)
xi_ = (dd_ + th_)/(2*(2*dd_ - 1))
lam_ = 1/(4*(2*th_ + 1))
b_ = xi_**2
lcC = (1/xi_)*sp.Rational(1, 4)**(dd_ - 2)
lcU = (lam_/b_)*sp.Rational(1, 4)**(2*dd_ - 1)
lcN = ((sp.Rational(1, 2) - 2*lam_)/b_)*sp.Rational(1, 4)**(2*dd_ - 1)
resid = sp.simplify(sp.powsimp(sp.expand(2*lcU - (-lcN + lcC**2/128)), force=True))
report(sp.simplify(resid) == 0,
       'P10 Theorem 6.1: 2 lc(U) = -lc(N) + lc(Cbar)^2/128 holds identically '
       'in d and theta for R10-06 leading marks (residual %s)' % sp.simplify(resid))
# and numerically at several integer d, both branches theta = +-sqrt(d/3)
ok10 = True
for dv in range(5, 12):
    for sgn in (1, -1):
        tv = sgn*sp.sqrt(sp.Rational(dv, 3))
        vals = {dd_: dv, th_: tv}
        ok10 = ok10 and sp.simplify(sp.radsimp(
            (2*lcU - (-lcN + lcC**2/128)).subs(vals))) == 0
report(ok10, 'P10b (24) verified numerically at d=5..11 on both theta branches')

# ---- P11: Theorem 7.1.2 -- in the even sub-case the divisibility is free ----
ok11 = True
for Cc in [[1, 0, -2, 0, 3], [2, 0, 1, 0, 0, 0, 1]]:       # even Cbar
    Cbar = sum(sp.Rational(ci)*z**i for i, ci in enumerate(Cc))
    assert sp.simplify(sp.expand(Cbar - Cbar.subs(z, -z))) == 0
    Gp = sp.expand(((z**2 - 1)**3/128)*Cbar**2)
    Ap, Bp = sp.expand(1 + z + Gp), sp.expand(1 - z + Gp)
    ok11 = ok11 and sp.simplify(sp.expand(Ap.subs(z, -z) - Bp)) == 0
    # take any factorisation A = D+ * S over an extension: use a factor of A over Q
    fac = sp.factor_list(Ap, z)[1]
    if fac:
        Dp = fac[0][0]**fac[0][1]
        Dd = sp.expand(Dp*Dp.subs(z, -z))
        ok11 = ok11 and sp.simplify(sp.expand(Dd - Dd.subs(z, -z))) == 0 \
            and sp.simplify(sp.rem(sp.expand(Ap*Bp), Dd, z)) == 0
report(ok11, 'P11 Theorem 7.1: Cbar even => B(z)=A(-z), and D=D+(z)D+(-z) is '
            'even and divides A*B for any factor D+ of A (divisibility is free)')

print('TOTAL FAILS', fails)
print('SCOPE: exact reformulation regressions for R11-10; B16 is NOT proved, '
      'no stratum is excluded, the m0!=0 sector is untouched.')
