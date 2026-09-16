"""Independent oracle for R11-16 section 2 (an explicit bound on `mu`).

Predictions stated BEFORE running (see 16-cross-lane-and-degree-bound.md):
 P1 Newton-rectangle step: for a monomial valuation ord(x)=-A, ord(y)=-B (A,B
    any integers) and a polynomial P supported in 0<=i<=mU, 0<=j<=mV,
    ord(P) >= -mU*max(0,A) - mV*max(0,B). Checked on explicit random
    polynomials for >=6 (m,U,V,A,B) fixtures, including A<0 and B<0 cases.
 P2 Hence D_E <= U*a_E + V*b_E, with m*D_E := -ord(P), a_E := max(0,A),
    b_E := max(0,B), derived from P1's own numbers on the same fixtures.
 P3 The two budget sums on P=x,Q=y for (m,n) in {(2,3),(3,4),(3,5),(2,7)}:
    sum_E a_E d_E = m = max(m deg_y Q, n deg_y P) and
    sum_E b_E d_E = n = max(m deg_x Q, n deg_x P) hold exactly -- this is the
    GGV-independent content of `11` Lemma 2.1 / Theorem 5.1. But identifying
    the maxima further with m*n*U (resp. m*n*V) needs a SINGLE U with
    deg_x P=mU=deg_x Q (resp. V), and this degenerate fixture has none
    (deg_x P=1, deg_x Q=0 force two different U's). That GGV-vertex mismatch
    is EXPECTED here and is reported, not counted as a theorem failure.
 P4 Arithmetic of (1)-(2): for 1<m<n coprime, U,V>=1, 2mnUV>=3 (window
    3<=mu<=2mnUV nonempty) and 2mnUV<=mn(U+V)^2 (Bezout comparison), always
    true. The literal reading 'equality exactly when U=V' of that last
    inequality is FALSE for U,V>=1 (it would need U=V=0); the note's Remark
    2.2 only claims the qualitative 'sharper... by a factor of about two at
    U=V', whose exact form is mn(U+V)^2 = 2*(2mnUV) iff U=V, i.e.
    mn(U+V)^2 - 4mnUV = mn(U-V)^2 >= 0 -- verified instead.
 P5 Non-Keller control (x, xy): J(P,Q)=x is not a nonzero constant, and the
    frame formula partial_Q(f):=J(P,f)/J(P,Q) is then not a polynomial
    derivation -- witnessed by f=y, where J(P,f)/J(P,Q)=1/x. Shows the budget
    identities of P2/P3 are Keller-only.
No Groebner basis over Q.
"""
import math
import random

import sympy as sp

x, y = sp.symbols('x y')
fails = 0


def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1


# ---- P1 & P2: Newton-rectangle step and its D_E consequence ----------------
random.seed(20260916)

COMBOS = [(2, 3, 2, 2, -1), (3, 2, 4, -3, 5), (1, 5, 1, 0, 2),
          (4, 1, 3, -2, -4), (2, 2, 2, 7, 0), (3, 3, 3, -1, -1),
          (5, 1, 1, 3, -3)]


def random_support_poly(mU, mV, density=0.35):
    terms = []
    for i in range(mU + 1):
        for j in range(mV + 1):
            if random.random() < density:
                c = random.choice([k for k in range(-9, 10) if k != 0])
                terms.append(c * x**i * y**j)
    if not terms:
        i0, j0 = random.randint(0, mU), random.randint(0, mV)
        terms = [x**i0 * y**j0]
    return sp.Add(*terms)


fixtures = []          # (m,U,V,A,B,ord_P), shared by P1 and P2
ok1 = True
for (m, U, V, A, B) in COMBOS:
    mU, mV = m * U, m * V
    for _ in range(4):
        P = random_support_poly(mU, mV)
        monoms = sp.Poly(P, x, y).monoms()
        ord_P = min(-A * i - B * j for (i, j) in monoms)
        bound = -mU * max(0, A) - mV * max(0, B)
        ok1 = ok1 and ord_P >= bound
        fixtures.append((m, U, V, A, B, ord_P))
report(ok1, 'P1 ord(P) >= -mU*max(0,A) - mV*max(0,B) on %d random '
            'polynomials over %d (m,U,V,A,B) fixtures (incl. A<0, B<0)'
            % (len(fixtures), len(COMBOS)))

ok2 = True
for (m, U, V, A, B, ord_P) in fixtures:
    aE, bE = max(0, A), max(0, B)
    D_E = sp.Rational(-ord_P, m)
    ok2 = ok2 and D_E <= U * aE + V * bE
report(ok2, 'P2 D_E <= U*a_E + V*b_E on the same %d fixtures '
            '(D_E := -ord(P)/m)' % len(fixtures))

# ---- P3: the two budget sums on P=x, Q=y ------------------------------------
dxP, dyP, dxQ, dyQ = 1, 0, 0, 1     # P=x, Q=y
ok3_core, ok3_ggv, det3 = True, True, []
for (m, n) in [(2, 3), (3, 4), (3, 5), (2, 7)]:
    # closed-form dicritical data at infinity for generic target (a,b), b!=0
    # (note 12 Controls): ord(x-a)=-m, ord(y-b)=-n; adding a finite constant
    # does not change a negative order, so ord(x)=-m, ord(y)=-n, d_E=1, the
    # unique dicritical at infinity.
    aE, bE, dE = m, n, 1
    lhs_a, rhs_a = aE * dE, max(m * dyQ, n * dyP)
    lhs_b, rhs_b = bE * dE, max(m * dxQ, n * dxP)
    ok3_core = ok3_core and lhs_a == m == rhs_a and lhs_b == n == rhs_b
    # a single GGV vertex needs deg_x P=mU=deg_x Q and deg_y P=mV=deg_y Q:
    U_P, U_Q = sp.Rational(dxP, m), sp.Rational(dxQ, n)
    V_P, V_Q = sp.Rational(dyP, m), sp.Rational(dyQ, n)
    ok3_ggv = ok3_ggv and (U_P != U_Q) and (V_P != V_Q)
    det3.append((m, n, lhs_a, rhs_a, lhs_b, rhs_b, U_P, U_Q, V_P, V_Q))
report(ok3_core, 'P3a sum_E a_E d_E=m=max(m deg_y Q,n deg_y P) and '
                 'sum_E b_E d_E=n=max(m deg_x Q,n deg_x P) hold exactly on '
                 'P=x,Q=y  (m,n,lhs_a,rhs_a,lhs_b,rhs_b,U_P,U_Q,V_P,V_Q)='
                 + str(det3))
report(ok3_ggv, 'P3b EXPECTED mismatch: no single GGV vertex (U,V) fits '
                'P=x,Q=y (U_from_P != U_from_Q and V_from_P != V_from_Q in '
                'every row above); this is the documented degenerate '
                'control, reported and NOT counted as a theorem failure')

# ---- P4: arithmetic of the window (1) and the Bezout comparison (2) --------
det4 = []
ok4a = True
for m in range(2, 6):
    for n in range(m + 1, 9):
        if math.gcd(m, n) != 1:
            continue
        for U in range(1, 5):
            for V in range(1, 5):
                window = 2 * m * n * U * V >= 3
                bezout = 2 * m * n * U * V <= m * n * (U + V)**2
                ok4a = ok4a and window and bezout
                det4.append((m, n, U, V))
report(ok4a, 'P4a window 3<=2mnUV nonempty, and 2mnUV<=mn(U+V)^2 (Bezout), '
             'hold on %d (m,n,U,V) with 1<m<n coprime, U,V in [1,4]'
             % len(det4))

ms, ns, Us, Vs = sp.symbols('m n U V')
identity = sp.expand(ms * ns * (Us + Vs)**2 - 4 * ms * ns * Us * Vs
                      - ms * ns * (Us - Vs)**2)
ok4b = (identity == 0)
ok4b = ok4b and all(2 * m * n * U * V != m * n * (U + V)**2
                     for (m, n, U, V) in det4 if U == V)
ok4b = ok4b and all((m * n * (U + V)**2 == 2 * (2 * m * n * U * V))
                     == (U == V) for (m, n, U, V) in det4)
report(ok4b, "P4b CORRECTION: the literal 'equality in 2mnUV<=mn(U+V)^2 "
             "exactly when U=V' is FALSE for U,V>=1 (confirmed strict on "
             "every U=V fixture, e.g. m=2,n=3,U=V=1: 12<24); the note's own "
             "Remark 2.2 claims only the qualitative factor-of-about-two, "
             "whose exact form mn(U+V)^2=2*(2mnUV) iff U=V is verified "
             "symbolically and on all fixtures instead")

# ---- P5: non-Keller control (x, xy) -----------------------------------------
def jac(F, G):
    return sp.expand(sp.diff(F, x) * sp.diff(G, y) - sp.diff(F, y) * sp.diff(G, x))


P5expr, Q5expr = x, x * y
J5 = jac(P5expr, Q5expr)
ok5a = (J5 == x) and bool(J5.free_symbols)
report(ok5a, 'P5a J(x,xy) = x, not a nonzero constant (J=%s)' % J5)

f5 = y
Jf5 = jac(P5expr, f5)
ratio = sp.together(Jf5 / J5)
ok5b = not ratio.is_polynomial(x, y)
report(ok5b, "P5b partial_Q(f):=J(P,f)/J(P,Q) is not a polynomial "
             "derivation for (P,Q)=(x,xy): f=y gives J(P,f)/J(P,Q)=%s, not "
             "a polynomial -- the budget identities of P2/P3 are Keller-"
             "only" % ratio)

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-16 section 2 arithmetic only; this '
      'does NOT prove H9, H10, B16, mu<=2 or JC2 -- mu<=2 remains the '
      'stated first gap.')
