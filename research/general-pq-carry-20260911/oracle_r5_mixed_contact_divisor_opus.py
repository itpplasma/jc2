#!/usr/bin/env python3
"""Independent Opus oracle for r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md.

Everything is computed from the definitions: the c=0 square
    E = 6(A - q^2/4 + B)^2 - 4 y A A' - 6 B^2 + b y q^2,  B = m q/4 - b y/6,
the rational object T = (4A - C)/(8 y A), C = q^2 - 2 m q + 4 b y,
principal parts by sympy series, exact Beta integrals, exact eigenvalues.
The note's displayed formulas are only used as PREDICTIONS to compare with.
"""
import random
import sys
import time
from fractions import Fraction

import sympy as sp

y, b, m, al, be, ga, K, B0, lam = sp.symbols('y b m alpha beta gamma K B0 lam')
random.seed(20260914)
PASS = 0
FAIL = 0


def check(label, cond):
    global PASS, FAIL
    if bool(cond):
        PASS += 1
        print('PASS', label)
    else:
        FAIL += 1
        print('FAIL', label)


def rnd(lo=-7, hi=7):
    v = 0
    while v == 0:
        v = sp.Rational(random.randint(lo, hi), random.randint(1, 5))
    return v


def square(q, A, mm, bb):
    Bq = mm * q / 4 - bb * y / 6
    return sp.expand(6 * (A - q**2 / 4 + Bq)**2 - 4 * y * A * sp.diff(A, y)
                     - 6 * Bq**2 + bb * y * q**2)


def Tfun(q, A, mm, bb):
    C = q**2 - 2 * mm * q + 4 * bb * y
    return (4 * A - C) / (8 * y * A)


def ord_at(expr, root, nmax=40):
    """Order of vanishing of a rational expression at y=root (poles negative)."""
    t = sp.symbols('t')
    s = sp.series(expr, y, root, nmax).removeO()
    e = sp.expand(s.subs(y, t + root) * t**nmax)
    if e == 0:
        return nmax
    P = sp.Poly(e, t)
    return min(k for (k,) in P.monoms()) - nmax


def coeff_at(expr, root, k, nmax=40):
    t = sp.symbols('t')
    s = sp.series(expr, y, root, nmax).removeO()
    e = sp.expand(s.subs(y, t + root))
    return sp.expand(e).coeff(t, k)


# ---------------------------------------------------------------- A: section 1
def section1_m0():
    """Origin jets at m=0 from the square itself, k=2,3,4, random unit h."""
    for k in (2, 3, 4):
        dh = 2
        h = y**dh + sum(rnd() * y**i for i in range(dh))
        eta = h.subs(y, 0)
        bb = rnd()
        nU = 2 * k + 1
        us = sp.symbols('u1:%d' % (nU + 1))
        U = bb + sum(us[i - 1] * y**i for i in range(1, nU + 1))
        q = y**k * h
        A = y * U
        E = sp.expand(square(q, A, 0, bb) / y**2)
        sol = {}
        mult_ok = True
        for n in range(1, nU + 1):
            row = sp.expand(E.coeff(y, n).subs(sol))
            # row must be linear in u_n with the predicted multiplier
            coef = row.coeff(us[n - 1])
            if n < 2 * k - 1 and sp.simplify(coef - (2 - 4 * n) * bb) != 0:
                mult_ok = False
            val = sp.solve(row, us[n - 1])
            sol[us[n - 1]] = val[0]
        check('S1 m=0 k=%d multiplier (2-4n)b on rows 1..2k-2' % k, mult_ok)
        check('S1 m=0 k=%d U=b+O(y^(2k-1))' % k,
              all(sol[us[i - 1]] == 0 for i in range(1, 2 * k - 1)))
        pred = -3 * eta**2 / (4 * (4 * k - 3))
        check('S1 m=0 k=%d [y^(2k-1)]U = -3eta^2/(4(4k-3))' % k,
              sp.simplify(sol[us[2 * k - 2]] - pred) == 0)
        T = Tfun(q, A.subs(sol), 0, bb)
        ts = sp.series(T, y, 0, 2 * k + 1).removeO()
        lead = sp.expand(ts).coeff(y, 2 * k - 2)
        low = all(sp.expand(ts).coeff(y, i) == 0 for i in range(0, 2 * k - 2))
        predT = -k * eta**2 / (2 * bb * (4 * k - 3))
        check('S1 m=0 k=%d ord_0 T = 2k-2 exactly, coefficient (1.1)' % k,
              low and sp.simplify(lead - predT) == 0 and lead != 0)


def section1_mnz():
    a3, a4, q2, q3, q4 = sp.symbols('a3 a4 q2 q3 q4')
    A = -m**2 / 4 + b * y + a3 * y**3 + a4 * y**4
    q = m + q2 * y**2 + q3 * y**3 + q4 * y**4
    T = Tfun(q, A, m, b)
    ts = sp.expand(sp.series(T, y, 0, 3).removeO())
    check('S1 m!=0 T = O(y^2) with [y^2]T = -2[y^3]A/m^2',
          ts.coeff(y, 0) == 0 and ts.coeff(y, 1) == 0
          and sp.simplify(ts.coeff(y, 2) + 2 * a3 / m**2) == 0)


# ---------------------------------------------------------------- B: section 2
def section2_local():
    """Local consequences of the reviewed principal part (0.1) for Z and Phi.
    T is synthesised as PP + regular; nothing about a solution is assumed."""
    for e in (1, 2, 3):
        a0 = rnd()
        R = y**2 + rnd() * y + rnd()          # regular unit at alpha (random)
        while R.subs(y, a0) == 0:
            R = y**2 + rnd() * y + rnd()
        q = (y - a0)**e * R
        g = rnd() + rnd() * y                 # regular remainder of T
        bb = rnd()
        for mm in (0, rnd()):
            T = -2 * bb / (3 * q**2) + mm / (y * q) - 2 * sp.diff(q, y) / q + g
            Z = sp.cancel(q**2 * T)
            Phi = sp.cancel(Z * (Z + 2 * bb / 3) / q**2)
            o = ord_at(Z + 2 * bb / 3, a0)
            oPhi = ord_at(Phi, a0)
            if mm == 0:
                check('S2 m=0 contact e=%d: ord(Z+2b/3)=2e-1' % e, o == 2 * e - 1)
                lc = coeff_at(Z + 2 * bb / 3, a0, 2 * e - 1)
                check('S2 m=0 contact e=%d: leading coeff -2e R(alpha)^2' % e,
                      sp.simplify(lc + 2 * e * R.subs(y, a0)**2) == 0)
                check('S2 m=0 contact e=%d: Phi simple pole, Res 4be/3' % e,
                      oPhi == -1 and sp.simplify(coeff_at(Phi, a0, -1) - 4 * bb * e / 3) == 0)
            else:
                # (2.1)/(2.3) are m=0 statements; record what happens for m!=0
                check('S2 m!=0 contact e=%d: Phi pole order = e (so (2.3) is m=0 only)' % e,
                      oPhi == -e)
    # simple-A noncontact and regular noncontact
    for f in (1, 2, 3):
        b0 = rnd()
        R = y**2 + rnd() * y + rnd()
        while R.subs(y, b0) == 0:
            R = y**2 + rnd() * y + rnd()
        q = (y - b0)**f * R
        bb = rnd()
        g = rnd() + rnd() * y
        T = 1 / (y - b0) + g
        Z = sp.cancel(q**2 * T)
        Phi = sp.cancel(Z * (Z + 2 * bb / 3) / q**2)
        check('S2 simple-A f=%d: ord Z = 2f-1, lead q_f^2' % f,
              ord_at(Z, b0) == 2 * f - 1
              and sp.simplify(coeff_at(Z, b0, 2 * f - 1) - R.subs(y, b0)**2) == 0)
        check('S2 simple-A f=%d: Phi simple pole Res 2b/3' % f,
              ord_at(Phi, b0) == -1
              and sp.simplify(coeff_at(Phi, b0, -1) - 2 * bb / 3) == 0)
        T = g
        Z = sp.cancel(q**2 * T)
        Phi = sp.cancel(Z * (Z + 2 * bb / 3) / q**2)
        check('S2 regular f=%d: ord Z >= 2f, Phi regular' % f,
              ord_at(Z, b0) >= 2 * f and ord_at(Phi, b0) >= 0)


def section2_residue_identity():
    """(2.4): synthesise T from its principal parts (contact alpha of mult e,
    simple-A beta) plus nothing else and read theta at infinity."""
    t = sp.symbols('t')
    for (e, f) in ((1, 1), (2, 1), (1, 2), (2, 2)):
        a0, b0 = rnd(), rnd()
        while a0 == b0:
            b0 = rnd()
        k = 2
        q = y**k * (y - a0)**e * (y - b0)**f
        bb, mm = rnd(), 0
        core = -2 * bb / (3 * q**2) + mm / (y * q) - 2 * sp.diff(q, y) / q
        s = sp.expand(sp.series(core, y, a0, 1).removeO().subs(y, t + a0))
        PPa = sum(s.coeff(t, -j) / (y - a0)**j for j in range(1, 2 * e + 1))
        T = PPa + 1 / (y - b0)
        theta = sp.limit(y * T, y, sp.oo)
        res_a = s.coeff(t, -1)
        pred = 1 - 2 * e - (2 * bb / 3) * coeff_at(1 / q**2, a0, -1)
        check('S2 (2.4) residue count (e,f)=(%d,%d): theta = s - 2h - (2b/3)Res(1/q^2)' % (e, f),
              sp.simplify(theta - pred) == 0 and sp.simplify(res_a - (pred - 1)) == 0)


# ---------------------------------------------------------------- C: section 3
def Bfun(p, q):
    """Beta function B(p,q) exactly for positive integers."""
    return sp.factorial(p - 1) * sp.factorial(q - 1) / sp.factorial(p + q - 1)


def section3_equations():
    """(3.1) from the factorised Z' and the local orders, symbolically in
    alpha, beta, gamma, K for small (e,f); the quadratic; identity (3.2)."""
    t = sp.symbols('t')
    for (e, f) in ((1, 1), (2, 1), (1, 2), (2, 2), (3, 2)):
        E0, F0 = 2 * e * (2 * e - 1), 2 * f - 1
        Zp = K * y**5 * (y - al)**(2 * e - 2) * (y - be)**(2 * f - 2) * (y - ga)
        ca = sp.expand(Zp.subs(y, t + al)).coeff(t, 2 * e - 2)   # [(y-al)^(2e-2)] Z'
        cb = sp.expand(Zp.subs(y, t + be)).coeff(t, 2 * f - 2)
        # (2.1): [(y-al)^(2e-1)] Z = -2e (al^2 (al-be)^f)^2 ; residue 1: [(y-be)^(2f-1)] Z = (be^2 (be-al)^e)^2
        conda = ca - (2 * e - 1) * (-2 * e) * (al**2 * (al - be)**f)**2
        condb = cb - (2 * f - 1) * (be**2 * (be - al)**e)**2
        pa = al**4 * (al - be)**(2 * f - 2) * (K * al * (al - ga) + E0 * (al - be)**2)
        pb = be**4 * (be - al)**(2 * e - 2) * (K * be * (be - ga) - F0 * (be - al)**2)
        check('S3 (3.1) simple-A (e,f)=(%d,%d) both equations' % (e, f),
              sp.expand(conda - pa) == 0 and sp.expand(condb - pb) == 0)
        Zr = K * y**5 * (y - al)**(2 * e - 2) * (y - be)**(2 * f - 1)
        car = sp.expand(Zr.subs(y, t + al)).coeff(t, 2 * e - 2)
        condr = car - (2 * e - 1) * (-2 * e) * (al**2 * (al - be)**f)**2
        par = al**4 * (al - be)**(2 * f - 1) * (K * al + E0 * (al - be))
        check('S3 regular (e,f)=(%d,%d): K alpha = -E0(alpha-beta)' % (e, f),
              sp.expand(condr - par) == 0)
        # quadratic after alpha=1, z=beta: eliminate gamma
        z = sp.symbols('z')
        eq1 = K * (1 - ga) + E0 * (1 - z)**2
        eq2 = K * z * (z - ga) - F0 * (z - 1)**2
        res = sp.factor(sp.resultant(eq1, eq2, ga))
        quad = E0 * z**2 + (F0 - E0 - K) * z - F0
        check('S3 quadratic (e,f)=(%d,%d): resultant = K(z-1)*quad' % (e, f),
              sp.expand(res - K * (z - 1) * quad) == 0 or sp.expand(res + K * (z - 1) * quad) == 0)
        disc = (F0 - E0 - K)**2 + 4 * E0 * F0
        check('S3 discriminant positive (e,f)=(%d,%d) for real K' % (e, f), 4 * E0 * F0 > 0)
        # (3.2)
        gam = (E0 + F0 * al**2) / (E0 + F0 * al)
        lhs = F0 * gam**2 - 4 * E0 * (1 - gam)
        rhs = F0 * (E0 * (1 - 2 * al) - F0 * al**2)**2 / (E0 + F0 * al)**2
        check('S3 (3.2) identity (e,f)=(%d,%d)' % (e, f), sp.simplify(lhs - rhs) == 0)
        # gamma formula from eliminating K in (3.1) with beta=1
        Ksol = F0 * (1 - al)**2 / (1 - ga)
        first = sp.numer(sp.together(Ksol * al * (al - ga) + E0 * (al - 1)**2))
        gsol = sp.solve(first, ga)
        check('S3 gamma=(E0+F0 a^2)/(E0+F0 a) from (3.1), (e,f)=(%d,%d)' % (e, f),
              any(sp.simplify(gs - gam) == 0 for gs in gsol))


def section3_rayleigh():
    """(3.3): exact generalized eigenvalues of the Jacobi form on deg<=n."""
    for F0 in range(1, 7):
        for n in range(0, 5):
            M = sp.zeros(n + 1, n + 1)
            G = sp.zeros(n + 1, n + 1)
            for i in range(n + 1):
                for j in range(n + 1):
                    G[i, j] = Bfun(i + j + 6, F0)
                    M[i, j] = i * j * Bfun(i + j + 5, F0 + 1) if i * j else 0
            ev = sp.Poly((M - lam * G).det(), lam).all_roots()
            pred = sorted(j * (j + F0 + 5) for j in range(n + 1))
            check('S3 (3.3) eigenvalues F0=%d n=%d are j(j+F0+5)' % (F0, n),
                  sorted(ev) == pred)


def section3_contradiction():
    """Independent core: with gamma the exact w-mean of y,
    F0 gamma^2 - 4 E0 (1-gamma) < 0 for EVERY real alpha (needed: >= 0 by (3.2)).
    Regular case: the integral of Z' over (0,1) never vanishes for real alpha."""
    for e in range(1, 6):
        for f in range(1, 6):
            E0, F0 = 2 * e * (2 * e - 1), 2 * f - 1
            pw = sp.Poly(sp.expand((y - al)**(2 * e - 2)), y)
            I0 = sum(c * Bfun(k + 6, F0) for (k,), c in pw.terms())
            I1 = sum(c * Bfun(k + 7, F0) for (k,), c in pw.terms())
            gam = I1 / I0
            expr = sp.together(F0 * gam**2 - 4 * E0 * (1 - gam))
            N = sp.Poly(sp.expand(sp.numer(expr)), al)
            D = sp.Poly(sp.expand(sp.denom(expr)), al)
            nreal = N.count_roots() if N.degree() > 0 else 0
            dreal = D.count_roots() if D.degree() > 0 else 0
            sgn = N.eval(sp.Rational(1, 3)) * D.eval(sp.Rational(1, 3))
            check('S3 core (e,f)=(%d,%d): F0 gamma^2 - 4E0 delta < 0 for all real alpha' % (e, f),
                  nreal == 0 and dreal == 0 and sgn < 0)
            J = sum(c * Bfun(k + 6, 2 * f) * (-1)**(2 * f - 1) for (k,), c in pw.terms())
            JP = sp.Poly(sp.expand(J), al)
            jreal = JP.count_roots() if JP.degree() > 0 else 0
            check('S3 regular (e,f)=(%d,%d): int_0^1 Z\'/K != 0 for all real alpha' % (e, f),
                  jreal == 0 and JP.eval(sp.Rational(1, 3)) < 0)


def section3_exact_small():
    """Exact closure of the simple-A necessary system for small (e,f) over Q,
    beta=1: Z(1)=0, (3.1a), (3.1b), K^2=(2d-1)^2 d/3, alpha not in {0,1}."""
    for (e, f) in ((1, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3)):
        d = 2 + e + f
        E0, F0 = 2 * e * (2 * e - 1), 2 * f - 1
        Zp = y**5 * (y - al)**(2 * e - 2) * (y - 1)**(2 * f - 2) * (y - ga)
        Z1 = sp.integrate(sp.expand(Zp), (y, 0, 1))
        gsol = sp.solve(Z1, ga)[0]
        Ksol = F0 * (1 - al)**2 / (1 - gsol)
        P1 = sp.Poly(sp.numer(sp.together(Ksol * al * (al - gsol) + E0 * (al - 1)**2)), al)
        P2 = sp.Poly(sp.numer(sp.together(Ksol**2 - (2 * d - 1)**2 * sp.Rational(d, 3))), al)
        g = sp.gcd(P1, P2)
        roots_ok = all(r in (0, 1) for r in sp.Poly(g, al).all_roots()) if g.degree() > 0 else True
        check('S3 exact (e,f)=(%d,%d): necessary system has no alpha outside {0,1}' % (e, f),
              roots_ok)


# ---------------------------------------------------------------- D: section 4
def pp_at_one(expr, order):
    """Principal part at y=1 as a dict j -> coefficient of (1-y)^(-j)."""
    t = sp.symbols('t')
    s = sp.expand(sp.series(expr, y, 1, 1).removeO().subs(y, 1 + t))
    return {j: sp.expand(s.coeff(t, -j) * (-1)**j) for j in range(1, order + 1)}


def section4():
    """m!=0 two-location profile: PP coefficients from series, the note's
    closed forms, positivity, monotone ratio, mean domination, and the
    direct incompatibility of T(0)=T'(0)=0 for delta in {0,1}."""
    emax, fmax = 6, 6
    for e in range(1, emax + 1):
        for f in range(1, fmax + 1):
            r = sp.Rational(e, f)
            v = sp.Rational(e, e + f)
            p = (1 - y)**e * (1 + r * y)**f
            # beta/alpha = -f/e from q'(0)=0, q=(y-alpha)^e (y-beta)^f
            qq = (y - 1)**e * (y - be)**f
            bsol = sp.solve(sp.diff(qq, y).subs(y, 0), be)
            check('S4 (e,f)=(%d,%d): q\'(0)=0 gives beta=-f/e (nonzero root)' % (e, f),
                  [s0 for s0 in bsol if s0 != 0] == [-sp.Rational(f, e)])
            cP = pp_at_one(1 / p**2, 2 * e)
            dQ = pp_at_one(1 / (y * p), e)
            cpred = {j: (1 + r)**(-2 * f) * sp.binomial(2 * f + 2 * e - j - 1, 2 * e - j) * v**(2 * e - j)
                     for j in range(1, 2 * e + 1)}
            dpred = {j: (1 + r)**(-f) * sum(sp.binomial(f + l - 1, l) * v**l for l in range(0, e - j + 1))
                     for j in range(1, e + 1)}
            check('S4 (e,f)=(%d,%d): c_j closed form' % (e, f),
                  all(sp.simplify(cP[j] - cpred[j]) == 0 for j in cP))
            check('S4 (e,f)=(%d,%d): d_j closed form' % (e, f),
                  all(sp.simplify(dQ[j] - dpred[j]) == 0 for j in dQ))
            check('S4 (e,f)=(%d,%d): all c_j, d_j > 0' % (e, f),
                  all(c > 0 for c in cP.values()) and all(dd > 0 for dd in dQ.values()))
            ratios = [cP[j] / dQ[j] for j in range(1, e + 1)]
            check('S4 (e,f)=(%d,%d): c_j/d_j strictly increasing on 1..e' % (e, f),
                  all(ratios[i] < ratios[i + 1] for i in range(e - 1)))
            P0, P1 = sum(cP.values()), sum(j * c for j, c in cP.items())
            Q0, Q1 = sum(dQ.values()), sum(j * dd for j, dd in dQ.items())
            check('S4 (e,f)=(%d,%d): P1/P0 > Q1/Q0 and Q1/Q0 >= 1' % (e, f),
                  P1 / P0 > Q1 / Q0 and Q1 / Q0 >= 1)
            # direct incompatibility: T = -B0 P + Q + 2e/(1-y) + delta/(y+f/e)
            Pf = sum(c / (1 - y)**j for j, c in cP.items())
            Qf = sum(dd / (1 - y)**j for j, dd in dQ.items())
            for delta in (0, 1):
                T = -B0 * Pf + Qf + 2 * e / (1 - y) + delta / (y + sp.Rational(f, e))
                T0 = T.subs(y, 0)
                T1 = sp.diff(T, y).subs(y, 0)
                sol = sp.solve(T0, B0)
                check('S4 (e,f)=(%d,%d) delta=%d: T(0)=0 forces B0>0 and then T\'(0)!=0' % (e, f, delta),
                      len(sol) == 1 and sol[0] > 0 and sp.simplify(T1.subs(B0, sol[0])) != 0)
                if delta == 0:
                    # the only T(0)=T'(0)=0 rational function of this shape would need both;
                    # record the sign of the defect
                    defect = sp.simplify(T1.subs(B0, sol[0]))
                    check('S4 (e,f)=(%d,%d): defect T\'(0) < 0 (P1/P0 > Q1/Q0 direction)' % (e, f),
                          defect < 0)


def section4_T_from_square():
    """The m!=0 origin conditions T(0)=T'(0)=0 hold for ANY (q,A) with the
    stated jets (no solution needed); and the PP of -2b/(3q^2)+m/(yq)-2q'/q at
    alpha=1 equals -B0 P + Q + 2e/(1-y) with B0 = 2b/(3 m^2), q = m p."""
    for (e, f) in ((1, 1), (2, 1), (1, 2), (2, 3)):
        r = sp.Rational(e, f)
        p = (1 - y)**e * (1 + r * y)**f
        mm, bb = rnd(), rnd()
        q = mm * p
        core = -2 * bb / (3 * q**2) + mm / (y * q) - 2 * sp.diff(q, y) / q
        pp = pp_at_one(core, 2 * e)
        cP = pp_at_one(1 / p**2, 2 * e)
        dQ = pp_at_one(1 / (y * p), e)
        pred = {j: -(2 * bb / (3 * mm**2)) * cP[j] + dQ.get(j, 0) + (2 * e if j == 1 else 0)
                for j in range(1, 2 * e + 1)}
        check('S4 PP decomposition (e,f)=(%d,%d): PP_1(core) = -B0 P + Q + 2e/(1-y)' % (e, f),
              all(sp.simplify(pp[j] - pred[j]) == 0 for j in pp))


# ---------------------------------------------------------------- E: controls
def controls():
    x = sp.symbols('x')
    Cc = x**2 * y * (y + 1)**3
    Dd = x * y * (y + 1)
    jac = sp.expand(sp.diff(Cc, x) * sp.diff(Dd, y) - sp.diff(Cc, y) * sp.diff(Dd, x))
    check('CTRL Abhyankar: dC^dD = C dx^dy (control reproduced; note has no power step)',
          sp.expand(jac - Cc) == 0)
    check('CTRL Abhyankar pair is not of the reconstruction shape deg_x (3,2)',
          (sp.degree(Cc, x), sp.degree(Dd, x)) == (2, 1))
    # b=0 homogeneous d=3 family: solves the square, theta=1 fits (0.2), but (0.1) FAILS
    mm = sp.Rational(5, 3)
    q = y**3 + mm
    A = -q**2 / 4
    check('CTRL b=0 family q=y^3+m, A=-q^2/4 solves the c=0 square', square(q, A, mm, 0) == 0)
    T = sp.cancel(Tfun(q, A, mm, 0))
    check('CTRL b=0 family: T = y^2/q', sp.simplify(T - y**2 / q) == 0)
    theta = sp.limit(y * T, y, sp.oo)
    a = sp.Poly(A, y).LC()
    check('CTRL b=0 family: theta = 1/2 - 1/(8a) = 1, theta^2 = d/3, f_3(a)=0',
          theta == 1 and sp.Rational(1, 2) - 1 / (8 * a) == 1
          and (6 - 24) * a**2 - 3 * a + sp.Rational(3, 8) == 0)
    r0 = sp.Poly(q, y).all_roots()[0]
    core = 0 / q**2 + mm / (y * q) - 2 * sp.diff(q, y) / q
    res_true = sp.residue(T, y, r0)
    res_pp = sp.residue(core, y, r0)
    check('CTRL b=0 family: (0.1) gives a WRONG residue (b!=0 is load-bearing in (0.1))',
          sp.simplify(res_true - sp.Rational(1, 3)) == 0
          and sp.simplify(res_pp + sp.Rational(7, 3)) == 0)
    check('CTRL b=0 family: ord A = 2 = 2e at each root, so it IS a contact by the trichotomy',
          sp.Poly(sp.expand(A), y).degree() == 6
          and all(sp.simplify(A.subs(y, rr)) == 0 and sp.simplify(sp.diff(A, y).subs(y, rr)) == 0
                  for rr in sp.Poly(q, y).all_roots()))
    # (0.2) symbolic in d: both roots real, theta^2 = d/3
    dsym, asym = sp.symbols('d a', positive=True)
    fd = (6 - 8 * dsym) * asym**2 - 3 * asym + sp.Rational(3, 8)
    disc = sp.discriminant(fd, asym)
    theta_s = sp.Rational(1, 2) - 1 / (8 * asym)
    rem = sp.simplify((theta_s**2 - dsym / 3) * 24 * asym**2 - fd)
    check('CTRL (0.2): discriminant 12d > 0 (both roots real), theta^2 - d/3 = f_d/(24 a^2)',
          sp.simplify(disc - 12 * dsym) == 0 and rem == 0)
    check('CTRL (0.2): a != 3/4 for every d >= 1 (deg F\' = 2d-2 in section 2)',
          sp.simplify(fd.subs(asym, sp.Rational(3, 4)) - (sp.Rational(3, 2) - sp.Rational(9, 2) * dsym)) == 0)
    # Jacobian-zero composition and triangular automorphism: no c=0 ODE image; recorded only
    P = x + y**3
    Q = y + P**2
    jac2 = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    check('CTRL automorphism x+y^3, y+P^2 has bracket 1 (outside the normalized ODE image)', jac2 == 1)


def main():
    t0 = time.time()
    section1_m0()
    section1_mnz()
    section2_local()
    section2_residue_identity()
    section3_equations()
    section3_rayleigh()
    section3_contradiction()
    section3_exact_small()
    section4()
    section4_T_from_square()
    controls()
    print('SUMMARY: %d PASS, %d FAIL, %.1f seconds' % (PASS, FAIL, time.time() - t0))
    return FAIL


if __name__ == '__main__':
    sys.exit(main())
