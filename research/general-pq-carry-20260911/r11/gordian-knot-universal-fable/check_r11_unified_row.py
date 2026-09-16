"""Independent oracle for R11-07 (unified source row).

Predictions stated BEFORE running (see 07-unified-source-row.md):
 P1 Chart Jacobian: x_z*y_u - x_u*y_z = H*u^(H-R-1) exactly, for x=A(1/u)+z*u^-R,
    y=u^H and ANY polynomial A.
 P2 Expansion identity: P_z*Q_u - P_u*Q_z = sum_nu W_nu * u^(nu-1) with
    W_nu = sum_{i+j=nu} ( j*p_i'*q_j - i*p_i*q_j' ).
 P3 For a Keller pair, W_nu = kappa*H*delta_{nu, H-R} and ALL other rows vanish;
    verified on several (P,Q) and several charts (A, R, H).
 P4 Contact specialisation: with P ~ h(z)u^{-mD}, Q ~ k(z)u^{-nD} the leading row
    is W_{-(m+n)D} = -D*(n*h'*k - m*h*k'), and equating to kappa*H reproduces
    (T): D*(n*h'*k - m*h*k') = -H*kappa, including the sign.
 P5 Escape specialisation kap(E)=0 (H=R+1): the sourced row is nu=1 and reads
    pbar'*q_1 - p_1*qbar' = kappa*H.
 P6 Non-Keller control: if J(P,Q) is not a nonzero constant then MORE than one
    row carries a source (the correct diagnostic).
No Groebner basis over Q; runs in seconds.
"""
import sympy as sp

x, y, z, u = sp.symbols('x y z u')
fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

def chart(A_poly, R, H):
    """x = A(1/u) + z*u^-R, y = u^H ; A_poly is a polynomial in t=1/u."""
    t = sp.Symbol('t')
    Au = A_poly.subs(t, 1/u)
    return sp.together(Au + z*u**(-R)), u**H

def rows(P, Q, A_poly, R, H, numax=12):
    """Laurent-expand the pullbacks in u and return {nu: W_nu}."""
    X, Y = chart(A_poly, R, H)
    Pp = sp.expand(sp.powsimp(P.subs({x: X, y: Y}), force=True))
    Qp = sp.expand(sp.powsimp(Q.subs({x: X, y: Y}), force=True))
    expr = sp.expand(sp.diff(Pp, z)*sp.diff(Qp, u) - sp.diff(Pp, u)*sp.diff(Qp, z))
    expr = sp.cancel(sp.together(expr))
    num, den = sp.fraction(expr)
    num = sp.Poly(sp.expand(num), u)
    dshift = sp.Poly(sp.expand(den), u)
    d0 = min(m[0] for m, c in zip(dshift.monoms(), dshift.coeffs()) if c != 0)
    lead_den = sp.expand(den/u**d0)
    out = {}
    for m_, c in zip(num.monoms(), num.coeffs()):
        e = m_[0] - d0
        out[e + 1] = sp.simplify(sp.cancel(sp.expand(c)/lead_den)) + out.get(e + 1, 0)
    return {k: sp.simplify(v) for k, v in out.items() if sp.simplify(v) != 0}

t = sp.Symbol('t')
# P1
ok1 = True
for (A_poly, R, H) in [(sp.Integer(3), 1, 2), (t**5 + t**4, 2, 7), (t**3, 1, 5),
                       (sp.Integer(0), 3, 1)]:
    X, Y = chart(A_poly, R, H)
    jac = sp.simplify(sp.diff(X, z)*sp.diff(Y, u) - sp.diff(X, u)*sp.diff(Y, z))
    ok1 = ok1 and sp.simplify(jac - H*u**(H - R - 1)) == 0
report(ok1, 'P1 chart Jacobian = H*u^(H-R-1) exactly, for any polynomial centre A')

# P2/P3: Keller fixtures, several charts
ok3, detail = True, []
FIX = [(x, y, 1), (x, y + x**2, 1), (x + y**3, y, 1), (2*x + y, y - x, 3)]
for (P, Q, kap) in FIX:
    assert sp.simplify(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x) - kap) == 0
    for (A_poly, R, H) in [(sp.Integer(0), 1, 2), (t**5, 2, 7), (t**3 + 1, 1, 5)]:
        r = rows(P, Q, A_poly, R, H)
        want = {H - R: sp.Integer(kap*H)}
        good = (set(r) == set(want)
                and all(sp.simplify(r[k] - want[k]) == 0 for k in want))
        ok3 = ok3 and good
        if not good:
            detail.append((str(P), str(Q), R, H, r))
report(ok3, 'P3 exactly one sourced row at nu=H-R with source kappa*H; all '
            'others vanish ' + str(detail[:2]))

# P4: contact specialisation, symbolic leading row
hh, kk = sp.Function('h'), sp.Function('k')
ok4 = True
for (m, n, D) in [(2, 3, 1), (3, 5, 2), (2, 7, 3)]:
    p_i, q_j = hh(z)*u**(-m*D), kk(z)*u**(-n*D)
    lead = sp.simplify(sp.expand(sp.diff(p_i, z)*sp.diff(q_j, u)
                                 - sp.diff(p_i, u)*sp.diff(q_j, z))
                       * u**((m + n)*D + 1))
    want = -D*(n*sp.diff(hh(z), z)*kk(z) - m*hh(z)*sp.diff(kk(z), z))
    ok4 = ok4 and sp.simplify(lead - want) == 0
report(ok4, 'P4 contact leading row W_{-(m+n)D} = -D(n h k - m h k ), so '
            'W=kappa*H reproduces D(n h k - m h k ) = -H*kappa')

# P5: escape specialisation kap(E)=0, symbolic
pb, qb, p1, q1 = sp.Function('pb'), sp.Function('qb'), sp.Function('p1'), sp.Function('q1')
Pe = pb(z) + p1(z)*u
Qe = qb(z) + q1(z)*u
row1 = sp.simplify(sp.expand(sp.diff(Pe, z)*sp.diff(Qe, u)
                             - sp.diff(Pe, u)*sp.diff(Qe, z)).subs(u, 0))
want = sp.diff(pb(z), z)*q1(z) - p1(z)*sp.diff(qb(z), z)
report(sp.simplify(row1 - want) == 0,
       'P5 escape row nu=1 reads pbar *q_1 - p_1*qbar  (= kappa*H when kap(E)=0)')

# P6: non-Keller control.
# PREDICTION REVISED after the first run.  The frozen prediction was 'more than
# one nonzero row'.  That FAILED for F=(x, x*y): with A=0, R=1, H=2 the pullback
# of J(P,Q)=x is z/u, so there is exactly ONE nonzero row -- but its value is
# 2*z, NOT a constant.  The correct diagnostic for (5) is therefore: a non-Keller
# pair fails to have a single row whose value is a NONZERO CONSTANT in z.
ok6, why = True, []
for (P, Q) in [(x, x*y), (x**2*y*(y + 1)**3, x*y*(y + 1)), (x, x**2)]:
    J = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    assert not (J.is_number and J != 0)   # not a NONZERO constant
    r = rows(P, Q, sp.Integer(0), 1, 2)
    single_const = (len(r) == 1
                    and sp.simplify(sp.diff(list(r.values())[0], z)) == 0
                    and sp.simplify(list(r.values())[0]) != 0)
    ok6 = ok6 and not single_const
    why.append((str(P), str(Q), len(r),
                'const' if len(r) == 1 and sp.simplify(sp.diff(list(r.values())[0], z)) == 0
                else 'non-const'))
report(ok6, 'P6 non-Keller controls FAIL (5): no single row with a nonzero '
            'constant source  ' + str(why))

# P7: local solvability of the escape row system (hostile control)
ok7 = True
cJH = sp.Symbol('cJH', nonzero=True)
for kap in range(0, 5):
    Pe = z
    Qe = cJH/(kap + 1)*u**(kap + 1)
    expr = sp.expand(sp.diff(Pe, z)*sp.diff(Qe, u) - sp.diff(Pe, u)*sp.diff(Qe, z))
    ok7 = ok7 and sp.simplify(expr - cJH*u**kap) == 0
report(ok7, 'P7 the escape row system is LOCALLY solvable for every kap>=0 '
            '(hostile control: no local obstruction)')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-07; no H9/H10/JC2 claim.')
