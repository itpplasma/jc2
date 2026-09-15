"""Independent Opus oracle for the round-7 bc/mixed notes (r7bcmix review).
Everything is computed from the definitions of the corrected normalized GGV
system (V, M, E = V - A M; c = 0 square E = 6A^2 - 4yAA' - AL + 3/8 q^2 C),
never from the notes' derived formulas except as the predictions being tested.
Only SymPy/mpmath."""
import random, sys, itertools
import sympy as sp
from sympy import Rational as Q

y, t, z = sp.symbols('y t z')
PASS = FAIL = 0
def check(label, cond):
    global PASS, FAIL
    if cond: PASS += 1
    else:
        FAIL += 1; print('FAIL', label)

def Fd(d, a): return (6-8*d)*a**2 - 3*a + Q(3,8)

def Vdef(q, m, b, c):
    return Q(3,8)*q**4 - Q(3,4)*m*q**3 + Q(3,2)*b*y*q**2 + m*c*y**2*q + 2*b*c*y**3
def Ldef(q, m, b): return 3*q**2 - 3*m*q + 2*b*y
def Edef(q, A, m, b, c):
    M = 4*y*sp.diff(A, y) - 6*A + Ldef(q, m, b)
    return sp.expand(Vdef(q, m, b, c) - A*M)

# ---------- A. Astra Theorem 3: factorization (9), log-derivative (10), real-zero bound (11)
x = sp.symbols('x', positive=True)
k = sp.symbols('k', positive=True)
qq = sp.Function('q')(x)
s = sp.sqrt(1 + 4*x/3)
lhs = Vdef(qq, 0, 1, 1).subs(y, -x)
rhs = Q(3,8)*(qq**2 - 2*x*(1+s))*(qq**2 - 2*x*(1-s))
check('A.(9) factorization of V(-x) at m=0,b=c=1', sp.simplify(sp.expand(lhs - rhs)) == 0)
Z = sp.sqrt(2*x*(1+s)); phi = Z/x**k
Rk = (k - Q(3,4))/x + 1/(4*x*s)
check('A.(10) -phi_k\'/phi_k', sp.simplify(-sp.diff(phi, x)/phi - Rk) == 0)
random.seed(7)
for d in range(3, 6):
    for kk in range(2, d+1):
        for trial in range(3):
            b = random.choice([-1, 1]) * Q(random.randint(1, 9), random.randint(1, 5))
            c = Q(random.randint(1, 9), random.randint(1, 5))
            r = sp.Poly([1] + [Q(random.randint(-9, 9), random.randint(1, 4)) for _ in range(d-kk)], y)
            q = sp.expand(y**kk * r.as_expr())
            V = sp.Poly(sp.expand(Vdef(q, 0, b, c) / y**3), y)
            nreal = sum(mult for root, mult in sp.Poly(V, y).intervals() and [(iv, 1) for iv in V.intervals()]) if False else None
            # count nonzero real zeros of V with multiplicity via squarefree decomposition + intervals
            cnt = 0
            for fac, mult in sp.sqf_list(V.as_expr())[1]:
                P = sp.Poly(fac, y)
                cnt += mult * len(P.intervals())  # real roots of a squarefree factor
            check(f'A.(11) real-zero bound d={d} k={kk}', cnt <= 2*d - 2*kk + 1)
# sign hypothesis control (c<0): the bound (11) may fail
Vc = sp.Poly(sp.expand(Vdef(y**3, 0, 1, Q(-1,100)) / y**3), y)
check('A. c<0 control has 3 real zeros', len(Vc.intervals()) == 3)

# ---------- B. Corollary 3.1: conjugate-difference identity (12) from the full m=0 equation
Y = sp.symbols('Y', real=True)
u1, u2 = sp.symbols('u1 u2', real=True)
bR, cR = sp.symbols('bR cR', real=True)
Qc = Y**3 + (u1 + sp.I*u2)*Y**2          # complex monic q with q(0)=q'(0)=0
Ar = sp.symbols('a0:7', real=True)
A_real = sum(Ar[i]*Y**i for i in range(7))
Efull = Edef(Qc, A_real, 0, bR, cR).subs(y, Y)
Ediff = sp.expand(Efull - sp.conjugate(Efull))
Zc = sp.expand(Qc**2)
pred = sp.expand((Zc - sp.conjugate(Zc))*(Q(3,8)*(Zc + sp.conjugate(Zc)) + Q(3,2)*bR*Y - 3*A_real))
check('B.(12) conjugate difference', sp.simplify(Ediff - pred) == 0)
for d in range(3, 9):
    check(f'B. F_d(1/4) = -d/2 at d={d}', Fd(d, Q(1,4)) == -Q(d,2))

# ---------- C. Astra Lemma 1: origin residues from the jets (symbolic) and residue-sum mechanism (numeric)
m, b, c = sp.symbols('m b c')
for eps, mm in [(0, m), (1, 0)]:
    hi = sp.symbols('h3:8')
    A = -mm**2/4 + b*y + c*y**2 + sum(hi[i]*y**(i+3) for i in range(5))
    q = mm + sum(sp.symbols('q2:6')[i]*y**(i+2) for i in range(4))
    V = Vdef(q, mm, b, c); L = Ldef(q, mm, b)
    rV = sp.residue(V/(y*A**2), y, 0); rL = sp.residue(L/(y*A), y, 0)
    want = (-6, 0) if eps == 0 else (0, 2)
    check(f'C. origin residues eps={eps}', (sp.simplify(rV), sp.simplify(rL)) == want)
import mpmath as mp
mp.mp.dps = 40
random.seed(11)
for d in (3, 4):
    for eps in (0, 1):
        mm = 0 if eps else mp.mpf(random.randint(1, 5))/3
        bb = mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2)); cc = mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2))
        qc = [mp.mpf(1)] + [mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(d-2)] + [mp.mpf(0), mm]
        qp = lambda v: mp.polyval(qc, v)
        Vf = lambda v: mp.mpf(3)/8*qp(v)**4 - mp.mpf(3)/4*mm*qp(v)**3 + mp.mpf(3)/2*bb*v*qp(v)**2 + mm*cc*v**2*qp(v) + 2*bb*cc*v**3
        Lf = lambda v: 3*qp(v)**2 - 3*mm*qp(v) + 2*bb*v
        # roots of V numerically: coefficient list by mpmath polynomial arithmetic (full precision)
        def pmul(p1, p2):
            out = [mp.mpc(0)]*(len(p1)+len(p2)-1)
            for i, u in enumerate(p1):
                for j, v in enumerate(p2): out[i+j] += u*v
            return out
        def padd(*ps):
            n = max(len(p) for p in ps); out = [mp.mpc(0)]*n
            for p in ps:
                for i, u in enumerate(reversed(p)): out[n-1-i] += u
            return out
        q2 = pmul(qc, qc); q3 = pmul(q2, qc); q4 = pmul(q3, qc)
        coeffs = padd([mp.mpf(3)/8*u for u in q4], [-mp.mpf(3)/4*mm*u for u in q3],
                      [mp.mpf(3)/2*bb*u for u in q2] + [mp.mpc(0)],
                      [mm*cc*u for u in qc] + [mp.mpc(0)]*2, [2*bb*cc, 0, 0, 0])
        roots = mp.polyroots(coeffs, maxsteps=200, extraprec=200)
        roots = [r for r in roots if abs(r) > mp.mpf('1e-8')]
        N = 2*d - eps
        sel = random.sample(roots, N)
        aa = mp.mpc(random.uniform(0.3, 1.5), random.uniform(-0.5, 0.5))
        def Af(v):
            out = aa
            for r0 in sel: out *= (v - r0)
            return out * (v if eps else 1)
        dA = lambda v: mp.diff(Af, v)
        h = lambda v: (mp.diff(Vf, v) - dA(v)*(4*v*dA(v) + Lf(v)))/(v*dA(v)**2)
        tr = sum(h(r0) for r0 in sel)
        # origin residues of the actual A (not the jets), by contour integral
        rad = mp.mpf('1e-3')
        circ = lambda g: mp.quad(lambda th: g(rad*mp.expj(th))*rad*mp.expj(th)*1j, [0, 2*mp.pi])/(2j*mp.pi)
        rV = circ(lambda v: Vf(v)/(v*Af(v)**2)); rL = circ(lambda v: Lf(v)/(v*Af(v)))
        pred = 3/(8*aa**2) - 3/aa - 4*N - rV + rL
        check(f'C. residue-sum trace mechanism d={d} eps={eps}', abs(tr - pred) < mp.mpf('1e-15'))
print('section A-C done', PASS, FAIL); sys.stdout.flush()

# ---------- D. High-row pivots of the c=0 square (continuation section 1 uses uniqueness at both roots)
a = sp.symbols('a')
for d in (3, 4, 5):
    for eps in (0, 1):
        mm = 0 if eps else m
        av = list(sp.symbols(f'v0:{2*d+1}'))
        A = sum(av[i]*y**i for i in range(2*d+1)); A = A.subs(av[2*d], a)
        q = y**d + sum(sp.symbols(f'w2:{d}')[i]*y**(i+2) for i in range(d-2)) + mm
        E = sp.Poly(Edef(q, A, mm, b, 0), y)
        for r in range(1, 2*d):
            row = E.coeff_monomial(y**(4*d-r))
            piv = sp.expand(sp.diff(row, av[2*d-r]))
            check(f'D. pivot d={d} eps={eps} r={r}', sp.expand(piv + a*(16*d-4*r-12) + 3) == 0)
        # b enters only at the last high row r=2d-1 (with a_1 = b substituted), with multiplier -(8d-6)a-3/2
        for r in range(1, 2*d-1):
            check(f'D. b-free row d={d} eps={eps} r={r}', sp.diff(E.coeff_monomial(y**(4*d-r)), b) == 0)
        row = E.coeff_monomial(y**(2*d+1)).subs(av[1], b)
        check(f'D. b multiplier last high row d={d} eps={eps}', sp.expand(sp.diff(row, b) + (8*d-6)*a + Q(3,2)) == 0)
# pivot nonvanishing on F_d for 1<=r<=2d-1: resultant and the integer condition (r-4d)^2 = 12d
dd, rr = sp.symbols('d r')
res = sp.factor(sp.resultant(Fd(dd, a), a*(16*dd-4*rr-12)+3, a))
check('D. pivot resultant = const*(r^2-8dr+16d^2-12d)', sp.simplify(res/(rr**2 - 8*dd*rr + 16*dd**2 - 12*dd)).is_constant())
res2 = sp.factor(sp.resultant(Fd(dd, a), (8*dd-6)*a + Q(3,2), a))
check('D. b-multiplier resultant = 6d(4d-3), nonzero for d>=1', sp.expand(res2 - 6*dd*(4*dd-3)) == 0)
bad = [(d, r) for d in range(3, 400) for r in range(1, 2*d) if (r-4*d)**2 == 12*d]
check('D. no pivot zero for d<400', bad == [])

# ---------- E. Continuation theorem: (12)-(13) exactly, and inequality (15) from Beta integrals (definitions)
E0, F0, Kt, al, be, ga, rv = sp.symbols('E0 F0 Kt alpha beta gamma r')
eq1 = Kt*(1-ga) + E0*(1-rv)**2          # (11) at alpha=1, beta=r
eq2 = Kt*rv*(rv-ga) - F0*(rv-1)**2
elim = sp.factor(sp.resultant(eq1, eq2, ga))
check('E.(12) elimination of gamma (up to the unit Kt)', sp.simplify(elim/(Kt*(rv-1)*(E0*rv**2+(F0-E0-Kt)*rv-F0))).is_constant())
gam = (E0 + F0*al**2)/(E0 + F0*al)
check('E.(13) identity', sp.simplify(F0*gam**2 - 4*E0*(1-gam) - F0*(E0*(1-2*al)-F0*al**2)**2/(E0+F0*al)**2) == 0)
# (11) with beta=1 eliminating Kt gives gamma = gam
Kt_sol = sp.solve(Kt*(1-ga) - F0*(1-al)**2, Kt)[0]
check('E.(13) gamma formula from (11)', sp.simplify(sp.solve(sp.expand(Kt_sol*al*(al-ga) + E0*(al-1)**2), ga)[0] - gam) == 0)
zz = sp.symbols('zz', positive=True)
worst = None
for e in range(1, 6):
    for f in range(1, 6):
        e0, f0 = 2*e*(2*e-1), 2*f-1
        for alv in [Q(i, 12) for i in range(1, 12)] + [Q(1, 97), Q(96, 97)]:
            w = zz**5*(1-zz)**(2*f-2)*(zz-alv)**(2*e-2)
            g = sp.integrate(zz*w, (zz, 0, 1)) / sp.integrate(w, (zz, 0, 1))
            val = f0*g**2/(1-g)
            ratio = val/(4*e0)
            worst = ratio if worst is None or ratio > worst else worst
            check(f'E.(15) F0 g^2/(1-g) < 4E0 at e={e} f={f} alpha={alv}', val < 4*e0)
            # and (13) is violated by the mean gamma: F0 g^2 - 4E0(1-g) < 0
            check(f'E.(13)vs mean e={e} f={f} alpha={alv}', f0*g**2 - 4*e0*(1-g) < 0)
print('E. worst ratio (F0 g^2/(1-g))/(4E0) over grid =', float(worst))
# regular-noncontact: (9) from LC comparison of W' = K z^5 (z-al)^(2e-2)(z-be)^(2f-1) against LC_al(W+2b/3) = -2 l e al^4 (al-be)^(2f)
Ks, ell = sp.symbols('K ell')
for e, f in [(1, 1), (2, 1), (1, 3), (3, 2)]:
    Wp = Ks*z**5*(z-al)**(2*e-2)*(z-be)**(2*f-1)
    lc_from_Wp = sp.simplify(Wp.subs(z, al) if e == 1 else sp.diff(Wp, z, 2*e-2).subs(z, al)/sp.factorial(2*e-2)) / (2*e-1)
    rel = sp.simplify(lc_from_Wp - (-2*ell*e*al**4*(al-be)**(2*f)))
    sol = sp.solve(rel, Ks)
    check(f'E.(9) K alpha = -ell E0 (alpha-beta) at e={e} f={f}', len(sol) == 1 and sp.simplify(sol[0]*al + ell*2*e*(2*e-1)*(al-be)) == 0)
print('section D-E done', PASS, FAIL); sys.stdout.flush()

# ---------- F. Parent note Lemma 2: window rows from the c=0 square with the reconstruction A = C/(4(1-2yT))
random.seed(3)
for kk in (2, 3):
    N = 2*kk - 1; ORD = 2*N + 2
    bb = Q(random.randint(1, 7), random.randint(1, 3)) * random.choice([-1, 1])
    v = sum(Q(random.randint(-5, 5), random.randint(1, 3))*y**i for i in range(0, ORD)) + Q(random.randint(1, 5))
    q = sp.expand(y**kk * v)
    T = sum(Q(random.randint(-5, 5), random.randint(1, 3))*y**i for i in range(2*kk-2, ORD))
    C = q**2 + 4*bb*y
    A = sp.series(C/(4*(1-2*y*T)), y, 0, ORD+2).removeO()
    E = sp.expand(sp.series(Edef(q, A, 0, bb, 0), y, 0, ORD+2).removeO())
    for r in range(N, 2*N):
        got = E.coeff(y, r+2)
        want = -bb*((r+1)*sp.expand(q**2).coeff(y, r+1) + 4*bb*(2*r-1)*T.coeff(y, r-1))
        check(f'F.(6) window row k={kk} r={r}', sp.simplify(got - want) == 0)
    for r in range(2, N):
        check(f'F. rows below the window vanish k={kk} r={r}', E.coeff(y, r+2) == 0)
# the d=48 control coefficient (8)
Tc = 4*y**2/((y-1)**2*(y+1)); q3 = sp.symbols('q3')
T3 = sp.series(Tc, y, 0, 6).removeO().coeff(y, 3)
val = -(-3)*(5*(2*2*sp.sqrt(15)*q3) + 4*(-3)*7*T3)
check('F.(8) [y^6]E = 60 sqrt15 q3 - 1008', sp.expand(val - (60*sp.sqrt(15)*q3 - 1008)) == 0)

# ---------- G. Sol Theorem 2: unweighted traces on the leading equation (definitions: multiplication matrices)
random.seed(5)
for d in (3, 4):
    for eps in (0, 1):
        lam = sp.symbols('lam')
        mm = 0 if eps else Q(random.randint(1, 4), 3)
        bb = Q(random.randint(1, 7), 2); cc = Q(random.randint(1, 7), 3)
        q = y**d + sum(Q(random.randint(-3, 3), 2)*y**i for i in range(2, d)) + mm
        A = lam*y**(2*d) + sum(Q(random.randint(-3, 3), 2)*y**i for i in range(3, 2*d)) + cc*y**2 + bb*y - Q(1,4)*mm**2
        sfac = 3*eps
        P = sp.expand(Vdef(q, mm, bb, cc)/y**sfac); U = sp.expand(A/y**eps)
        W = sp.expand((4*y*sp.diff(A, y) - 6*A + Ldef(q, mm, bb))/y**(2*eps))
        modulus = sp.Poly(Fd(d, lam), lam)
        K = sp.QQ.algebraic_field(sp.sqrt(sp.discriminant(Fd(d, lam), lam))) if False else None
        # work in Q[lam]/(F_d) by reducing coefficients; trace via Lagrange sum is the definition, use
        # the companion-matrix trace of the multiplication operator instead (independent of residues)
        Pp = sp.Poly(P, y, domain='QQ[lam]'); dP = Pp.diff(y)
        n = Pp.degree()
        def trace_of(num):
            # Tr_{Q(lam)[y]/(P)} (num/P') computed as trace of multiplication matrix of num * inv(P') mod P
            inv = sp.invert(dP.as_expr(), Pp.as_expr(), y)
            elt = sp.rem(sp.expand(num*inv), Pp.as_expr(), y)
            Mx = sp.zeros(n, n)
            for j in range(n):
                col = sp.Poly(sp.rem(sp.expand(elt*y**j), Pp.as_expr(), y), y)
                for i in range(n): Mx[i, j] = col.coeff_monomial(y**i)
            return sp.rem(sp.factor(sp.together(Mx.trace())).as_numer_denom()[0] * sp.invert(sp.factor(sp.together(Mx.trace())).as_numer_denom()[1], Fd(d, lam), lam), Fd(d, lam), lam)
        Nn = 2*d - eps
        trPi = trace_of(sp.expand(sp.diff(U, y)*W)); trXi = trace_of(sp.expand(U*sp.diff(W, y)))
        check(f'G. Tr(Pi)=N on F_d d={d} eps={eps}', sp.expand(trPi - Nn) == 0)
        check(f'G. Tr(Xi)=n-N on F_d d={d} eps={eps}', sp.expand(trXi - (n - Nn)) == 0)

# ---------- H. Abhyankar weight-(1,0) control and other brackets (record only; no chart-to-scalar image asserted)
X, Yv = sp.symbols('X Y')
Cab = X**2*Yv*(Yv+1)**3; Dab = X*Yv*(Yv+1)
J = sp.expand(sp.diff(Cab, X)*sp.diff(Dab, Yv) - sp.diff(Cab, Yv)*sp.diff(Dab, X))
check('H. Abhyankar bracket J(C,D) = C', sp.expand(J - Cab) == 0)
Pa = X + Yv**4; Qa = Yv + Pa**3
check('H. automorphism bracket 1', sp.expand(sp.diff(Pa, X)*sp.diff(Qa, Yv) - sp.diff(Pa, Yv)*sp.diff(Qa, X)) == 1)
print(f'TOTAL {PASS} PASS, {FAIL} FAIL')
