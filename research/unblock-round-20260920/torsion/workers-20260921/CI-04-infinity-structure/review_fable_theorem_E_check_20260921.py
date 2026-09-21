#!/usr/bin/env python3
"""Independent reviewer checks for CI-04 02-result.md (Fable reviewer, 21 Sep 2026).

M1  (E.2) counter-control: automorphism (P,Q') = (x+y^2, y+(x+y^2)^2), deg P=2,
    deg Q'=4, in the candidate's own minimal P-model (four blow-ups over
    [1:0:0]).  Chart (s,t): E4={s=0} (pole section), E3={t=0} (reduced P_oo
    component adjacent to E4).  For Q=y: n_E3=n_E4=1, rho_E3=0.  For Q'=y+P^2:
    n_E4=1 but n_E3=2, rho_E3=1 (resonant), Q' indeterminate at E3 cap E4.
    So "n_E' = n_E and E' nonresonant" in (E.2) is false; lambda_E' = -n_E-1,
    m_E'=1 survive.
M2  same phenomenon on F_1 for (x, y+x^2) (deg P = 1).
M3  Theorem E load-bearing hypotheses: (x^2, y) is proper but not etale and its
    pole-type dicritical {y=oo} has phi-degree 2; the localized Keller pair
    (-x^-a/a, x^(a+1) y) is etale but D contains {U=0} and {y=oo} has degree a.
M4  Proposition D tightening: S(zeta) = zeta * int_0^1 (1-u^b)^(m-1) du != 0 for
    every b,m >= 1, so D(iv) is unconditional; direct plane check of
    dP ^ dR = -dx ^ dy and of the pole/regularity of R for (b,m) in a grid.
"""
import sys
import sympy as sp

fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails += 1


def ord_along(expr, var, others):
    """Order of a rational function along {var = 0} (generic values of others)."""
    expr = sp.together(sp.simplify(expr))
    num, den = sp.fraction(expr)
    num, den = sp.Poly(sp.expand(num), var), sp.Poly(sp.expand(den), var)
    low = lambda p: min(m[0] for m in p.monoms())
    return low(num) - low(den)


def jac(f, g, u, v):
    return sp.simplify(sp.diff(f, u) * sp.diff(g, v) - sp.diff(f, v) * sp.diff(g, u))


# ---------------------------------------------------------------- M1
s, t = sp.symbols('s t')
x = 1 / (s**2 * t**2 * (s**2 * t - 1))   # composite of the four blow-up charts
y = 1 / (s * t)
P = sp.simplify(x + y**2)
check('M1 chart: P = 1/(t (s^2 t - 1))', sp.simplify(P - 1 / (t * (s**2 * t - 1))) == 0)
check('M1 E4={s=0} is a P-dicritical section: P|_E4 = -1/t', sp.simplify(P.subs(s, 0) + 1 / t) == 0)
check('M1 ord_E3(P) = -1 (m_E3 = 1)', ord_along(P, t, [s]) == -1)
Jxy = jac(x, y, s, t)     # pullback of dx^dy = kappa^-1 dP^dQ for any mate
check('M1 lambda_E4 = ord_E4(dx^dy)+1 = -1', ord_along(Jxy, s, [t]) + 1 == -1)
check('M1 lambda_E3 = ord_E3(dx^dy)+1 = -2 (= -n_E4 - 1)', ord_along(Jxy, t, [s]) + 1 == -2)
Q = y
Qp = y + (x + y**2)**2
X, Y = sp.symbols('x y')
check('M1 (x+y^2, y+(x+y^2)^2) is Keller: J = 1',
      jac(X + Y**2, Y + (X + Y**2)**2, X, Y) == 1)
for name, q, exp3, exprho in [('Q=y', Q, -1, 0), ("Q'=y+P^2", Qp, -2, 1)]:
    n4 = -ord_along(q, s, [t])
    n3 = -ord_along(q, t, [s])
    check(f'M1 {name}: n_E4 = 1', n4 == 1)
    check(f'M1 {name}: n_E3 = {-exp3}', n3 == -exp3)
    rho3 = -2 - (-1) - (-n3)
    check(f'M1 {name}: rho_E3 = lambda - alpha - beta = {exprho}', rho3 == exprho)
    ratio = sp.simplify(q / P**n3).subs(t, 0)
    check(f'M1 {name}: ratio (Q/P^n_E3)|_E3 {"non" if exprho == 0 else ""}constant',
          (sp.diff(ratio, s) != 0) == (exprho == 0))
    num, den = sp.fraction(sp.together(q))
    check(f'M1 {name}: numerator at node E3 cap E4 {"nonzero" if exprho == 0 else "zero"} '
          '(psi regular iff nonresonant)', (num.subs({s: 0, t: 0}) != 0) == (exprho == 0))
check("M1 (E.2) claim 'n_E3 = n_E4' FAILS for Q'", -ord_along(Qp, t, [s]) != 1)

# ---------------------------------------------------------------- M2
x1 = 1 / t
y1 = 1 / (s * t)              # F_1 chart: E1 = {s=0} (dicritical), L = {t=0}
P1 = x1
Q1 = y1 + x1**2
check('M2 (x, y+x^2): ord_E1(Q) = -1, ord_L(Q) = -2 != -1',
      ord_along(Q1, s, [t]) == -1 and ord_along(Q1, t, [s]) == -2)
J1 = jac(x1, y1, s, t)
check('M2 lambda_L = -2, lambda_E1 = -1 (tree), rho_L = -2+1+2 = 1 (resonant)',
      ord_along(J1, t, [s]) + 1 == -2 and ord_along(J1, s, [t]) + 1 == -1)

# ---------------------------------------------------------------- M3
# (x^2, y): proper, NOT etale; {y = oo} is a P-dicritical with Q-pole, phi-degree 2
u, v = sp.symbols('u v')          # chart at y = oo: y = 1/v, x = u
Pm, Qm = u**2, 1 / v
check('M3 (x^2,y): Jacobian nonconstant (2x)', jac(X**2, Y, X, Y) == 2 * X)
check('M3 (x^2,y): phi|_{y=oo} = u^2 has degree 2 (Theorem E conclusion fails, etale is load-bearing)',
      sp.degree(Pm.subs(v, 0), u) == 2)
for a in (2, 3):
    Pl, Ql = -X**(-a) / a, X**(a + 1) * Y
    check(f'M3 localized a={a}: J = 1', sp.simplify(jac(Pl, Ql, X, Y)) == 1)
    check(f'M3 localized a={a}: phi|_{{y=oo}} = -x^-a/a has degree {a} (D2 fails: U=0 subset D)',
          sp.degree(sp.numer(sp.together(Pl.subs(X, 1 / u))), u) == a)

# ---------------------------------------------------------------- M4
w, uu = sp.symbols('w u')
for b in range(2, 7):
    for m in range(2, 6):
        S = sp.integrate((w**b + 1)**(m - 1), (w, 0, w))
        zeta = sp.exp(sp.I * sp.pi / b)          # zeta^b = -1
        val = sp.nsimplify(sp.simplify(sp.expand(S.subs(w, zeta) / zeta)))
        integral = sp.integrate((1 - uu**b)**(m - 1), (uu, 0, 1))
        check(f'M4 b={b} m={m}: S(zeta)/zeta = int_0^1 (1-u^b)^(m-1) du = {integral} > 0',
              sp.simplify(val - integral) == 0 and integral > 0)
for b, m in [(2, 2), (3, 2), (2, 3), (3, 3)]:
    Pbm = X + X**(1 + b * m) * Y**b
    S = sp.integrate((w**b + 1)**(m - 1), (w, 0, w))
    R = -Y * sp.expand(S / w).subs(w, X**m * Y) / (1 + X**(b * m) * Y**b)**m
    check(f'M4 b={b} m={m}: dP ^ dR = -dx ^ dy on the plane', sp.simplify(jac(Pbm, R, X, Y) + 1) == 0)
    num, den = sp.fraction(sp.together(R))
    check(f'M4 b={b} m={m}: R regular along x=0, pole of order {m} along 1+x^(bm)y^b=0',
          sp.Poly(den, X).monoms()[-1][0] == 0
          and sp.factor(den).count(1 + X**(b * m) * Y**b) in (0, 1)
          and sp.simplify(den / (1 + X**(b * m) * Y**b)**m).is_number)
    check(f'M4 b={b} m={m}: P has no critical points',
          sp.solve([sp.diff(Pbm, X), sp.diff(Pbm, Y)], [X, Y]) == [])

print('FAILS =', fails)
sys.exit(1 if fails else 0)
