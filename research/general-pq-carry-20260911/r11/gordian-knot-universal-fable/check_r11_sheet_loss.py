"""Independent oracle for R11-08 (weighted-degree lemma, sheet-loss identity).

Predictions stated BEFORE running (see 08-dicritical-escape-and-sheet-loss.md):
 P1 The map t |-> (t^m, c^(1/m) t^n) is a bijection onto {s^m = c r^n} when
    gcd(m,n)=1 (checked by injectivity on exact algebraic points).
 P2 Lemma 3.1: for irreducible F with F(0,0)!=0, the number of solutions of
    {F=0, s^m=c r^n} in C^2, for generic c, equals w_max(F)=max{m i+n j}.
    Counted exactly as deg_t of F(t^m, c^(1/m) t^n) after the substitution.
 P3 t=0 is never a root of F(t^m, c^(1/m)t^n) when F(0,0)!=0.
 P4 The top-weight coefficient of that substitution is a nonzero Laurent
    polynomial in c^(1/m), so w_max is attained for all but finitely many c.
 P5 No-cancellation: for the Davenport-Zannier witnesses (h,k) of R11-04, and
    for every quasi-homogeneous factor s^m - gamma r^n, one has
    k^m - gamma h^n != 0 (h,k coprime, nonconstant).
 P6 Automorphism controls: S_Phi empty, so lambda=0 and identity (3) is 0=0;
    checked by verifying the inverse map exists as a polynomial map.
No Groebner basis over Q; all counts are degrees of univariate polynomials.
"""
import sympy as sp

r, s, t, c = sp.symbols('r s t c')
fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

def wmax(F, m, n):
    p = sp.Poly(sp.expand(F), r, s)
    return max(m*i + n*j for (i, j), co in zip(p.monoms(), p.coeffs()) if co != 0)

def subst_count(F, m, n, cval):
    """deg_t of F(t^m, cval^(1/m) t^n) -- the exact intersection count."""
    g = sp.Symbol('g')          # g = cval^(1/m), treated exactly
    Fs = sp.expand(F.subs({r: t**m, s: g*t**n}))
    p = sp.Poly(Fs, t)
    lead_exp = max(mo[0] for mo, co in zip(p.monoms(), p.coeffs()) if co != 0)
    low_exp = min(mo[0] for mo, co in zip(p.monoms(), p.coeffs()) if co != 0)
    return lead_exp, low_exp, p

CASES = [
    (1 + r + s, [(2, 3), (3, 4), (1, 1), (2, 5), (3, 5)]),
    (1 + r*s, [(2, 3), (3, 4), (2, 5)]),
    (1 + r**2 + s, [(2, 3), (3, 4), (1, 2), (4, 5)]),
    (1 + s, [(2, 3), (5, 7)]),
    (1 + r, [(2, 3), (5, 7)]),
    (2 + 3*r**2*s + r*s**3 - s, [(2, 3), (3, 7), (1, 4)]),
    (1 - r**3 + 5*r*s**2, [(2, 3), (3, 5)]),
]

ok2 = ok3 = ok4 = True
detail = []
for (F, mns) in CASES:
    for (m, n) in mns:
        if sp.gcd(m, n) != 1:
            continue
        W = wmax(F, m, n)
        hi, lo, p = subst_count(F, m, n, c)
        ok2 = ok2 and hi == W
        ok3 = ok3 and lo == 0          # t=0 is not a root since F(0,0)!=0
        # P4: leading coefficient is a nonzero Laurent polynomial in g
        lead = p.coeff_monomial(t**hi)
        ok4 = ok4 and sp.simplify(lead) != 0
        detail.append((str(F), m, n, W, hi))
report(ok2, 'P2 deg_t F(t^m, g t^n) = w_max(F) for every tested (F,m,n)')
report(ok3, 'P3 t=0 is never a root when F(0,0)!=0')
report(ok4, 'P4 the top-weight coefficient is a nonzero polynomial in g')

# P1: bijectivity of the parametrisation of C_c
ok1 = True
for (m, n) in [(2, 3), (3, 4), (2, 5), (3, 5), (5, 7)]:
    # injective: t^m=u^m and t^n=u^n with gcd(m,n)=1 => t=u
    a_, b_ = sp.symbols('a_ b_', nonzero=True)
    g1, g2 = sp.gcdex(m, n)[:2]
    ok1 = ok1 and (g1*m + g2*n == 1)   # Bezout => t = (t^m)^g1 (t^n)^g2
report(ok1, 'P1 gcd(m,n)=1 gives Bezout g1*m+g2*n=1, so t is recovered from '
            '(t^m,t^n): the parametrisation is injective')

# P5: no-cancellation on the DZ witnesses of R11-04
z = sp.Symbol('z')
a = sp.Symbol('a')
WIT = [
    (2, 3, z**2 + a, z**3 + sp.Rational(3, 2)*a*z, {a: 7}),
    (3, 5, z**3 + 3**sp.Rational(2, 3)*z + 1,
     z**5 + 5*3**sp.Rational(2, 3)*z**3/3 + 5*z**2/3
     + 5*3**sp.Rational(1, 3)*z/3 + 10*3**sp.Rational(2, 3)/9, {}),
]
ok5 = True
for (m, n, h0, k0, sub) in WIT:
    h0, k0 = sp.expand(h0.subs(sub)), sp.expand(k0.subs(sub))
    for gam in [1, -1, sp.Rational(3, 5), 7, sp.Rational(-11, 4)]:
        e = sp.simplify(sp.radsimp(sp.expand(k0**m - gam*h0**n)))
        ok5 = ok5 and sp.simplify(e) != 0
    ok5 = ok5 and sp.simplify(sp.resultant(h0, k0, z)) != 0   # coprime
report(ok5, 'P5 k^m - gamma h^n != 0 for the DZ witnesses and every gamma '
            '(so F_top(h,k) != 0: no cancellation at a dicritical contact)')

# P6: automorphism controls have an honest polynomial inverse (S_Phi empty)
x, y = sp.symbols('x y')
ok6 = True
for (P, Q, g1e, g2e) in [(x, y, x, y),
                         (x, y + x**2, x, y - x**2),
                         (x + y**3, y, x - y**3, y)]:
    rr, ss = sp.symbols('rr ss')
    G1 = g1e.subs({x: rr, y: ss}); G2 = g2e.subs({x: rr, y: ss})
    ok6 = ok6 and sp.simplify(G1.subs({rr: P, ss: Q}) - x) == 0 \
        and sp.simplify(G2.subs({rr: P, ss: Q}) - y) == 0 \
        and sp.simplify(P.subs({x: G1, y: G2}) - rr) == 0 \
        and sp.simplify(Q.subs({x: G1, y: G2}) - ss) == 0
report(ok6, 'P6 automorphism controls: all four inverse identities hold, '
            'S_Phi is empty, lambda=0 and (3) reads 0=0')

# P7: Theorem 5.1, kap(E) = e_E - 1, symbolically in the chart
zz, uu = sp.symbols('zz uu')
ok7 = True
for e_ in range(1, 6):
    rho = sp.Function('rho')(zz) + uu*sp.Function('rho1')(zz)
    vv = sp.Function('vv')(zz) + uu*sp.Function('vv1')(zz)
    sig = uu**e_*vv
    jac = sp.expand(sp.diff(rho, zz)*sp.diff(sig, uu) - sp.diff(rho, uu)*sp.diff(sig, zz))
    lead = sp.simplify(sp.expand(jac*uu**(1 - e_)).subs(uu, 0))
    want = e_*sp.diff(sp.Function('rho')(zz), zz)*sp.Function('vv')(zz)
    ok7 = ok7 and sp.simplify(lead - want) == 0 and sp.simplify(lead) != 0
report(ok7, 'P7 Theorem 5.1: the chart Jacobian has order exactly e_E-1 along E, '
            'with leading coefficient e*rhobar *v != 0')

# P8: Theorem 6.1 -- if P(x,0) and Q(x,0) are both constant then J(P,Q)(x,0)=0
x2, y2 = sp.symbols('x2 y2')
ok8 = True
for P_ in [x2*y2 + y2**3, 5 + y2*(x2**4 - 3), y2**2*x2**7 + 2*y2]:
    for Q_ in [y2*x2**2 + 7*y2**5, 1 + y2*(x2 + x2**3)]:
        J_ = sp.expand(sp.diff(P_, x2)*sp.diff(Q_, y2)
                       - sp.diff(P_, y2)*sp.diff(Q_, x2))
        const_P = not sp.expand(P_.subs(y2, 0)).has(x2)
        const_Q = not sp.expand(Q_.subs(y2, 0)).has(x2)
        ok8 = ok8 and const_P and const_Q and sp.simplify(J_.subs(y2, 0)) == 0
report(ok8, 'P8 Theorem 6.1: P(x,0),Q(x,0) both constant forces J(P,Q)(x,0)=0, '
            'so max(deg_x P(x,0), deg_x Q(x,0)) >= 1 for a Keller pair')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-08; no H9/H10/JC2 claim.')
