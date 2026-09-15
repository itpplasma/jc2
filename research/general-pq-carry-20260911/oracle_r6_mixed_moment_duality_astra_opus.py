#!/usr/bin/env python3
"""Independent oracle for the R6-1 three-location notes (Opus review r61d).
Everything is computed from the GGV square (3.8) as printed in [O] section 0
with the corrected IC (mu1=-mc/3, mu0=bc/3, here c=0), NOT from the notes'
formulas (3), (5), (6), (4).  Finite (f,g) cases are regressions only."""
import time, itertools
import sympy as sp
t0 = time.perf_counter(); N = 0
def ok(label, cond):
    global N
    if not bool(cond):
        raise AssertionError('FAIL ' + label)
    N += 1
y, x = sp.symbols('y x')
b, m = sp.symbols('b m')

def E_of(A, q, b, m):
    """GGV (3.8) with the corrected ICs at c=0: E = 6(A-q^2/4+B)^2 - 4yAA' - 6B^2 + b y q^2."""
    B = m*q/4 - b*y/6
    return sp.expand(6*(A - q**2/4 + B)**2 - 4*y*A*sp.diff(A, y) - 6*B**2 + b*y*q**2)

def T_of(A, q, b, m):
    C = q**2 - 2*m*q + 4*b*y
    return (4*A - C)/(8*y*A)

# ---------- O1: source jet at m=0, k=2, generic q, solved from E rows ----------
eta, q3, q4, q5 = sp.symbols('eta q3 q4 q5')
us = sp.symbols('u1:7')
qs = eta*y**2 + q3*y**3 + q4*y**4 + q5*y**5
U = b + sum(u*y**(i+1) for i, u in enumerate(us))
Es = sp.Poly(sp.expand(E_of(y*U, qs, b, 0)/y**2), y)
sol = {us[0]: 0}                       # c = [y^2]A = 0 is an IC (row y^1 of E/y^2 is -2b u1: also forced)
ok('O1 row1 forces u1=0 (c=0 also forced at m=0 by E)', sp.expand(Es.nth(1)) == -2*b*us[0])
for n in (2, 3, 4):
    row = sp.expand(Es.nth(n).subs(sol))
    s = sp.solve(row, us[n-1], dict=True); ok(f'O1 row {n} linear in u{n}', len(s) == 1)
    sol.update(s[0])
ok('O1 u2=0', sol[us[1]] == 0)
ok('O1 u3=-3eta^2/20', sp.simplify(sol[us[2]] + sp.Rational(3, 20)*eta**2) == 0)
Ts = sp.series(T_of(y*U.subs(sol), qs, b, 0), y, 0, 4).removeO()
ok('O1 [y^0],[y^1] T = 0', Ts.coeff(y, 0) == 0 and Ts.coeff(y, 1) == 0)
ok('O1 [y^2] T = -eta^2/(5b) (q3,q4 do not enter)', sp.simplify(Ts.coeff(y, 2) + eta**2/(5*b)) == 0)
print('O1 source jet from E: PASS')

# ---------- O2: simple contact (ord_alpha q = 1, ord_alpha A = 2), both m strata ----------
al, Q1, Q2, Q3, A2, A3, A4 = sp.symbols('alpha Q1 Q2 Q3 A2 A3 A4')
qc = Q1*x + Q2*x**2 + Q3*x**3
Ac = A2*x**2 + A3*x**3 + A4*x**4
Ec = sp.Poly(sp.expand(E_of(Ac.subs(x, y - al), qc.subs(x, y - al), b, m).subs(y, x + al)), x)
ok('O2 rows x^0,x^1 vanish identically', Ec.nth(0) == 0 and Ec.nth(1) == 0)
r2 = sp.factor(Ec.nth(2)); A2sol = sp.solve(Ec.nth(2), A2)
ok('O2 row x^2 gives A2 = 3Q1^2/4 (the b!=0, alpha!=0 root)', sp.Rational(3, 4)*Q1**2 in A2sol)
A3sol = sp.solve(Ec.nth(3).subs(A2, sp.Rational(3, 4)*Q1**2), A3)
ok('O2 row x^3 linear in A3', len(A3sol) == 1)
Tc = T_of(Ac.subs(x, y - al), qc.subs(x, y - al), b, m).subs(y, x + al).subs({A2: sp.Rational(3, 4)*Q1**2, A3: A3sol[0]})
Lc = sp.series(Tc, x, 0, 1).removeO()
lead_T, res_T = Lc.coeff(x, -2), Lc.coeff(x, -1)
Lf = sp.series((-2*b/(3*qc**2) + m/((x + al)*qc) - 2*sp.diff(qc, x)/qc), x, 0, 1).removeO()
ok('O2 double coefficient = -2b/(3Q1^2)', sp.simplify(lead_T + 2*b/(3*Q1**2)) == 0)
ok('O2 residue = residue of -2b/(3q^2)+m/(yq)-2q\'/q (A4 free)', sp.simplify(res_T - Lf.coeff(x, -1)) == 0)
res_formula = sp.simplify(res_T)   # explicit: residue in terms of Q1,Q2,alpha,b,m
print('O2 contact principal part from E: PASS; residue =', res_formula)

# ---------- O3: simple-A noncontact root of q: A'(beta) = -b/2 forced, residue 1 ----------
be, a1, a2, a3 = sp.symbols('beta a1 a2 a3')
P1, P2 = sp.symbols('P1 P2')
qn = P1*x + P2*x**2                       # simple root of q (multiplicity f handled below)
An = a1*x + a2*x**2 + a3*x**3
En = sp.Poly(sp.expand(E_of(An.subs(x, y - be), qn.subs(x, y - be), b, m).subs(y, x + be)), x)
ok('O3 row x^1 of E forces a1 = -b/2 (a1 != 0)', set(sp.solve(En.nth(1), a1)) == {-b/2, 0})
Tn = sp.series(T_of(An.subs(x, y - be), qn.subs(x, y - be), b, m).subs(y, x + be).subs(a1, -b/2), x, 0, 1).removeO()
ok('O3 residue 1 at a simple-A root (any m)', sp.simplify(Tn.coeff(x, -1) - 1) == 0 and Tn.coeff(x, -2) == 0)
for F in (2, 3):
    qn2 = P1*x**F
    En2 = sp.Poly(sp.expand(E_of(An.subs(x, y - be), qn2.subs(x, y - be), b, m).subs(y, x + be)), x)
    ok(f'O3 multiplicity {F}: a1=-b/2 forced', set(sp.solve(En2.nth(1), a1)) == {-b/2, 0})
    Tn2 = sp.series(T_of(An.subs(x, y - be), qn2.subs(x, y - be), b, m).subs(y, x + be).subs(a1, -b/2), x, 0, 1).removeO()
    ok(f'O3 multiplicity {F}: residue 1', sp.simplify(Tn2.coeff(x, -1) - 1) == 0)
print('O3 simple-A residue from E: PASS')

# ---------- O4: the three-location pattern at m=0 from MY local data (O1-O3) ----------
# Reviewed global inputs taken as given (C2 (1),(2),(4); R5 section 1): T has poles only at roots
# of q, T = theta/y + O(1/y^2) with theta^2 = d/3, T = O(y^(2k-2)) at 0.  For the pattern this
# forces k = 2 and T = theta y^2/((y-alpha)^2 (y-1)) (degree count re-done by hand).
# Unknowns alpha, gamma, b, theta.  Residue 1 at 1 (O3) gives theta = t^2, t = alpha - 1.
ga, tt = sp.symbols('gamma t')
def jets_m0(F, G):
    """q = y^2 (y-alpha)(y-1)^F (y-gamma)^G: Q1 = q'(alpha), Q2/Q1 = S'(alpha)/S(alpha), eta = [y^2]q."""
    Q1 = al**2*(al - 1)**F*(al - ga)**G
    logS = 2/al + F/(al - 1) + G/(al - ga)
    eta = (-1)**(F + G + 1)*al*ga**G
    return Q1, logS, eta
# sanity: the closed forms agree with the explicit polynomial at (F,G) = (2,3)
qx = y**2*(y - al)*(y - 1)**2*(y - ga)**3; Sx = sp.cancel(qx/(y - al))
ok('O4 closed-form jets = explicit jets (2,3)', sp.simplify(Sx.subs(y, al) - jets_m0(2, 3)[0]) == 0
   and sp.simplify(sp.diff(Sx, y).subs(y, al)/Sx.subs(y, al) - jets_m0(2, 3)[1]) == 0
   and sp.expand(sp.Poly(sp.expand(qx), y).nth(2) - jets_m0(2, 3)[2]) == 0)
def univariate_m0(F, G):
    d = F + G + 3
    Q1, logS, eta = jets_m0(F, G)
    lead = tt**2*al**2/(al - 1)                               # lim (y-alpha)^2 T
    resT = sp.diff(tt**2*y**2/(y - 1), y).subs(y, al)        # residue of T at alpha
    bsol = -sp.Rational(3, 2)*Q1**2*lead                     # O2: double coefficient -2b/(3Q1^2) = lead
    res_eq = sp.together(resT - (-2 + 4*(logS*Q1)*bsol/(3*Q1**3)))   # O2 residue with Q2 = logS*Q1
    num_res = sp.Poly(sp.numer(res_eq), ga)
    ok(f'O4 ({F},{G}) residue equation linear in gamma', num_res.degree() == 1)
    gsol = sp.solve(num_res.as_expr(), ga)[0]
    Dden = sp.Poly(sp.numer(sp.together(sp.denom(sp.together(gsol)).subs(al, 1 + tt))), tt)
    src = (-tt**2/al**2 + eta**2/(5*bsol)).subs(ga, gsol)    # O1: exact source coefficient
    Pn = sp.Poly(sp.numer(sp.together(src.subs(al, 1 + tt))), tt)
    return Pn, Dden, d, gsol, bsol
def no_root(P, D, d):
    M = sp.Poly(3*tt**4 - d, tt)
    return sp.gcd(P, M).degree() == 0 and sp.gcd(D, M).degree() == 0
for F, G in [(1, 1), (2, 1), (1, 2), (3, 2), (2, 3)]:
    Pn, Dd, d, _, _ = univariate_m0(F, G)
    tag = f'=3*{sp.sqrt(sp.Rational(d,3))}^2' if sp.sqrt(sp.Rational(d, 3)).is_Integer else ''
    ok(f'O4 m=0 (f,g)=({F},{G}), d={d}{tag}: no t with t^4=d/3', no_root(Pn, Dd, d))
    print(f'  O4 ({F},{G}) d={d}{tag}: deg P={Pn.degree()}, excluded', flush=True)
print('O4 m=0 pattern excluded by my elimination at 5 (f,g): PASS', flush=True)
for F, G in [(1, 1), (2, 1)]:
    Pn, Dd, d, gs, bs = univariate_m0(F, G)
    Rmine = sp.cancel((gs/(al - gs)).subs(al, 1 + tt))
    Wnote = F + sp.Rational(5, 2) + (F - sp.Rational(1, 2))/tt + 1/(tt*(1 + tt))
    ok(f'O5 note (5) R=-(1+W/g) reproduced at ({F},{G})', sp.cancel(Rmine + 1 + Wnote/G) == 0)
    six = sp.numer(sp.together(Rmine**(2*G) + sp.Rational(15, 2)*(1 + tt)**2*tt**(2*F + 3)))
    def core(P):   # irreducible factors other than t, 1+t and the D0-denominator factors
        triv = {sp.Poly(tt, tt), sp.Poly(tt + 1, tt)} | {sp.Poly(fa, tt) for fa, _ in sp.factor_list(Dd.as_expr())[1]}
        return sorted(str(sp.Poly(fa, tt).monic().as_expr()) for fa, _ in sp.factor_list(P.as_expr())[1] if sp.Poly(fa, tt).monic() not in {q.monic() for q in triv})
    ok(f'O5 note (6) has the same nontrivial roots as my source equation at ({F},{G})',
       core(sp.Poly(six, tt)) == core(Pn) and len(core(Pn)) >= 1)
    print(f'  O5 ({F},{G}) ok', flush=True)
print('O5 note (5),(6) reproduced from my system: PASS', flush=True)
print(f'--- part 1-2 done, {N} checks, {time.perf_counter()-t0:.1f} s', flush=True)

# ---------- O6: (f,g) at d = 3 r^2 in the fields Q[t]/(factor of t^4 - r^2), modular arithmetic ----------
def pow_mod(P, n, M):
    R = sp.Poly(1, tt); B = P
    while n:
        if n & 1: R = sp.rem(R*B, M)
        B = sp.rem(B*B, M); n >>= 1
    return R
def field_check_m0(F, G):
    d = F + G + 3; r = sp.sqrt(sp.Rational(d, 3)); assert r.is_Integer
    out = []
    for fa, _ in sp.factor_list(tt**4 - r**2)[1]:
        M = sp.Poly(fa, tt)
        red = lambda e: sp.rem(sp.Poly(sp.expand(e.as_expr() if isinstance(e, sp.Poly) else e), tt), M)
        inv = lambda P: None if P.is_zero else sp.Poly(sp.invert(P.as_expr(), M.as_expr(), tt), tt)
        a = sp.Poly(1 + tt, tt)
        lead = red(tt*a**2); resT = red(a**2 - 2*a)
        c0 = red((resT + 2)*a*tt + 2*lead*(2*tt + F*a)); den = red(a*tt)
        if inv(c0) is None:
            out.append((str(fa), 'D0=0: contradiction')); continue
        gam = red(a + 2*lead*G*den*inv(c0))
        amg = red(a - gam)
        Q1sq = red(a**4*pow_mod(sp.Poly(tt, tt), 2*F, M)*pow_mod(amg, 2*G, M))
        bsol = red(-sp.Rational(3, 2)*Q1sq*lead)
        eta2 = red(a**2*pow_mod(gam, 2*G, M))
        src = red(-tt**2*inv(red(a**2)) + eta2*inv(red(5*bsol)))
        out.append((str(fa), not src.is_zero))
    return out
for F, G in [(4, 5), (3, 21), (44, 1), (22, 23)]:
    res = field_check_m0(F, G); d = F + G + 3
    ok(f'O6 m=0 (f,g)=({F},{G}), d={d}: source equation nonzero in every residue field', all(v for _, v in res))
    print(f'  O6 ({F},{G}) d={d}=3*{sp.sqrt(sp.Rational(d,3))}^2: {res}', flush=True)
print('O6 m=0 at d = 12, 27, 48 excluded in every residue field: PASS', flush=True)

# ---------- O7: Theorem 2 (m != 0) from my residue formula (O2 with m), q'(0) = 0, m = q(0) ----------
def univariate_mnz(F, G):
    d = F + G + 1
    a = 1 + tt
    gam = -G*a/(1 + F*a)                                      # q'(0)=0 for q=(y-a)(y-1)^F(y-gam)^G
    mval = (-1)**(F + G + 1)*a*gam**G                          # m = q(0)
    Q1 = (a - 1)**F*(a - gam)**G; logS = F/(a - 1) + G/(a - gam)
    lead = tt*a**2; bsol = -sp.Rational(3, 2)*Q1**2*lead      # O2 double coefficient
    resT = a**2 - 2*a                                          # residue of t^2 y^2/((y-a)^2(y-1)) at a
    eq = sp.together(resT - (-2 + mval/(Q1*a) + 4*(logS*Q1)*bsol/(3*Q1**3)))   # O2 residue with m
    return sp.Poly(sp.numer(eq), tt), sp.Poly(sp.denom(eq), tt), d
for F, G in [(1, 1), (2, 1), (1, 2), (3, 4), (1, 10), (5, 6), (10, 1), (10, 16), (20, 27), (1, 46)]:
    Pn, Dn, d = univariate_mnz(F, G)
    M = sp.Poly(3*tt**4 - d, tt)
    tag = f'=3*{sp.sqrt(sp.Rational(d,3))}^2' if sp.sqrt(sp.Rational(d, 3)).is_Integer else ''
    gP, gD = sp.gcd(Pn, M), sp.gcd(Dn, M)
    # the only admissible coincidence is t = -1 (alpha = 0, i.e. m = q(0) = 0: outside Theorem 2)
    ok(f'O7 m!=0 (f,g)=({F},{G}), d={d}{tag}: residue identity has no root with t^4=d/3 and alpha!=0',
       sp.rem(sp.Poly(tt + 1, tt), gP).is_zero if gP.degree() > 0 else True)
    ok(f'O7 ({F},{G}) denominators nonzero at every admissible t', gD.degree() == 0 or sp.rem(sp.Poly(tt + 1, tt), gD).is_zero)
    if gP.degree() > 0: print(f'  O7 ({F},{G}) gcd with 3t^4-d: {gP.as_expr()} (alpha=0 only)', flush=True)
    print(f'  O7 ({F},{G}) d={d}{tag}: excluded', flush=True)
# the note's master identity (4) is reproduced by my system at (1,1): defect -10t-15 mod t^2+1
Pn, Dn, d = univariate_mnz(1, 1)
Qn = lambda F, G, d: (tt**2 + 1 + 2*F*(1 + tt)**2)*(d + F*tt) + 2*G*(1 + tt)*tt*(1 + F*(1 + tt))
four = sp.Poly(tt**1*(3 + tt)**0*Qn(1, 1, 3) - 1, tt)
ok('O7 note (4) at (1,1) has the same roots as my residue identity', sp.gcd(four, Pn).degree() == four.degree() or sp.rem(Pn, four).is_zero)
ok('O7 note d=3 defect -10t-15 mod t^2+1', sp.rem(four, sp.Poly(tt**2 + 1, tt)).as_expr() == -10*tt - 15)
print('O7 m!=0 pattern excluded at 10 (f,g) incl. d = 3, 12, 27, 48: PASS', flush=True)

# ---------- O8: the d=48 control (second R5-1 run) is consistent with O1-O3 and lies OUTSIDE Theorem 1 ----------
# control: contact at 1 with q'=1, q''=-5/2, b=-3, theta=4, eta^2=60, simple-A root at -1
ok('O8 control double coefficient 2 = -2b/(3Q1^2)', sp.Rational(-2*(-3), 3) == 2)
ok('O8 control residue 3 = -2 + 4 Q2 b/(3 Q1^3), Q2=q\'\'/2=-5/4', -2 + sp.Rational(4, 3)*sp.Rational(-5, 4)*(-3) == 3)
ok('O8 control source 4 = -eta^2/(5b)', -sp.Rational(60, 5*(-3)) == 4)
ok('O8 control sits at t=-2, s=2 (y -> -y), d=48=3*16: 30s=60 not a square, Theorem 1 needs one gamma', not sp.sqrt(60).is_Integer)
# ---------- O9: rescaling y = beta z is a symmetry of E with b -> b beta^(1-2d) ----------
bt = sp.symbols('beta'); c3, c4, c5 = sp.symbols('c3 c4 c5'); a3, a4, a5, a6 = sp.symbols('a3 a4 a5 a6')
qg = y**3 + c3*y**2 + c4*y; Ag = a6*y**6 + a5*y**5 + a4*y**4 + a3*y**3 + b*y
qt = sp.expand(qg.subs(y, bt*y)/bt**3); At = sp.expand(Ag.subs(y, bt*y)/bt**6)
ok('O9 E scales homogeneously (d=3, m=0)', sp.expand(E_of(At, qt, b*bt**(1 - 6), 0) - E_of(Ag, qg, b, 0).subs(y, bt*y)/bt**12) == 0)
# ---------- O10: Abhyankar control C = x^2 y (y+1)^3, D = x y (y+1): bracket C, not the GGV shape ----------
X = sp.symbols('X'); Cab = X**2*y*(y + 1)**3; Dab = X*y*(y + 1)
ok('O10 Abhyankar dC^dD = C dx^dy', sp.expand(sp.diff(Cab, X)*sp.diff(Dab, y) - sp.diff(Cab, y)*sp.diff(Dab, X) - Cab) == 0)
ok('O10 Abhyankar pair has deg_X (2,1), not (3,2): no image in the GGV system', sp.degree(Cab, X) == 2 and sp.degree(Dab, X) == 1)
print(f'{N} PASS, 0 FAIL; {time.perf_counter()-t0:.1f} s; no Groebner basis, no CAS besides SymPy.', flush=True)
