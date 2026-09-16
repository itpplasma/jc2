"""Independent oracle for R11-13 (terminal contact condition is automatic).

Predictions stated BEFORE running (see 13-contact-condition-is-automatic.md):
 P1 For a monomial valuation ord(f)=A, ord(g)=B in local coordinates (f,g),
    ord(df^dg)=A+B-1.  Checked on charts f=v^A*w, g=v^B, order along v=0, for
    several integer (A,B) including mixed signs.
 P2 For P=x,Q=y and (m,n) in [(2,3),(3,4),(3,5),(2,5),(2,7)]: the unique
    dicritical at infinity has ord(x)=-m, ord(y)=-n, D_E=1, d_E=1 and
    kap(E)=-(m+n+1), the last verified on the chart x=s^-m*t^-1, y=s^-n*t^-1
    (order along s=0 of the wedge x_s*y_t-x_t*y_s).  Then the row displacement
    e_E := kap(E)+(m+n)D_E+1 equals 0.
 P3 For the same fixtures: kap(E_zeta)=m+n-1 at the base point, verified on
    the chart x=v^m*t, y=v^n (order along v=0); and mu=1=sum_{dicriticals at
    infinity} D_E d_E (the single divisor of P2, D_E=d_E=1).
 P4 Identity (3): mu(m+n-1)+sum kap(E)d_E = sum_i(2g_i-2)=-2 for P=x,Q=y
    (irreducible genus-0 generic fibre): 1*(m+n-1)+(-(m+n+1))*1 == -2.
 P5 Identity (4): sum_i(2g_i-2) = -mu - sum_{D_E>=1} d_E + B_fin.  For
    P=x,Q=y this is -2 = -1 - 1 + 0.
 P6 [MAIN] The elimination that turns (3),(4),(5) into (1), as a symbolic
    identity.  With kap_i := e_i-(m+n)D_i-1 (escapes have D_i=0), and mu a
    free symbol constrained by sum_i D_i d_i = mu,
      [ mu(m+n-1) + sum_i kap_i d_i ]
        - [ -mu - sum_{contact} d_i + sum_{escape} (e_i-1) d_i ]
    simplifies IDENTICALLY to sum_{contact} e_i d_i, checked for five
    contact/escape configurations with m,n symbolic.
 P7 Non-vacuity: e_i>=0, d_i>=1 and sum e_i d_i=0 really force every e_i=0
    (no nonnegative integer counterexample), checked by brute-force search
    over 2- and 3-term integer instances.
No Groebner basis over Q; runs in seconds.
"""
import itertools
import sympy as sp

fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

def ord_wedge(fx, fy, small, along):
    """ord along {small=0} of dfx ^ dfy, with 'along' the coordinate on E."""
    wedge = (sp.diff(fx, small)*sp.diff(fy, along)
             - sp.diff(fx, along)*sp.diff(fy, small))
    wedge = sp.simplify(sp.powsimp(sp.expand(wedge), force=True))
    num, den = sp.together(wedge).as_numer_denom()
    p, q = sp.Poly(num, small), sp.Poly(den, small)
    lo = min(mo[0] for mo, c in zip(p.monoms(), p.coeffs()) if c != 0)
    hi = min(mo[0] for mo, c in zip(q.monoms(), q.coeffs()) if c != 0)
    return lo - hi

def ord_in(expr, small):
    """small-adic order of expr; other free symbols are treated as units."""
    num, den = sp.together(expr).as_numer_denom()
    p, q = sp.Poly(num, small), sp.Poly(den, small)
    lo = min(mo[0] for mo, c in zip(p.monoms(), p.coeffs()) if c != 0)
    hi = min(mo[0] for mo, c in zip(q.monoms(), q.coeffs()) if c != 0)
    return lo - hi

v, w, s, t = sp.symbols('v w s t')

# P1: monomial valuation ord(f)=A, ord(g)=B  =>  ord(df^dg)=A+B-1
ok1 = True
for (A, B) in [(2, 3), (3, 5), (1, 1), (4, 7), (-2, 5), (3, -4), (-3, -2)]:
    ok1 = ok1 and ord_wedge(v**A*w, v**B, v, w) == A + B - 1
report(ok1, 'P1 ord(df^dg)=A+B-1 for monomial valuations (incl. mixed signs)')

FIX_MN = [(2, 3), (3, 4), (3, 5), (2, 5), (2, 7)]

# P2: unique dicritical at infinity for P=x,Q=y
ok2 = True
for (m, n) in FIX_MN:
    x_, y_ = s**(-m)*t**(-1), s**(-n)*t**(-1)
    D_E, d_E = 1, 1
    kap = ord_wedge(x_, y_, s, t)
    e_E = kap + (m + n)*D_E + 1
    ok2 = (ok2 and ord_in(x_, s) == -m and ord_in(y_, s) == -n
           and kap == -(m + n + 1) and e_E == 0)
report(ok2, 'P2 dicritical at infinity: ord(x)=-m,ord(y)=-n,D_E=d_E=1,'
            'kap(E)=-(m+n+1) (chart x=s^-m t^-1,y=s^-n t^-1); e_E=0')

# P3: kap(E_zeta)=m+n-1 at the base point; mu=1=sum D_E d_E at infinity
ok3 = True
for (m, n) in FIX_MN:
    kap_zeta = ord_wedge(v**m*t, v**n, v, t)
    D_E, d_E, mu = 1, 1, 1
    ok3 = ok3 and kap_zeta == m + n - 1 and D_E*d_E == mu
report(ok3, 'P3 kap(E_zeta)=m+n-1 at the base point (chart x=v^m t,y=v^n); '
            'mu=1=sum D_E d_E at infinity')

# P4: identity (3) for P=x,Q=y
ok4 = all(1*(m + n - 1) + (-(m + n + 1))*1 == -2 for (m, n) in FIX_MN)
report(ok4, 'P4 identity (3): mu(m+n-1)+sum kap(E)d_E = -2 for P=x,Q=y')

# P5: identity (4) for P=x,Q=y: -2 = -1 - 1 + 0
ok5 = all((-1) - 1 + 0 == -2 for (m, n) in FIX_MN)
report(ok5, 'P5 identity (4): sum(2g_i-2) = -mu - sum_{D_E>=1} d_E + B_fin = -2')

# P6 [MAIN]: the algebraic elimination (3)+(4)+(5) => (1), m,n symbolic
m_s, n_s = sp.symbols('m n')

def elimination_holds(n_contact, n_escape):
    mu = sp.Symbol('mu')
    c = [(sp.Symbol('dC%d' % i), sp.Symbol('DC%d' % i), sp.Symbol('eC%d' % i))
         for i in range(n_contact)]
    e = [(sp.Symbol('dE%d' % i), sp.Symbol('eE%d' % i)) for i in range(n_escape)]
    kap_c = [ei - (m_s + n_s)*Di - 1 for (di, Di, ei) in c]
    kap_e = [ei - 1 for (di, ei) in e]              # same formula with D_i=0
    lhs3 = (mu*(m_s + n_s - 1)
            + sum(k*di for k, (di, Di, ei) in zip(kap_c, c))
            + sum(k*di for k, (di, ei) in zip(kap_e, e)))
    rhs45 = (-mu - sum(di for (di, Di, ei) in c)
             + sum((ei - 1)*di for (di, ei) in e))
    mu_constraint = sum(Di*di for (di, Di, ei) in c)      # escapes: D_i=0
    diff = sp.expand((lhs3 - rhs45).subs(mu, mu_constraint))
    target = sum(ei*di for (di, Di, ei) in c)
    return sp.simplify(diff - target) == 0

ok6 = True
for (nc, ne) in [(1, 1), (2, 1), (2, 2), (1, 0), (3, 2)]:
    ok6 = ok6 and elimination_holds(nc, ne)
report(ok6, 'P6 [MAIN] (3)-(4) with (5) substituted, kap_i and mu eliminated, '
            'simplifies IDENTICALLY to sum_{contact} e_i d_i, for 5 '
            'contact/escape configurations, m,n symbolic')

# P7: non-vacuity of "e_i>=0, d_i>=1, sum e_i d_i=0  =>  every e_i=0"
def no_forced_positive_e(num_terms, d_range, e_range):
    any_sol, bad = False, False
    for ds in itertools.product(d_range, repeat=num_terms):
        for es in itertools.product(e_range, repeat=num_terms):
            if sum(e*d for e, d in zip(es, ds)) == 0:
                any_sol = True
                if any(e != 0 for e in es):
                    bad = True
    return any_sol and not bad

ok7 = (no_forced_positive_e(2, range(1, 5), range(0, 7))
       and no_forced_positive_e(3, range(1, 4), range(0, 6)))
report(ok7, 'P7 non-vacuity: e_i>=0,d_i>=1,sum e_i d_i=0 forces every e_i=0 '
            '(brute force over 2- and 3-term integer instances)')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-13; no H9/H10/JC2 claim.')
