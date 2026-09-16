"""Independent oracle for R11-05 (canonical class at infinity; escape divisors).

Predictions stated BEFORE running (see 05-canonical-class-and-escape-divisor-exclusion.md):
 P1 For a monomial valuation with ord(f)=A, ord(g)=B in local coordinates (f,g),
    ord(df ^ dg) = A+B-1.  Checked on explicit monomial charts.
 P2 kap(E_zeta)=m+n-1 at a base point, via the chart (P,Q)=(v^m*s, v^n*s^?) —
    checked on the literal blow-up chart x=v^2*t, y=v^3*t^2 for (m,n)=(2,3) and
    on general weighted charts for other (m,n).
 P3 kap(E)=-((m+n)D+1) at a positive contact, via x=s^{-a}t^{-1}, y=s^{-b}t^{-1}
    style charts and via the (T)-chart directly.
 P4 Adjunction identity (6) for P=x,Q=y: mu(m+n-1)+kap(E_inf)*d = 2g-2 = -2,
    with mu=1, d=1, kap(E_inf)=-(m+n+1).
 P5 Theorem 2.1 step: if every monomial (i,j) of P and Q has alpha*i+beta*j>=0
    with alpha<0<=beta, then P(x,b0) and Q(x,b0) are constant, so
    J(P,Q)(x,b0)=0 -- impossible for a Keller pair.
 P6 Control F=(x,x*y): the monomial valuation ord(x)=1, ord(y)=-1 IS an escape
    divisor with alpha+beta-1=-1<0, and J=x is not a unit.
No Groebner basis over Q; runs in seconds.
"""
import sympy as sp

fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

v, s, t, z, u = sp.symbols('v s t z u')

def ord_wedge(fx, fy, a, b, small, along):
    """ord along {small=0} of dfx ^ dfy, with 'along' the coordinate on E."""
    w = sp.simplify(sp.diff(fx, small)*sp.diff(fy, along)
                    - sp.diff(fx, along)*sp.diff(fy, small))
    w = sp.simplify(sp.powsimp(sp.expand(w), force=True))
    p = sp.Poly(sp.together(w).as_numer_denom()[0], small)
    q = sp.Poly(sp.together(w).as_numer_denom()[1], small)
    lo = min(mo[0] for mo, c in zip(p.monoms(), p.coeffs()) if c != 0)
    hi = min(mo[0] for mo, c in zip(q.monoms(), q.coeffs()) if c != 0)
    return lo - hi

# P1: monomial valuation ord(f)=A, ord(g)=B  =>  ord(df^dg)=A+B-1
ok1 = True
for (A, B) in [(2, 3), (3, 5), (1, 1), (4, 7), (-2, 5), (3, -4)]:
    f, g = v**A*z, v**B          # z a unit-coordinate along E={v=0}
    ok1 = ok1 and ord_wedge(f, g, A, B, v, z) == A + B - 1
report(ok1, 'P1 ord(df^dg)=A+B-1 for monomial valuations (incl. mixed signs)')

# P2: kap(E_zeta)=m+n-1 -- literal (2,3) blow-up chart, then weighted charts
ok2 = (ord_wedge(v**2*t, v**3*t**2, 2, 3, v, t) == 2 + 3 - 1)
for (m, n) in [(2, 3), (3, 4), (3, 5), (2, 5), (4, 7)]:
    ok2 = ok2 and ord_wedge(v**m*t, v**n, m, n, v, t) == m + n - 1
report(ok2, 'P2 kap(E_zeta)=m+n-1 at a base point')

# P3: kap(E) at a positive contact, from the (T)-chart directly
ok3 = True
for (m, n, D, H) in [(2, 3, 1, 1), (2, 3, 2, 3), (3, 4, 1, 2), (3, 5, 2, 1)]:
    R = H + (m + n)*D
    A_ = sp.Symbol('a0')
    xx, yy = A_ + z*t**R, t**(-H)
    # ord along E = {u=0}, u = 1/t
    xu, yu = xx.subs(t, 1/u), yy.subs(t, 1/u)
    ok3 = ok3 and ord_wedge(xu, yu, 0, 0, u, z) == -((m + n)*D + 1)
    # and the 2,3 automorphism chart x=s^{-m}t^{-1}, y=s^{-n}t^{-1} with D=1
    ok3 = ok3 and ord_wedge(s**(-m)*t**(-1), s**(-n)*t**(-1), 0, 0, s, t) \
        == -(m + n + 1)
report(ok3, 'P3 kap(E)=-((m+n)D+1) at a positive contact; = -(m+n+1) when D=1')

# P4: adjunction identity for P=x,Q=y
ok4 = all(1*(m + n - 1) + (-(m + n + 1))*1 == -2 for (m, n) in
          [(2, 3), (3, 4), (3, 5), (2, 5), (4, 7)])
report(ok4, 'P4 adjunction identity mu(m+n-1)+kap*d = 2g-2 = -2 for P=x,Q=y')

# P5: the exclusion step (symbolic, over all supports in a box)
x, y = sp.symbols('x y')
ok5 = True
for (alpha, beta) in [(-1, 2), (-2, 3), (-1, 5), (-3, 4)]:
    assert alpha + beta - 1 >= 0 and alpha < 0 <= beta
    mons = [(i, j) for i in range(0, 6) for j in range(0, 6)
            if alpha*i + beta*j >= 0]
    cs = {}
    P = sum(sp.Symbol('p_%d_%d' % (i, j))*x**i*y**j for (i, j) in mons)
    Q = sum(sp.Symbol('q_%d_%d' % (i, j))*x**i*y**j for (i, j) in mons)
    ok5 = ok5 and sp.simplify(sp.expand(sp.diff(P, x).subs(y, 0))) == 0 \
        and sp.simplify(sp.expand(sp.diff(Q, x).subs(y, 0))) == 0
    Jac = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    ok5 = ok5 and sp.simplify(Jac.subs(y, 0)) == 0
report(ok5, 'P5 monomial support with alpha*i+beta*j>=0 forces J(P,Q)(x,0)=0')

# P6: the non-Keller control F=(x, x*y)
P6, Q6 = x, x*y
J6 = sp.expand(sp.diff(P6, x)*sp.diff(Q6, y) - sp.diff(P6, y)*sp.diff(Q6, x))
alpha, beta = 1, -1            # ord(x)=1, ord(y)=-1
ok6 = (sp.simplify(J6 - x) == 0 and not J6.is_number
       and alpha*1 + beta*0 >= 0        # ord(P)=1>=0
       and alpha*1 + beta*1 >= 0        # ord(Q)=0>=0
       and alpha + beta - 1 == -1)      # kap = -1 < 0
report(ok6, 'P6 control F=(x,xy): a monomial escape divisor exists exactly '
            'because J is not a unit (kap=-1<0)')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-05; no H9/H10/JC2 claim.')
