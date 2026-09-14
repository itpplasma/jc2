#!/usr/bin/env python3
"""Exact checks for t4b-chart-polygon-14-15-sonnet-20260914.md.

Everything below is built from the CHART-MAP DEFINITION
    x = w**(beta-1)*(r*w+c),  y = 1/w
(equivalently r = x*y**beta - c*y, w = 1/y) and from the literal face
polynomials of ggv-corner-tables-beyond-table-two.md, not from this
note's closed-form claims; the closed forms are re-derived here as an
independent oracle.

Predictions (stated before running):
Part A: for beta in {3,4,5}, every monomial x^a y^b has chart image with
  top total-(r,w)-degree term r^a w^(beta*a-b), of total degree
  (beta+1)a-b.
Part B: the (1,4) face x^m(x y^5 - lam)^(4m) has chart leading form
  (r(r-lam w)^4)^m; the (1,5)-top face x^m(x y^6-lam)^(5m) has chart
  leading form (r(r-lam w)^5)^m; the (1,5)-lower face
  x^m(x y^3-lam)^(5m) [support (1+k,3k), 0<=k<=5] has ORDINARY (beta=5)
  chart leading form the single monomial r^(6m) w^(15m).
Part C: J_(x,y)(r,w) = -y**(beta-2) for beta in {3,4,5}.
Part D: the descent-ring generators g_k = x*y**(beta-k) + [-c*y**(1-k)]_>0
  match g_0=r, g_k=w**(k-1)*(r*w+c) (k=1..beta) under the chart map, for
  beta in {4,5}; the relation g_1**2 = g_0*g_2 + c*g_1 holds for
  beta in {3,4,5}.
Part E: [r^i] F_(h*+i) = (-lam)**(beta*m) * C(m,i) * c**(m-i),
  h*=(beta-1)*m, i=0..m, for beta in {3,4,5}, m in {1,2,3}, unchanged
  when two generic monomials of chart-weight 0 are added to the top face.
Part F: the free-parameter counts of the note's section 7, recomputed by
  direct (i,j)-lattice set arithmetic, match p*(p+1)/2-m (ordinary
  corners) and (p+1)*p/2 (the (1,5) lower corner) at (m,n)=(2,3).
Part G (added in the 14 September repair, Luna review item 2): for
  beta=5, m in {1,2,3}, the (3,-1) half-plane bound (3a-b<=3m, a<=6m) on
  the ORIGINAL exponents gives sup(5a-b) = 15m over the integer lattice
  {(a,b): 0<=a<=6m, b>=max(0,3a-3m)}, by direct enumeration (G1),
  matching section 5.1's algebra independently. Without that bound (only
  the weaker rectangle bound 6a-b<=21m, section 2), the monomial x^4 y^4
  (beta=5, a=4, b=4) is admissible (6*4-4=20<=21) but produces chart-image
  top term r^4 w^16 with w-exponent 16 > 15*1 -- reconstructed here from
  the chart-map definition, not from the note's formula (G2) -- while
  violating the half-plane bound itself (3*4-4=8 > 3).

No Groebner basis; no run over 60 s; no repository files imported.
"""
import sys
import sympy as s

x, y, r, w, c, lam = s.symbols('x y r w c lambda0')
checks = 0


def ok(cond, label):
    global checks
    if not cond:
        print('FAIL:', label)
        sys.exit(1)
    checks += 1


def chart_map(beta):
    return w**(beta - 1) * (r * w + c)


def chart(expr, beta):
    return s.expand(expr.subs({x: chart_map(beta), y: 1 / w}, simultaneous=True))


def top_total(expr):
    """Top total-(r,w)-degree part of a Laurent polynomial in r,w."""
    expr = s.expand(expr)
    parts = {}
    for term in s.Add.make_args(expr):
        pd = term.as_powers_dict()
        deg = pd.get(r, 0) + pd.get(w, 0)
        parts[deg] = parts.get(deg, 0) + term
    d = max(parts)
    return d, s.expand(parts[d])


def coeff_rw(expr, i, j):
    """Exact coefficient of r**i * w**j in a Laurent polynomial (symbolic-safe)."""
    total = 0
    for term in s.Add.make_args(s.expand(expr)):
        pd = term.as_powers_dict()
        if pd.get(r, 0) == i and pd.get(w, 0) == j:
            total += s.simplify(term / (r**i * w**j))
    return s.expand(total)


# ---------------- Part A: total degree = (beta+1,-1)-weight ----------------
for beta in (3, 4, 5):
    for a in range(0, 4):
        for b in range(0, 4 * beta + 3):
            img = chart(x**a * y**b, beta)
            d, top = top_total(img)
            ok(d == (beta + 1) * a - b, f'A: beta={beta} deg(x^{a}y^{b})=(beta+1)a-b')
            ok(s.expand(top - r**a * w**(beta * a - b)) == 0,
               f'A: beta={beta} top term of x^{a}y^{b} is r^a w^(beta a-b)')
print(f'PASS Part A: chart total degree = (beta+1,-1)-weight, beta in 3,4,5')

# ---------------- Part B: leading forms from the T2 face polynomials -------
for beta, other in ((4, 5), (5, 6)):
    for m in (1, 2, 3):
        face = s.expand(x**m * (x * y**(other) - lam)**(beta * m))
        d, top = top_total(chart(face, beta))
        H = r * (r - lam * w)**beta
        ok(d == (beta + 1) * m, f'B: beta={beta} face total degree (beta+1)m')
        ok(s.expand(top - s.expand(H**m)) == 0, f'B: beta={beta} m={m} leading form H^m')
print('PASS Part B (i): (1,4) and (1,5)-top single-root faces -> H^m, H=r(r-lam w)^beta')

beta = 5
for m in (1, 2):
    facelow = s.expand(x**m * (x * y**3 - lam)**(5 * m))
    d, top = top_total(chart(facelow, beta))
    ok(d == 21 * m, 'B: (1,5)-lower face total ordinary degree 21m')
    ok(s.expand(top - r**(6 * m) * w**(15 * m)) == 0,
       'B: (1,5)-lower face ordinary leading form is the monomial r^6m w^15m')
print('PASS Part B (ii): (1,5)-lower face -> pure monomial r^6m w^15m, degree 21m')

# ---------------- Part C: chart Jacobian weight -----------------------------
for beta in (3, 4, 5):
    rr = x * y**beta - c * y
    ww = 1 / y
    Jxy = s.simplify(s.diff(rr, x) * s.diff(ww, y) - s.diff(rr, y) * s.diff(ww, x))
    ok(s.simplify(Jxy - (-y**(beta - 2))) == 0, f'C: beta={beta} J_(x,y)(r,w) = -y^(beta-2)')
print('PASS Part C: J_(r,w)(F,G) = -kappa w^(beta-2), beta in 3,4,5')

# ---------------- Part D: descent-ring generators ---------------------------
for beta in (4, 5):
    for k in range(0, beta + 1):
        if k == 0:
            # [y^0 * B(y)]_{>0} = [-c*y]_{>0} = -c*y (exponent 1 > 0, kept)
            gk_orig = x * y**beta - c * y      # = r itself
            gk_pred_rw = r
        else:
            # [y^(-k) * B(y)]_{>0} = [-c*y^(1-k)]_{>0} = 0 for every k>=1
            # (exponent 1-k <= 0, never strictly positive)
            gk_orig = x * y**(beta - k)
            gk_pred_rw = w**(k - 1) * (r * w + c)
        img = s.expand(gk_orig.subs({x: chart_map(beta), y: 1 / w}, simultaneous=True))
        ok(s.expand(img - gk_pred_rw) == 0, f'D: beta={beta} k={k} generator matches (r,w) form')
        # every g_k must lie in C[x,y] trivially (already original-coordinate polynomial)
        ok(gk_orig.is_polynomial(x, y), f'D: beta={beta} k={k} generator is in C[x,y]')
    g0 = r
    g1 = r * w + c
    g2 = w * (r * w + c)
    ok(s.expand(g1**2 - (g0 * g2 + c * g1)) == 0, f'D: beta={beta} relation g1^2=g0 g2+c g1')
print('PASS Part D: descent-ring generators g_0..g_beta, beta=4,5, and the g1^2 relation')

# ---------------- Part E: forced antidiagonal, robust to perturbation ------
k1, k2 = s.symbols('k1 k2')
for beta in (3, 4, 5):
    for m in (1, 2, 3):
        P0 = s.expand(x**m * (x * y**(beta + 1) - lam)**(beta * m))
        extra = k1 * x**0 * y**0 + k2 * x**1 * y**(beta - 1)   # both at chart-weight 0 != h*
        P = P0 + extra
        Fc = chart(P, beta)
        hstar = (beta - 1) * m
        for i in range(0, m + 1):
            j = hstar + i
            got = coeff_rw(Fc, i, j)
            pred = s.expand((-lam)**(beta * m) * s.binomial(m, i) * c**(m - i))
            ok(s.expand(got - pred) == 0,
               f'E: beta={beta} m={m} [r^{i}]F_{j} forced value, robust to k1,k2 perturbation')
print('PASS Part E: forced antidiagonal [r^i]F_(h*+i), beta in 3,4,5, m in 1,2,3, robust check')

# ---------------- Part F: parameter counts by direct lattice arithmetic ----
def free_params(p, m, hstar, ordinary):
    all_pts = {(i, j) for i in range(0, p + 1) for j in range(0, p + 1 - i)}
    top = {(i, p - i) for i in range(0, p + 1)}
    fixed = set(top)
    if ordinary:
        anti = {(i, hstar + i) for i in range(0, m + 1)}
        fixed |= anti
    return len(all_pts) - len(fixed)

cases = [
    ('(1,4) F',  10, 2, 3 * 2, True,  53),
    ('(1,4) G',  15, 3, 3 * 3, True,  117),
    ('(1,5)top F', 12, 2, 4 * 2, True, 76),
    ('(1,5)top G', 18, 3, 4 * 3, True, 168),
    ('(1,5)low F', 42, 2, None, False, 903),
    ('(1,5)low G', 63, 3, None, False, 2016),
]
for name, p, mm, hstar, ordinary, expect in cases:
    fp = free_params(p, mm, hstar, ordinary)
    ok(fp == expect, f'F: {name} free-parameter count {fp} == {expect}')
    formula = (p * (p + 1) // 2 - mm) if ordinary else ((p + 1) * p // 2)
    ok(fp == formula, f'F: {name} matches closed formula')
print('PASS Part F: parameter counts at (m,n)=(2,3), all three corners')

# ---------------- Part G: half-plane bound (repair, Luna review item 2) ----
# G1: sup(5a-b) over the (3,-1) half-plane lattice equals 15m, by direct
# integer enumeration (independent of section 5.1's algebraic argument).
beta = 5
for m in (1, 2, 3):
    best = None
    for a in range(0, 6 * m + 1):
        bmin = max(0, 3 * a - 3 * m)
        j = 5 * a - bmin
        if best is None or j > best:
            best = j
    ok(best == 15 * m, f'G1: beta=5 m={m} sup(5a-b) under (3a-b<=3m,a<=6m) is 15m')
print('PASS Part G1: half-plane-bound supremum 15m, direct lattice enumeration, m=1,2,3')

# G2: without the half-plane bound, x^4 y^4 (beta=5) gives a w-row above
# 15m*1=15, reconstructed from the chart-map definition, and it violates
# the half-plane bound itself.
beta = 5
a_ex, b_ex = 4, 4
m_ex = 1
ok(6 * a_ex - b_ex <= 21 * m_ex, 'G2: x^4y^4 satisfies the rectangle bound 6a-b<=21m')
ok(3 * a_ex - b_ex > 3 * m_ex, 'G2: x^4y^4 VIOLATES the half-plane bound 3a-b<=3m')
img = chart(x**a_ex * y**b_ex, beta)
d, top = top_total(img)
ok(d == 20, 'G2: x^4y^4 chart image has total degree 20 (< corner weight 21)')
ok(s.expand(top - r**4 * w**16) == 0, 'G2: x^4y^4 chart image top term is r^4 w^16')
ok(16 > 15 * m_ex, 'G2: the resulting w-exponent 16 exceeds the naive bound 15m')
print('PASS Part G2: x^4 y^4 reproduces the reviewer w^16 counterexample from the chart map')

print(f'PASS: {checks} exact checks; no exclusion asserted; JC2 remains OPEN.')
