#!/usr/bin/env python3
"""Independent Opus oracle for r3-resj-uniform-gpt-6-astra-pro-A-20260914.md.

Everything is computed from the DEFINITIONS: the corrected normalized GGV
square equation (9) and initial conditions (11) of h2ii-family-resj-astra
section 3 (the reviewed dictionary), the reconstruction (13) of its section 4,
and the moment definition I_i = Res_s(G F_s F^(-i/m)). No formula of the
reviewed note is used as input except to COMPARE against.
"""
import sympy as S
import itertools, time

y, t, la, d_, m, b, c = S.symbols('y theta lambda d m b c')
mu0, mu1, mu2, mu3 = S.symbols('mu0 mu1 mu2 mu3')
PASS = FAIL = 0
def check(name, cond):
    global PASS, FAIL
    if cond: PASS += 1; print('PASS', name)
    else: FAIL += 1; print('FAIL', name)

def E9(A, q, mu0, mu1, mu2, mu3):
    """Definition: left minus right of (9) in [D] section 3."""
    Ap = S.diff(A, y)
    L = 6*(A - q**2/4 + mu3*q/4 - mu2*y/6)**2
    R = (4*y*A*Ap + 6*(mu3*q/4 - mu2*y/6)**2 - mu2*y*q**2
         + 3*mu1*y**2*q - 6*mu0*y**3)
    return S.expand(L - R)

# ---------- O1: the note's (4) is the definition (9) with mu1=-mc/3, mu0=bc/3
Af = S.Function('A')(y); qf = S.Function('q')(y)
Hn = (6*Af**2 - 4*y*Af*S.diff(Af, y) - 3*qf**2*Af + 3*m*qf*Af
      + S.Rational(3, 8)*qf**4 - S.Rational(3, 4)*m*qf**3)
E4 = Hn - 2*b*y*Af + S.Rational(3, 2)*b*y*qf**2 + m*c*y**2*qf + 2*b*c*y**3
check('O1 note (4) == definition (9) with mu1=-mc/3, mu0=bc/3',
      S.expand(E9(Af, qf, b*c/3, -m*c/3, b, m) - E4) == 0)

# ---------- O2: leading equation, pivots alpha_r, beta, rows 0..3, from (9)
def roots_lambda(d):
    return S.solve((6 - 8*d)*la**2 - 3*la + S.Rational(3, 8), la)

def generic(d):
    ps = S.symbols('p1:%d' % (d - 1))          # p_1..p_{d-2}
    q = y**d + sum(ps[r - 1]*y**(d - r) for r in range(1, d - 1)) + m
    As = S.symbols('a2:%d' % (2*d))            # a_2..a_{2d-1}
    return ps, As, q

for d in (3, 4, 5):
    ps, As, q = generic(d)
    A = la*y**(2*d) + sum(As[k - 2]*y**k for k in range(2, 2*d)) + b*y - m**2/4
    E = S.Poly(E9(A, q, mu0, mu1, b, m), y)
    rows = {k: E.coeff_monomial(y**k) for k in range(4*d + 1)}
    check(f'O2 d={d} leading row is (5)',
          S.expand(rows[4*d] - ((6 - 8*d)*la**2 - 3*la + S.Rational(3, 8))) == 0)
    ok = True
    for r in range(2, 2*d):
        row = rows[2*d + r]
        coef = S.diff(row, As[r - 2])
        ok &= S.expand(coef - ((12 - 8*d - 4*r)*la - 3)) == 0
        ok &= all(S.diff(row, As[k - 2]) == 0 for k in range(2, r))
        ok &= S.diff(row, b) == 0
    check(f'O2 d={d} rows 2d+r: pivot alpha_r=(12-8d-4r)lambda-3, no lower a_k, no b', ok)
    row1 = rows[2*d + 1]
    check(f'O2 d={d} row 2d+1: pivot of b is (6-8d)lambda-3/2',
          S.expand(S.diff(row1, b) - ((6 - 8*d)*la - S.Rational(3, 2))) == 0
          and S.diff(row1, b, 2) == 0)
    check(f'O2 d={d} rows 0,1 vanish; row2=-m(mc+3mu1); row3=6mu0-2bc (c=a_2)',
          rows[0] == 0 and rows[1] == 0
          and S.expand(rows[2] + m*(m*As[0] + 3*mu1)) == 0
          and S.expand(rows[3] - (6*mu0 - 2*b*As[0])) == 0)

# symbolic (8): substitute lambda = 1/(4(1-2theta)), d = 3 theta^2
r_ = S.Symbol('r')
sub = {la: 1/(4*(1 - 2*t)), d_: 3*t**2}
check('O2 theta^2=d/3 solves (5) with lambda=1/(4(1-2theta))',
      S.simplify(((6 - 8*d_)*la**2 - 3*la + S.Rational(3, 8)).subs(sub)) == 0)
check('O2 (8) alpha_r symbolic', S.simplify(((12 - 8*d_ - 4*r_)*la - 3).subs(sub)
                                            - (r_ + 6*t**2 - 6*t)/(2*t - 1)) == 0)
check('O2 (8) beta=3theta symbolic',
      S.simplify(((6 - 8*d_)*la - S.Rational(3, 2)).subs(sub) - 3*t) == 0)
# nonvanishing of every pivot at both roots for all integer d>=3: numerator
# r+6theta(theta-1) >= r > 0 for theta>=1 and >= r+12 for theta<=-1
check('O2 pivots nonzero: alpha_r numerator r+6t(t-1)>0 both rays (t>=1, t<=-1)',
      S.simplify((r_ + 6*t**2 - 6*t) - (r_ + 6*t*(t - 1))) == 0 and
      all(S.N((r_ + 6*t**2 - 6*t).subs({r_: rr, t: sg*S.sqrt(S.Rational(dd, 3))})) > 0
          for dd in range(3, 30) for sg in (1, -1) for rr in (1, 2, 2*dd - 1)))

# ---------- O3: my own descending recursion from (9); Lemma 3 K(theta)
def solve_normal_form(d, lam, pvals=None):
    """Solve rows 4d-1..2d+1 of (9) top-down for a_{2d-1},...,a_2,b as
    polynomials in the parameters (p_1..p_{d-2}, m); return (q, A, b, c, S)."""
    ps, As, q = generic(d)
    if pvals is not None:
        q = q.subs(pvals)
    A = lam*y**(2*d) + sum(As[k - 2]*y**k for k in range(2, 2*d)) + b*y - m**2/4
    sol = {}
    for r in range(2*d - 1, 1, -1):
        row = S.Poly(E9(A.subs(sol), q, S.Integer(0), S.Integer(0), b, m), y).coeff_monomial(y**(2*d + r))
        sol[As[r - 2]] = S.solve(row, As[r - 2])[0]
    row = S.Poly(E9(A.subs(sol), q, 0, 0, b, m), y).coeff_monomial(y**(2*d + 1))
    bval = S.solve(row, b)[0]
    sol[b] = bval
    Afull = S.expand(A.subs(sol))
    cval = S.expand(sol[As[0]].subs(sol))
    E = S.Poly(E9(Afull, q, bval*cval/3, -m*cval/3, bval, m), y)
    Srows = {k: S.expand(E.coeff_monomial(y**k)) for k in range(0, 4*d + 1)}
    return ps, q, Afull, S.expand(bval), cval, Srows

K_note = -3*(t - 1)*(9*t**3 - 8*t**2 + 1)/(2*(2*t - 1)*(3*t - 2)**2)
for d in (3, 4, 5, 6, 7):
    for lam in roots_lambda(d):
        th = S.Rational(1, 2) - 1/(8*lam)
        ps, q, A, bv, cv, Sr = solve_normal_form(d, lam, {p: 0 for p in generic(d)[0]})
        check(f'O3 d={d} lam={S.N(lam,5)} axis p=0: b=c=0, rows outside [4,2d] vanish',
              bv == 0 and cv == 0 and all(Sr[k] == 0 for k in range(0, 4*d + 1) if not 4 <= k <= 2*d))
        K_here = S.simplify(Sr[2*d]/m**2)
        check(f'O3 d={d} axis S_2d/m^2 == K(theta) of (10)', S.simplify(K_here - K_note.subs(t, th)) == 0)
        check(f'O3 d={d} K zero only at d=3, theta=1 (the surviving family)', (K_here == 0) == (d == 3 and th == 1))
# symbolic in theta on the axis: A=lam z^2 + a m z - m^2/4, q=z+m, y d/dy = d z d/dz
z, a = S.symbols('z a')
Az = la*z**2 + a*m*z - m**2/4; qz = z + m
Ez = S.expand(6*(Az - qz**2/4 + m*qz/4)**2 - 4*d_*z*Az*S.diff(Az, z) - 6*(m*qz/4)**2)
Pz = S.Poly(Ez, z)
a_sol = S.solve(Pz.coeff_monomial(z**3), a)[0]
K_sym = S.simplify((Pz.coeff_monomial(z**2)/m**2).subs(a, a_sol).subs(sub))
check('O3 axis a = -1/(2(3theta-2)) symbolic', S.simplify(a_sol.subs(sub) + 1/(2*(3*t - 2))) == 0)
check('O3 K(theta) symbolic from the z-form of (9)', S.simplify(K_sym - K_note) == 0)
check('O3 K numerically nonzero at both roots for d=4..40',
      all(abs(S.N(K_note.subs(t, sg*S.sqrt(S.Rational(dd, 3))))) > 1e-9 for dd in range(4, 41) for sg in (1, -1)))

# ---------- O4: Theorem 4 / Corollary 5 at d=5 (weights, decomposition, r=3)
d = 5
lam = roots_lambda(d)[0]
ps, q, A, bv, cv, Sr = solve_normal_form(d, lam)
wt = {ps[i]: i + 1 for i in range(d - 2)}; wt[m] = d
def is_homog(expr, w):
    P = S.Poly(expr, *list(wt.keys()))
    return all(sum(e*wt[g] for e, g in zip(mon, P.gens)) == w for mon in P.monoms())
check('O4 d=5 weights: b (2d-1), c (2d-2), S_k (4d-k)',
      is_homog(bv, 2*d - 1) and is_homog(cv, 2*d - 2) and all(is_homog(Sr[k], 4*d - k) for k in range(4, 2*d + 1) if Sr[k] != 0))
Pb = S.Poly(bv, m)
check('O4 d=5 b has m-degree <= 1 (basis of (11))', Pb.degree() <= 1)
P20 = S.Poly(Sr[2*d], m)
check('O4 d=5 S_2d = K m^2 + m T_d + T_2d with K the axis value',
      P20.degree() == 2 and S.simplify(P20.coeff_monomial(m**2) - K_note.subs(t, S.Rational(1,2) - 1/(8*lam))) == 0)
# Corollary 5 sample: only p_3 active (r=3 | 2d-1=9): b = const*p_3^3, no m; S_10 = K m^2; c|_{m=0} = 0
sub3 = {ps[0]: 0, ps[1]: 0}
b3 = S.expand(bv.subs(sub3)); c3 = S.expand(cv.subs(sub3)); S3 = S.expand(Sr[2*d].subs(sub3))
check('O4 d=5 r=3: b = const*p3^3 with nonzero const, m-free', S.Poly(b3, ps[2], m).monoms() == [(3, 0)] and b3 != 0)
check('O4 d=5 r=3: S_10 = K m^2 exactly, so m=0 forced when b!=0', S.simplify(S3/m**2 - K_note.subs(t, S.Rational(1,2) - 1/(8*lam))) == 0)
check('O4 d=5 r=3: c vanishes at m=0', S.expand(c3.subs(m, 0)) == 0)

# ---------- O5: controls (d=3 family; Abhyankar inert)
q3 = y**3 + m
check('O5 d=3 family q=y^3+m, A=-q^2/4 solves (9) with mu=(0,0,0,m)', E9(-q3**2/4, q3, 0, 0, 0, m) == 0)
check('O5 K(1)=0 retains it', K_note.subs(t, 1) == 0)
X_, Y_ = S.symbols('X Y')
C_ = X_**2*Y_*(Y_ + 1)**3; D_ = X_*Y_*(Y_ + 1)
J = S.expand(S.diff(C_, X_)*S.diff(D_, Y_) - S.diff(C_, Y_)*S.diff(D_, X_))
check('O5 Abhyankar J(C,D)=C (control is inert: no perfect-power step in the note)', S.expand(J - C_) == 0)

# ---------- O6: inputs of Theorem 7 recomputed from the reconstruction (13) of [D] sec. 4
# q0' from 3y q0' = mu2 - 2 p2 q' - p1 + q p2' + 2y p1', with 2(p2 - y p2') = mu3 + q - 3y q',
# p1 = (A + q p2 - 3q^2/4)/y.  T = q'/q - 2y q0'/q^2.  Claim (C2 (2)): T = theta/y + O(y^-2).
def T_of(q, A, mval, bval):
    # solve 2(p2 - y p2') = mval + q - 3y q' for a polynomial p2 (free [y]p2 = 0)
    dq = S.Poly(q, y).degree()
    cs = S.symbols('c0:%d' % (dq + 1))
    p2 = sum(cs[i]*y**i for i in range(dq + 1))
    eq = S.Poly(S.expand(2*(p2 - y*S.diff(p2, y)) - (mval + q - 3*y*S.diff(q, y))), y).all_coeffs()
    solp = S.solve(eq, [cs[i] for i in range(dq + 1) if i != 1], dict=True)[0]
    p2 = p2.subs(solp).subs(cs[1], 0)
    p1 = S.cancel((A + q*p2 - S.Rational(3, 4)*q**2)/y)
    q0p = S.cancel((bval - 2*p2*S.diff(q, y) - p1 + q*S.diff(p2, y) + 2*y*S.diff(p1, y))/(3*y))
    return S.cancel(S.diff(q, y)/q - 2*y*q0p/q**2), p1, q0p
for d in (4, 5):
    for lam in roots_lambda(d):
        ps, q, A, bv, cv, Sr = solve_normal_form(d, lam)
        T, p1, q0p = T_of(q, A, m, bv)
        check(f'O6 d={d} lam={S.N(lam,5)}: p1, q0 prime polynomial (IC hold generically)',
              S.denom(S.together(p1)).is_constant() and S.denom(S.together(q0p)).is_constant())
        th = S.Rational(1, 2) - 1/(8*lam)
        lead = S.limit(T*y, y, S.oo)
        check(f'O6 d={d}: T*y -> theta = 1/2 - 1/(8 lambda) at infinity, generic parameters', S.simplify(lead - th) == 0)
        check(f'O6 d={d}: theta^2 = d/3', S.simplify(th**2 - S.Rational(d, 3)) == 0)
# origin condition (C2 (4)) at m=c=0, q=y^k H: rows of E/y^2 with A=yU determine u_n with factor (2-4n)b
for (d, k) in ((5, 2), (6, 3)):
    hs = S.symbols('h0:%d' % (d - k + 1))
    Hq = y**(d - k) + sum(hs[i]*y**i for i in range(d - k)) # H(0)=h0 generic
    q = y**k*Hq
    us = S.symbols('u1:%d' % (2*d))
    U = b + sum(us[i - 1]*y**i for i in range(1, 2*d))
    A = y*U
    E = S.Poly(S.expand(E9(A, q, 0, 0, b, 0)/y**2), y)
    ok = True
    for n in range(1, 2*k - 1):
        row = E.coeff_monomial(y**n)
        ok &= S.expand(S.diff(row, us[n - 1]) - (2 - 4*n)*b) == 0
        ok &= all(S.diff(row, us[j - 1]) == 0 for j in range(n + 1, 2*d))
    check(f'O6 d={d} k={k} m=c=0: new-coefficient factor (2-4n)b for n<2k-1 (origin condition (4))', ok)
    # solve them: u_n = 0 for n < 2k-1 hence A = by + O(y^(2k)) and T = O(y^(2k-2))
    sol = {}
    for n in range(1, 2*k - 1):
        row = E.coeff_monomial(y**n).subs(sol)
        sol[us[n - 1]] = S.solve(row, us[n - 1])[0]
    check(f'O6 d={d} k={k}: u_1..u_(2k-2) = 0', all(v == 0 for v in sol.values()))

# ---------- O7: Lemma 1, moment kernel (2), from the definition I = Res_s([F^(k/m)]_+ F_s F^(-i/m))
def H_h(a, h, mm, fs):
    tot = 0
    for beta in itertools.product(*[range(h//l + 1) for l in range(2, mm + 1)]):
        if sum(l*bl for l, bl in zip(range(2, mm + 1), beta)) != h: continue
        r = sum(beta)
        tot += S.ff(a, r)/S.prod([S.factorial(bl) for bl in beta])*S.prod([fs[l]**bl for l, bl in zip(range(2, mm + 1), beta)])
    return S.expand(tot)
mm, kk = 5, 7
u, s = S.symbols('u s')
fs = {l: S.Symbol('f%d' % l) for l in range(2, mm + 1)}
Phi = 1 + sum(fs[l]*u**l for l in range(2, mm + 1))
N = kk + mm + 2
for ii in (2, 4):
    # series in u=1/s: F^(k/m) = s^k Phi^(k/m); polynomial part keeps u^h, h<=k
    Fk = S.series(Phi**S.Rational(kk, mm), u, 0, kk + 1).removeO()
    G = sum(Fk.coeff(u, h)*s**(kk - h) for h in range(kk + 1))
    F = s**mm*Phi.subs(u, 1/s)
    Fs = S.diff(F, s)
    Fmi = S.series((Phi**S.Rational(-ii, mm)).subs(u, 1/s), s, S.oo, N).removeO() * s**(-ii)
    prod = S.expand(G*Fs*Fmi)
    direct = prod.coeff(s, -1)
    formula = S.Rational(mm, mm - ii)*sum((h - kk)*H_h(S.Rational(kk, mm), h, mm, fs)*H_h(S.Rational(mm - ii, mm), kk + mm - ii - h, mm, fs) for h in range(kk + 1))
    check(f'O7 moment (2) m=5 k=7 i={ii} from the residue definition', S.expand(direct - formula) == 0)
print(f'{PASS} PASS, {FAIL} FAIL')
