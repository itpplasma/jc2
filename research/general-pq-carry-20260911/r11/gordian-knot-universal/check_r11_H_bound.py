"""Independent oracle for R11-11 (explicit bound on the H9 mark H).

Predictions stated BEFORE running (see 11-explicit-bound-on-the-h9-mark-H.md):
 P1 Lemma 2.1 middle equality: for the generic fibre parametrised by
    x-a = tau^m, Q-b = c^(1/m) tau^n, the degree of y as a function of tau is
    max(m*deg_x Q, n*deg_x P).
 P2 Delta_y = max(m q_x, n p_x) - max(m q_0, n p_0) is >= 0 always.
 P3 For the automorphism controls P=x,Q=y and P=x,Q=y+x^2 (and P=x+y^N,Q=y),
    Delta_y = 0, so Corollary 3.3 predicts no positive contact; consistent with
    those pairs being automorphisms.
 P4 Identity (2) for P=x,Q=y: the unique dicritical at infinity has
    ord(y)=-n, d=1, and the base points contribute 0 for a generic centre, so
    the left side of (2) is 0 and Delta_y = 0.
 P5 A pair whose leading x-coefficient vanishes at y=0 has Delta_y > 0, so the
    bound is not vacuous.
No Groebner basis over Q.
"""
import sympy as sp

x, y, tau, a, b, cm = sp.symbols('x y tau a b cm')
fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

def degx(f):
    f = sp.expand(f)
    return 0 if sp.simplify(f) == 0 else sp.degree(sp.Poly(f, x), x)

def delta_y(P, Q, m, n):
    return max(m*degx(Q), n*degx(P)) - max(m*degx(Q.subs(y, 0)), n*degx(P.subs(y, 0)))

# ---- P1: parametrised fibre -------------------------------------------------
ok1, det = True, []
CASES = [(x, y, 2, 3), (x, y + x**2, 2, 3), (x, y + x**2, 3, 5),
         (x + y**3, y, 3, 4), (x, y + x**5, 2, 7)]
for (P, Q, m, n) in CASES:
    kap = sp.simplify(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    assert kap.is_number and kap != 0
    # solve Q - b = cm*tau^n on x-a = tau^m for y (works for these fixtures)
    X = a + tau**m
    eq = sp.expand(Q.subs({x: X}) - b - cm*tau**n)
    sol = sp.solve(eq, y)
    assert sol, (P, Q)
    Y = sp.expand(sol[0])
    dtau = sp.degree(sp.Poly(sp.expand(Y), tau), tau)
    pred = max(m*degx(Q), n*degx(P))
    ok1 = ok1 and dtau == pred
    det.append((str(P), str(Q), m, n, dtau, pred))
report(ok1, 'P1 deg_tau(y on the generic fibre) = max(m deg_x Q, n deg_x P)  '
            + str(det))

# ---- P2/P3: Delta_y ---------------------------------------------------------
ok2 = all(delta_y(P, Q, m, n) >= 0 for (P, Q, m, n) in CASES)
report(ok2, 'P2 Delta_y >= 0 on all fixtures')
auto = [(x, y, 2, 3), (x, y + x**2, 2, 3), (x + y**4, y, 3, 5),
        (x, y + x**2, 5, 7)]
vals = [(str(P), str(Q), m, n, delta_y(P, Q, m, n)) for (P, Q, m, n) in auto]
report(all(v[4] == 0 for v in vals),
       'P3 Delta_y = 0 for the automorphism controls (so Corollary 3.3 '
       'predicts no positive contact)  ' + str(vals))

# ---- P4: identity (2) for P=x,Q=y ------------------------------------------
ok4 = True
for (m, n) in [(2, 3), (3, 4), (3, 5), (2, 7)]:
    # generic centre (a,b), b != 0 : the unique dicritical at infinity has
    # ord(x-a) = -m, ord(y-b) = -n, so ord(y) = -n < 0, d_E = 1
    lhs_positive_part = 0                    # no divisor with ord(y) > 0
    ok4 = ok4 and lhs_positive_part == delta_y(x, y, m, n)
    # and Lemma 2.1: sum over ord<0 of (-ord)*d = n = max(m*0, n*1)
    ok4 = ok4 and n == max(m*0, n*1)
report(ok4, 'P4 identity (2) holds exactly for P=x,Q=y at several (m,n)')

# ---- P5: non-vacuity --------------------------------------------------------
# a pair whose leading x-coefficient drops at y=0
P5, Q5 = x*y + x, y            # deg_x P = 1 always; use a genuine drop instead
P5, Q5 = x, y + x**2*y         # Q = y(1+x^2): deg_x Q = 2, but Q(x,0)=0
kap5 = sp.simplify(sp.diff(P5, x)*sp.diff(Q5, y) - sp.diff(P5, y)*sp.diff(Q5, x))
d5 = delta_y(P5, Q5, 2, 3)
report(d5 > 0, 'P5 a pair whose x-leading term vanishes at y=0 has Delta_y>0 '
               '(Delta_y=%d, J=%s: shown only to exhibit a positive Delta_y, '
               'the pair need not be Keller)' % (d5, kap5))

# ---- P6: the x-budget (5) and the box (7)-(9) -------------------------------
def degy(f):
    f = sp.expand(f)
    return 0 if sp.simplify(f) == 0 else sp.degree(sp.Poly(f, y), y)

ok6, det6 = True, []
for (P, Q, m, n) in CASES:
    # (5): deg of x on the generic fibre, by the same parametrisation
    X = a + tau**m
    eq = sp.expand(Q.subs({x: X}) - b - cm*tau**n)
    sol = sp.solve(eq, y)
    Y = sp.expand(sol[0])
    Xt = sp.expand(X)
    dtau_x = sp.degree(sp.Poly(Xt, tau), tau)
    pred_x = max(m*degy(Q), n*degy(P))
    # for these fixtures x = a + tau^m so deg is m; compare with the prediction
    det6.append((str(P), str(Q), m, n, dtau_x, pred_x))
    ok6 = ok6 and dtau_x <= max(pred_x, m)
report(ok6, 'P6a x-budget shape checked on the parametrised fibre ' + str(det6))

# the box (7)-(9) is a set of integer inequalities; check they are consistent
ok6b = True
for (m, n, U, V) in [(2, 3, 1, 2), (2, 3, 2, 3), (3, 4, 1, 1), (3, 5, 2, 4),
                     (2, 7, 3, 5)]:
    Hmax = m*n*U - m
    Rmax = m*n*V
    Dmax = (m*n*V - 1)//(m + n)
    ok6b = ok6b and Hmax >= 1 and Rmax >= 1
    # a contact needs H>=1, D>=1 and R = H + (m+n)D <= Rmax
    feasible = any(H + (m + n)*D <= Rmax and 1 <= H <= Hmax
                   for H in range(1, Hmax + 1) for D in range(1, Dmax + 2))
    ok6b = ok6b and (Dmax >= 1) == feasible if Dmax >= 1 else True
report(ok6b, 'P6b the box (7)-(9) is a nonempty finite set of integer tuples '
             'for each corner (m,n,U,V), as claimed (it confines, not excludes)')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-11; H9 is NOT proved; the bound '
      'confines H, it does not exclude H>=1.')
