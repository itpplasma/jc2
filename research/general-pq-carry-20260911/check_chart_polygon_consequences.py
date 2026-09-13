#!/usr/bin/env python3
"""Exact checks for chart-polygon-consequences.md (controller note).

Part A: the (4,-1)-weight of an (x,y)-monomial is its total degree in the
cubic chart r=xy^3-cy, w=1/y, and the GGV face x^m(xy^4-lambda0)^(3m) has
chart leading form r^m(r-lambda0*w)^(3m).
Part B: the (32,48) near-Keller control of check_gcd16_corner_controls.py
(both GGV faces, m=2, n=3, lambda0=c=1) has chart polynomials of total
degrees 8, 12 with leading forms r^2(r-w)^6, r^3(r-w)^9, w-degrees 6 and 9,
top rows r^2 and -r^3, and row degrees deg_r F_j<=8-j, deg_r G_j<=12-j.
Part C: in the Laurent coordinates (r,X), X=xy^2, the weighted-top form
(wt r=1, wt X=2) of the control is (r^2-X)^6/r^4.
Part D: the second-highest determinant row forces G_(3n-1) proportional to
r^(n-m) F_(3m-1) when the top rows are alpha r^m, beta r^n.
Finite replay of exact identities; the universal statements are proved in
the note."""
import os, sys
import sympy as s

x, y, r, w, X, lam, c, al, be = s.symbols('x y r w X lambda0 c alpha beta')
checks = 0
def ok(cond, label):
    global checks
    if not cond:
        print('FAIL:', label); sys.exit(1)
    checks += 1

def chart(expr):
    return s.expand(expr.subs({x: w**2*(c+r*w), y: 1/w}, simultaneous=True))

def top_total(expr):
    """Top total-degree part of a Laurent polynomial in w with poly coefficients in r."""
    expr = s.expand(expr)
    terms = s.Add.make_args(expr)
    best = None; parts = {}
    for t in terms:
        coeff, mon = t.as_coeff_Mul()
        d = s.degree(mon.subs(w, s.Symbol('W')), r) if mon.has(r) else 0
        pw = s.Poly(t.subs(r, 1), w, 1/w) if False else None
        # exponents via as_powers_dict
        pd = t.as_powers_dict()
        er = pd.get(r, 0); ew = pd.get(w, 0)
        deg = er + ew
        parts.setdefault(deg, 0)
        parts[deg] += t
    top = max(parts)
    return top, s.expand(parts[top])

# ---------------- Part A ----------------
for a in range(0, 7):
    for b in range(0, 4*a+3):
        img = chart(x**a*y**b)
        deg, tp = top_total(img)
        ok(deg == 4*a-b, f'A: total degree of x^{a}y^{b} is 4a-b')
        ok(s.expand(tp - r**a*w**(3*a-b)) == 0, f'A: top part of x^{a}y^{b} is r^a w^(3a-b)')
for m in (1, 2, 3):
    face = x**m*(x*y**4-lam)**(3*m)
    deg, tp = top_total(chart(face))
    ok(deg == 4*m, 'A: face total degree 4m')
    ok(s.expand(tp - r**m*(r-lam*w)**(3*m)) == 0, 'A: face leading form r^m (r-lambda0 w)^(3m)')
print('PASS Part A: chart total degree = (4,-1)-weight; face leading forms')

# ---------------- Part B ----------------
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'check_gcd16_corner_controls.py')).read()
cut = src.index('G = s.expand(Qxy.subs')
prefix = src[:cut]
prefix = prefix + 'G = s.expand(Qxy.subs({x:w**2*(1+r*w), y:1/w}, simultaneous=True))\n'
ns = {}
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(prefix, 'gcd16_prefix', 'exec'), ns)
F, G, Pxy, Qxy = ns['F'], ns['G'], ns['Pxy'], ns['Qxy']
rr, ww, xx, yy = ns['r'], ns['w'], ns['x'], ns['y']
PF = s.Poly(F, rr, ww); PG = s.Poly(G, rr, ww)
ok(PF.total_degree() == 8 and PG.total_degree() == 12, 'B: total degrees 8 and 12')
def lead_form(P, d):
    return s.expand(sum(cf*rr**i*ww**j for (i, j), cf in P.terms() if i+j == d))
ok(s.expand(lead_form(PF, 8) - rr**2*(rr-ww)**6) == 0, 'B: leading form r^2 (r-w)^6')
ok(s.expand(lead_form(PG, 12) - rr**3*(rr-ww)**9) == 0, 'B: leading form r^3 (r-w)^9')
ok(s.degree(F, ww) == 6 and s.degree(G, ww) == 9, 'B: w-degrees 6 and 9 (=3m, 3n)')
ok(s.expand(s.Poly(F, ww).coeff_monomial(ww**6) - rr**2) == 0, 'B: top row F_6 = r^2')
ok(s.expand(s.Poly(G, ww).coeff_monomial(ww**9) + rr**3) == 0, 'B: top row G_9 = -r^3')
for j in range(1, 7):
    ok(s.degree(s.Poly(F, ww).coeff_monomial(ww**j), rr) <= 8-j, f'B: deg_r F_{j} <= 8-{j}')
for j in range(1, 10):
    ok(s.degree(s.Poly(G, ww).coeff_monomial(ww**j), rr) <= 12-j, f'B: deg_r G_{j} <= 12-{j}')
# descent weights: weight -4 part of F must be a multiple of (t+c)^2 with c=1
phi4 = sum(s.Poly(F, ww).coeff_monomial(ww**(i+4)).coeff(rr, i)*s.Symbol('t')**i for i in range(0, 3))
ok(s.rem(s.Poly(phi4, s.Symbol('t')), s.Poly((s.Symbol('t')+1)**2, s.Symbol('t'))).is_zero,
   'B: weight -4 slice divisible by (t+c)^2 (forces F_4(0), [r]F_5 from lambda0)')
print('PASS Part B: (32,48) control has the predicted chart polygon data')

# ---------------- Part C ----------------
PrX = s.expand(s.cancel(Pxy.subs({xx: X*(X-1)**2/r**2, yy: r/(X-1)}, simultaneous=True).subs({rr: r})))
parts = {}
for t in s.Add.make_args(PrX):
    pd = t.as_powers_dict(); dg = pd.get(r, 0) + 2*pd.get(X, 0)
    parts[dg] = parts.get(dg, 0) + t
ok(max(parts) == 8, 'C: (r,X) weighted degree 8')
ok(s.expand(parts[8] - s.expand((r**2-X)**6/r**4)) == 0, 'C: weighted top form (r^2-X)^6/r^4')
ok(min(pd.get(r, 0) for t in s.Add.make_args(PrX) for pd in [t.as_powers_dict()]) == -4,
   'C: r-pole order exactly p/2=4')
print('PASS Part C: Laurent (r,X) weighted structure of the control')

# ---------------- Part D ----------------
u0, u1, u2, v0, v1, v2 = s.symbols('u0 u1 u2 v0 v1 v2')
for (m, n) in ((2, 3), (2, 7), (3, 5)):
    Fm = al*r**m; Gn = be*r**n
    Fm1 = u0*r**(m-1)+u1*r**m+u2*r**(m+1); Gn1 = v0*r**(n-1)+v1*r**n+v2*r**(n+1)
    row = s.expand((3*n-1)*s.diff(Fm, r)*Gn1 - 3*m*Fm*s.diff(Gn1, r) + 3*n*s.diff(Fm1, r)*Gn - (3*m-1)*Fm1*s.diff(Gn, r))
    sol = {v0: be*n*u0/(al*m), v1: be*n*u1/(al*m), v2: be*n*u2/(al*m)}
    ok(s.expand(row.subs(sol)) == 0, f'D: row 3m+3n-2 vanishes iff G_(3n-1)=(n beta/(m alpha)) r^(n-m) F_(3m-1), (m,n)={(m,n)}')
    ok(len(s.solve(s.Poly(row, r).coeffs(), [v0, v1, v2], dict=True)) == 1, 'D: the proportional solution is unique')
print('PASS Part D: top-down row proportionality')
print(f'PASS: {checks} exact checks; no cusp exclusion asserted; JC2 remains OPEN.')
