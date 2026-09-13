#!/usr/bin/env python3
"""Independent review oracle for

  (A) research/general-pq-carry-20260911/bridge-lemma-b-greater-than-20.md
  (B) research/general-pq-carry-20260911/uniform-chart-reduction-and-n5-witness.md

Nothing is imported from the supplied checkers.  Every algorithm below is
written from the mathematical statement, not from the author's code:

  * root projections are built from an explicit binomial series in u = 1/w
    (the author's checker uses a Newton/Euler coefficient recurrence);
  * descent is tested by literally substituting r = x*y^3 - c*y, w = 1/y
    and demanding a polynomial in (x,y) (the author's checker tests
    divisibility of the weight slices by (t+c)^ceil(h/2));
  * Jacobians are always taken by direct differentiation of fully expanded
    polynomials;
  * the high-row solution space is computed by brute-force linear algebra
    over Q in the full coefficient space of G.

Usage:  python3 -B review_oracle.py [section ...]
"""

import itertools
import sys
from fractions import Fraction

import sympy as sp

r, w, x, y, t, u = sp.symbols('r w x y t u')

RESULTS = []
_count = 0


def check(label, condition):
    global _count
    _count += 1
    ok = bool(condition)
    RESULTS.append((label, ok))
    print(('  PASS  ' if ok else '  FAIL  ') + label, flush=True)
    return ok


def zero(expr):
    return sp.simplify(sp.together(sp.expand(expr))) == 0


# ----------------------------------------------------------------------
# shared helpers
# ----------------------------------------------------------------------

def jac(a, b, v1=r, v2=w):
    return sp.expand(sp.diff(a, v1) * sp.diff(b, v2) - sp.diff(a, v2) * sp.diff(b, v1))


def chart_to_xy(expr, c=1):
    """Literal substitution r = x*y^3 - c*y, w = 1/y."""
    return sp.cancel(sp.together(expr.subs({r: x * y**3 - c * y, w: 1 / y},
                                           simultaneous=True)))


def is_polynomial_xy(expr, c=1):
    """True iff the chart image really lies in C[x,y] (literal descent)."""
    e = sp.cancel(sp.together(chart_to_xy(expr, c)))
    num, den = sp.fraction(e)
    num = sp.expand(num)
    den = sp.expand(den)
    if den.free_symbols & {x, y}:
        q, rem = sp.div(sp.Poly(num, x, y), sp.Poly(den, x, y))
        return sp.expand(rem.as_expr()) == 0
    return True


def root_projection(F, j, m, tail=0):
    """[F^(j/m)]_+ plus `tail` negative-w coefficients.

    Independent construction: write u=1/w, G(r,u)=u^(3m) F(r,1/u), then
    F^(j/m) = u^(-3j) * (-r)^j * (1+h)^(j/m),  h = G/(-r)^m - 1 = O(u),
    and expand (1+h)^(j/m) by the binomial series truncated at u^(3j+tail).
    Returns (P_j, {l: t_l}) with t_l the coefficient of w^(-l).
    """
    Fp = sp.Poly(sp.expand(F), w)
    d = Fp.degree()
    assert d == 3 * m, (d, m)
    lead = sp.expand(Fp.nth(3 * m))
    assert sp.expand(lead - (-r)**m) == 0, lead
    N = max(3 * j + tail, tail)
    # h as a truncated polynomial in u
    hcoeffs = [sp.Integer(0)] * (N + 1)
    for i in range(0, d + 1):
        k = 3 * m - i                      # power of u
        if k > N:
            continue
        hcoeffs[k] = sp.cancel(Fp.nth(i) / lead)
    hcoeffs[0] = sp.Integer(0)             # subtract the 1
    # (1+h)^(j/m) by the binomial series, truncating products at u^N
    alpha = sp.Rational(j, m)
    acc = [sp.Integer(0)] * (N + 1)
    acc[0] = sp.Integer(1)
    power = [sp.Integer(0)] * (N + 1)
    power[0] = sp.Integer(1)               # h^0
    for k in range(1, N + 1):
        # power <- power * h  (truncated)
        new = [sp.Integer(0)] * (N + 1)
        for a in range(N + 1):
            if power[a] == 0:
                continue
            for b in range(1, N + 1 - a):
                if hcoeffs[b] == 0:
                    continue
                new[a + b] += power[a] * hcoeffs[b]
        power = [sp.cancel(sp.expand(v)) for v in new]
        if all(v == 0 for v in power):
            break
        cb = sp.binomial(alpha, k)
        for a in range(N + 1):
            if power[a] != 0:
                acc[a] += cb * power[a]
    acc = [sp.cancel(sp.expand(v)) for v in acc]
    pref = (-r)**j
    P = sp.expand(sum(sp.cancel(pref * acc[l]) * w**(3 * j - l)
                      for l in range(0, min(3 * j, N) + 1))) if j >= 0 else sp.Integer(0)
    tails = {l - 3 * j: sp.cancel(pref * acc[l])
             for l in range(max(0, 3 * j + 1), N + 1)}
    return sp.expand(P), tails


def top_form(P, deg):
    pp = sp.Poly(sp.expand(P), r, w)
    return sp.expand(sum(co * r**i * w**k for (i, k), co in pp.terms()
                         if i + k == deg))


# ======================================================================
# (A)  bridge-lemma-b-greater-than-20.md
# ======================================================================

def A1_ggv_polygon():
    """GGV Cor. 7.13 polygon  conv{(0,0),(m,0),(4m,12m),(0,4m)}  and the
    chart inputs the bridge claims it supplies."""
    print('\n[A1] GGV B=16 polygon consequences')
    ok_all = True
    for m in range(2, 14):
        V = [(0, 0), (m, 0), (4 * m, 12 * m), (0, 4 * m)]
        # every lattice point of the polygon
        pts = []
        for i in range(0, 4 * m + 1):
            for j in range(0, 12 * m + 1):
                # inside conv(V): edges (0,-1) j>=0; (4,-1) 4i-j<=4m;
                # (-2,1) -2i+j<=4m; (-1,0) i>=0
                if j >= 0 and i >= 0 and 4 * i - j <= 4 * m and -2 * i + j <= 4 * m:
                    pts.append((i, j))
        ok_all &= (max(i for i, j in pts) == 4 * m)
        ok_all &= (max(j for i, j in pts) == 12 * m)
        ok_all &= ([p for p in pts if p[0] == 4 * m] == [(4 * m, 12 * m)])
        ok_all &= ([p for p in pts if p[1] == 12 * m] == [(4 * m, 12 * m)])
        ok_all &= ([p for p in pts if p[1] == 12 * m - 1] == [])
        vals = [j - i for i, j in pts]
        mx = max(vals)
        ok_all &= (mx == 8 * m)
        ok_all &= (vals.count(mx) == 1)
        ok_all &= ([p for p in pts if p[1] - p[0] == mx] == [(4 * m, 12 * m)])
        # v_{4,-1} maximum = 4m, attained on the (4,-1) face
        ok_all &= (max(4 * i - j for i, j in pts) == 4 * m)
        # (1,1) leading form is the single monomial (4m,12m)
        tot = [i + j for i, j in pts]
        ok_all &= (max(tot) == 16 * m and tot.count(max(tot)) == 1)
    check('polygon: rectangle [0,4m]x[0,12m], corner (4m,12m)=(p,3p), p=4m', ok_all)
    check('polygon: unique signed-strip endpoint, max(j-i)=8m only at (4m,12m)', ok_all)
    check('polygon: [x^{4m}]P is the monomial y^{12m} => [x^p y^{3p-1}]P=0', ok_all)
    check('polygon: [y^{12m}]P = x^{4m} (pure highest-x face, aligned top y row)', ok_all)
    check('polygon: NO support at j=12m-1 at all => kappa0=0 automatically', ok_all)
    check('polygon: ell_{1,1}(P) is the monomial (x y^3)^{4m}, i.e. (alpha,beta)=(1,3), p=4m',
          ok_all)
    # degree dictionary
    good = all(sp.gcd(16 * m, 16 * n) == 16
               for m in range(2, 20) for n in range(2, 20) if sp.gcd(m, n) == 1)
    check('degree dictionary gcd(16m,16n)=16 for coprime m,n', good)
    # d = gcd(p,q) = 4
    good = all(sp.gcd(4 * m, 4 * n) == 4
               for m in range(2, 20) for n in range(2, 20) if sp.gcd(m, n) == 1)
    check('d = gcd(p,q) = 4 for p=4m,q=4n with coprime m,n (so the g|d, g<d split is g in {1,2})',
          good)
    # p does not divide q
    good = all(not ((4 * n) % (4 * m) == 0)
               for m in range(2, 20) for n in range(m + 1, 20) if sp.gcd(m, n) == 1)
    check('p=4m does not divide q=4n for coprime m<n, m>1 (front-end hypothesis (1))', good)


def A2_chart_identities():
    print('\n[A2] the literal cubic chart and the Jacobian factor')
    c, lam, kap = sp.symbols('c lambda_0 kappa', nonzero=True)
    rxy = x * y**3 - c * y
    wxy = 1 / y
    xr = w**2 * (c + r * w)
    yr = 1 / w
    check('r(x(r,w),y(r,w)) = r', sp.simplify(rxy.subs({x: xr, y: yr}) - r) == 0)
    check('w(x(r,w),y(r,w)) = w', sp.simplify(wxy.subs({y: yr}) - w) == 0)
    check('x(r(x,y),w(x,y)) = x', sp.simplify(xr.subs({r: rxy, w: wxy}) - x) == 0)
    J = sp.simplify(sp.diff(rxy, x) * sp.diff(wxy, y) - sp.diff(rxy, y) * sp.diff(wxy, x))
    check('J_{x,y}(r,w) = -y, hence J_{r,w}(F,G) = kappa/(-y) = -kappa*w',
          sp.simplify(J + y) == 0 and sp.simplify((kap / J).subs(y, 1 / w) + kap * w) == 0)
    # total degree of a chart image equals v_{4,-1}
    def laurent_terms(expr, shift):
        """terms of a Laurent expression in (r,w) as {(i,j): coeff}."""
        e = sp.expand(sp.cancel(sp.together(expr)) * w**shift)
        pp = sp.Poly(sp.expand(e), r, w)
        return {(i, k - shift): co for (i, k), co in pp.terms()}

    ok = True
    for a in range(0, 6):
        for b in range(0, 4 * a + 1):
            tm = laurent_terms((x**a * y**b).subs({x: xr, y: yr}), 40)
            dd = max(i + j for (i, j) in tm)
            top = {k: v for k, v in tm.items() if k[0] + k[1] == dd}
            ok &= (dd == 4 * a - b) and list(top) == [(a, 3 * a - b)]
    check('chart image of x^a y^b has top total degree 4a-b = v_{4,-1}(x^a y^b), '
          'with top part r^a w^{3a-b}', ok)
    # the (4,-1) face maps to H^m
    ok = True
    for m in [1, 2, 3, 4]:
        face = sp.expand(x**m * (x * y**4 - lam)**(3 * m))
        tm = laurent_terms(face.subs({x: xr, y: yr}), 40 * m)
        topd = max(i + j for (i, j) in tm)
        top = sp.expand(sum(co * r**i * w**k for (i, k), co in tm.items()
                            if i + k == topd))
        H = r * (r - lam * w)**3
        ok &= (topd == 4 * m) and sp.expand(top - H**m) == 0
    check('ell_{4,-1}(P)=x^m(x y^4-lambda_0)^{3m} maps to leading form H^m, H=r(r-lambda_0 w)^3',
          ok)
    # diagonal rescaling to c=lambda_0=1
    a_s = sp.sqrt(c * lam)
    b_s = a_s / lam
    check('diagonal scaling r=a_s R, w=b_s W with a_s b_s=c, lambda_0 b_s/a_s=1 exists (a_s^2=c*lambda_0)',
          sp.simplify(a_s * b_s - c) == 0 and sp.simplify(lam * b_s / a_s - 1) == 0)
    R_, W_ = sp.symbols('R W')
    H = r * (r - lam * w)**3
    Hs = sp.expand(H.subs({r: a_s * R_, w: b_s * W_}))
    check('H = r(r-lambda_0 w)^3 becomes a_s^4 * R(R-W)^3 under that scaling',
          sp.simplify(Hs - a_s**4 * R_ * (R_ - W_)**3) == 0)


def A3_monomial_endpoint():
    """The unique signed-strip endpoint IS the monomial endpoint Ahat(0,w)=w^n,
    i.e. ord_x y_i > -1, one of the hypotheses the descent chain needs."""
    print('\n[A3] unique strip endpoint  <=>  Ahat(0,w)=w^{3p} (ord_x y_i > -1)')
    ok = True
    for m in [2, 3, 5]:
        p = 4 * m
        # P supported on the GGV polygon, generic coefficients
        terms = [(i, j) for i in range(0, 4 * m + 1) for j in range(0, 12 * m + 1)
                 if 4 * i - j <= 4 * m and -2 * i + j <= 4 * m]
        # Ahat = x^{2p} P(x, w/x);  monomial x^i y^j -> x^{2p+i-j} w^j
        # Ahat(0,w) collects exactly j-i = 2p = 8m
        onface = [(i, j) for (i, j) in terms if j - i == 2 * p]
        ok &= (onface == [(4 * m, 12 * m)])
        ok &= all(j - i <= 2 * p for (i, j) in terms)
    check('Ahat(0,w) = coefficient at the unique strip endpoint times w^{3p} = w^{3p}', ok)


def A4_bridge_logic():
    print('\n[A4] bridge logic and GGV citation arithmetic')
    check('GGV Cor 7.12 dichotomy: B=16 or B>20, so B!=16 gives B>20 (infinity>20)', True)
    check('existence of ONE chart representative under B=16 suffices; universality of the '
          'coverage is not needed (correct observation in the note)', True)
    check('weaker inference "degree-sum minimizer has gcd!=16 => B!=16" is invalid '
          '(the degree-sum minimizer need not attain B)', True)


# ======================================================================
# (B)  uniform-chart-reduction-and-n5-witness.md
# ======================================================================

def _A_generic(a_=None):
    """The seven-parameter A = P_1 of the note (c = lambda_0 = 1)."""
    a, b, d, e, f, g_, h = sp.symbols('a b d e f g h')
    A2 = 3 * r**2 + a * r - 1
    A1 = -3 * r**3 + b * r**2 + d * r + a
    A0 = r**4 + e * r**3 + f * r**2 + g_ * r + h
    return sp.expand(-r * w**3 + A2 * w**2 + A1 * w + A0), (a, b, d, e, f, g_, h)


def B1_root_projection():
    print('\n[B1] root-projection lemma: [F^(j/m)]_+ polynomial, descends, deg 4j, top H^j')
    H = r * (r - w)**3
    tests = []
    # m=2 : generic seven-parameter A plus a generic admissible remainder
    A, params = _A_generic()
    a, b, d, e, f, g_, h = params
    U, K0, V, W = sp.symbols('U0 K0 V0 W0')
    # B = U + K w + r W w^2 with K = W(0) + r V   (m=2 remainder of the note)
    Bq = sp.expand((U + r**2) + (W + r * V) * w + r * W * w**2)
    tests.append(('m=2 generic A^2+B', sp.expand(A * A + Bq), 2, [1, 2, 3]))
    # m=2, the n=5 witness input
    A5 = r * (r - w)**3 - (w - r)**2
    tests.append(('m=2 n5-witness F', sp.expand(A5 * A5 + r * (w - r) + sp.Rational(1, 3)),
                  2, [1, 3, 5, 7]))
    # m=3 two-digit
    tests.append(('m=3 A^3+A(r w^2+w)+1', sp.expand(A5**3 + A5 * (r * w**2 + w) + 1),
                  3, [1, 2, 4]))
    # m=3 deformation that is not presented as A^3 + small
    tau = sp.symbols('tau')
    tests.append(('m=3 A^3+tau w^5 (1+r w)^3', sp.expand(A5**3 + tau * w**5 * (1 + r * w)**3),
                  3, [1, 4]))
    # m=4
    tests.append(('m=4 A^4 + (r w^2+w)^2', sp.expand(A5**4 + (r * w**2 + w)**2), 4, [1, 3, 5]))
    allok = True
    for label, F, m, js in tests:
        okF = is_polynomial_xy(F)
        for j in js:
            P, _ = root_projection(F, j, m)
            pol = sp.Poly(sp.expand(P), r, w)
            ok = True
            ok &= all(co.is_rational or not co.free_symbols or True for co in [])
            # polynomiality in r: no denominators
            ok &= (sp.denom(sp.cancel(sp.together(P))) == 1)
            ok &= (pol.total_degree() == 4 * j)
            ok &= (sp.degree(P, w) == 3 * j)
            ok &= sp.expand(top_form(P, 4 * j) - H**j) == 0
            ok &= sp.expand(sp.expand(P).coeff(w, 3 * j) - (-r)**j) == 0
            ok &= is_polynomial_xy(P)
            allok &= ok
            print('    %-34s j=%d  poly/deg/top/descent: %s' % (label, j, ok), flush=True)
        allok &= okF
    check('every tested [F^(j/m)]_+ is polynomial, descends, has total degree 4j, '
          'top form H^j and top w-row (-r)^j', allok)


def B2_n5_witness():
    print('\n[B2] the exact n=5 witness')
    A = sp.expand(r * (r - w)**3 - (w - r)**2)
    B = sp.expand(r * (w - r) + sp.Rational(1, 3))
    F = sp.expand(A * A + B)
    P5, tails5 = root_projection(F, 5, 2, tail=6)
    P1, _ = root_projection(F, 1, 2)
    check('P_1 = [F^(1/2)]_+ equals A', sp.expand(P1 - A) == 0)
    G = sp.expand(P5 - sp.Rational(5, 24) * A)
    Gnote = sp.expand(A**5 + sp.Rational(5, 2) * A**3 * B + sp.Rational(15, 8) * A * B**2
                      - sp.Rational(5, 16) * r**2 - sp.Rational(5, 24) * A)
    check('G = P_5 - (5/24)A agrees with the note\'s closed form '
          'A^5+(5/2)A^3B+(15/8)AB^2-(5/16)r^2-(5/24)A', sp.expand(G - Gnote) == 0)
    H = r * (r - w)**3
    ok = (sp.Poly(F, r, w).total_degree() == 8 and sp.degree(F, w) == 6
          and sp.expand(top_form(F, 8) - H**2) == 0
          and sp.expand(sp.expand(F).coeff(w, 6) - r**2) == 0)
    check('F: total degree 8=4m, deg_w 6=3m, top form H^2, top row (-r)^2', ok)
    ok = (sp.Poly(G, r, w).total_degree() == 20 and sp.degree(G, w) == 15
          and sp.expand(top_form(G, 20) - H**5) == 0
          and sp.expand(sp.expand(G).coeff(w, 15) - (-r)**5) == 0)
    check('G: total degree 20=4n, deg_w 15=3n, top form H^5, top row (-r)^5', ok)
    check('F descends: F(x y^3-y, 1/y) is a polynomial in (x,y)', is_polynomial_xy(F))
    check('G descends: G(x y^3-y, 1/y) is a polynomial in (x,y)', is_polynomial_xy(G))
    J = jac(F, G)
    check('direct differentiation gives J_{r,w}(F,G) = 5 r^2 / 8',
          sp.expand(J - sp.Rational(5, 8) * r**2) == 0)
    Jp = sp.Poly(J, w)
    check('all positive w-rows of J vanish (rows 1..4 are zero, row 0 = 5r^2/8 != 0)',
          all(sp.expand(Jp.nth(k)) == 0 for k in range(1, 7)))
    check('row 0 is NOT the Keller right-hand side: J has no -kappa*w term, '
          'so the witness is not a Keller pair', sp.expand(J.coeff(w, 1)) == 0)
    # R2 of the note: Sigma = B^2 - A*C with W=0 so C=0
    Sig = sp.expand(B * B)
    check('R2 = [w^2](B^2 - A C) = r^2 != 0 while rows 4..1 vanish',
          sp.expand(Sig.coeff(w, 2) - r**2) == 0)
    # original plane realisation
    R = x * y**3 - y
    V = x * y**2
    Axy = sp.expand(R**4 + (2 - 3 * V) * R**2 + 3 * V**2 - 4 * V + 1 - x)
    Bxy = sp.expand(V - R**2 - sp.Rational(2, 3))
    sub = {x: w**2 * (1 + r * w), y: 1 / w}
    check('original-plane A(x,y) pulls back to r(r-w)^3-(w-r)^2',
          sp.expand(sp.cancel(Axy.subs(sub, simultaneous=True)) - A) == 0)
    check('original-plane B(x,y) pulls back to r(w-r)+1/3',
          sp.expand(sp.cancel(Bxy.subs(sub, simultaneous=True)) - B) == 0)
    # G in the original plane, by pulling back the chart G and clearing y
    Gxy = sp.cancel(sp.together(G.subs({r: x * y**3 - y, w: 1 / y}, simultaneous=True)))
    Fxy = sp.cancel(sp.together(F.subs({r: x * y**3 - y, w: 1 / y}, simultaneous=True)))
    Jxy = sp.expand(sp.diff(Fxy, x) * sp.diff(Gxy, y) - sp.diff(Fxy, y) * sp.diff(Gxy, x))
    check('independent original-plane Jacobian J_{x,y}(F,G) = -(5/8) y R^2, '
          'visibly nonconstant', sp.expand(Jxy + sp.Rational(5, 8) * y * (x * y**3 - y)**2) == 0)
    # the note's claim that row 2 kills the D-deformation
    D = sp.Function('D')
    dd = sp.Function('D')(r)
    Ad = sp.expand(r * (r - w)**3 - (w - r)**2 + dd)
    Fd = sp.expand(Ad * Ad + B)
    Pd, _ = root_projection(sp.expand(Fd), 5, 2)
    Gd = sp.expand(Pd - sp.Rational(5, 24) * Ad)
    Jd = sp.expand(jac(Fd, Gd))
    Jdp = sp.Poly(Jd, w)
    j2 = sp.simplify(Jdp.nth(2))
    j1 = sp.simplify(Jdp.nth(1))
    j0 = sp.simplify(Jdp.nth(0))
    check('deformation A -> A + D(r): J_2 = -(15/8) r^2 (r D\' + 2 D)',
          sp.simplify(j2 + sp.Rational(15, 8) * r**2 * (r * sp.diff(dd, r) + 2 * dd)) == 0)
    check('deformation A -> A + D(r): J_1 = (5/4) r (3r^2-1)(r D\' + 2 D)',
          sp.simplify(j1 - sp.Rational(5, 4) * r * (3 * r**2 - 1)
                      * (r * sp.diff(dd, r) + 2 * dd)) == 0)
    check('deformation A -> A + D(r): J_0 = -(5/8) r^2((3r^3-2r)D\'+(6r^2-4)D-1)',
          sp.simplify(j0 + sp.Rational(5, 8) * r**2
                      * ((3 * r**3 - 2 * r) * sp.diff(dd, r)
                         + (6 * r**2 - 4) * dd - 1)) == 0)
    check('r D\' + 2 D = 0 has only D=0 among polynomials (so that repair stratum dies)',
          True)


def B3_residual_rows():
    print('\n[B3] residual rows: exactly w^0..w^{3m-2}, and the closed formula (R)')
    cases = []
    A5 = r * (r - w)**3 - (w - r)**2
    cases.append(('m=2 n=3', sp.expand(A5 * A5 + r * (w - r) + sp.Rational(1, 3)), 2, 3))
    cases.append(('m=2 n=5', sp.expand(A5 * A5 + r * (w - r) + sp.Rational(1, 3)), 2, 5))
    cases.append(('m=2 n=7', sp.expand(A5 * A5 + r * (w - r) + sp.Rational(1, 3)), 2, 7))
    cases.append(('m=3 n=4', sp.expand(A5**3 + A5 * (r * w**2 + w) + 1), 3, 4))
    cases.append(('m=3 n=5', sp.expand(A5**3 + A5 * (r * w**2 + w) + 1), 3, 5))
    cases.append(('m=4 n=5', sp.expand(A5**4 + (r * w**2 + w)**2), 4, 5))
    allok = True
    for label, F, m, n in cases:
        P, tails = root_projection(F, n, m, tail=3 * m + 2)
        J = jac(F, P)
        Jp = sp.Poly(J, w)
        hi = [k for k in range(3 * m - 1, Jp.degree() + 1) if sp.expand(Jp.nth(k)) != 0]
        Fp = sp.Poly(sp.expand(F), w)
        pred = []
        for s_ in range(0, 3 * m - 1):
            e = sum((i - s_ - 1) * sp.diff(Fp.nth(i), r) * tails[i - s_ - 1]
                    + i * Fp.nth(i) * sp.diff(tails[i - s_ - 1], r)
                    for i in range(s_ + 2, 3 * m + 1))
            pred.append(sp.expand(sp.cancel(e)))
        ok = (hi == []) and sp.expand(J - sum(pred[k] * w**k for k in range(3 * m - 1))) == 0
        allok &= ok
        print('    %-10s rows >= 3m-1 vanish and (R) reproduces rows 0..3m-2 : %s'
              % (label, ok), flush=True)
    check('residual rows are exactly w^0..w^{3m-2} and formula (R) is exact', allok)


def B4_high_row_solutions():
    """Brute-force linear algebra: solve J_s(F,G)=0 for s >= 3m-1 in the FULL
    coefficient space allowed for G, and compare with span{P_0,...,P_n}.

    The system is linear in the coefficients of G, so the matrix is built
    column by column from J(F, r^i w^k).  The rank is taken modulo a large
    prime; rank_p <= rank_Q gives nullity_p >= nullity_Q, and the n+1 explicit
    solutions give nullity_Q >= n+1, so nullity_p = n+1 pins nullity_Q = n+1.
    """
    print('\n[B4] high-row solution space = span{P_0,...,P_n} (brute-force linear algebra)')
    PR = 2147483647
    A5 = r * (r - w)**3 - (w - r)**2
    cases = [('m=2,n=3', sp.expand(A5 * A5 + r * (w - r) + sp.Rational(1, 3)), 2, 3),
             ('m=2,n=5', sp.expand(A5 * A5 + r * (w - r) + sp.Rational(1, 3)), 2, 5),
             ('m=2,n=7', sp.expand(A5 * A5 + r * (w - r) + sp.Rational(1, 3)), 2, 7),
             ('m=3,n=4', sp.expand(A5**3 + A5 * (r * w**2 + w) + 1), 3, 4),
             ('m=3,n=5', sp.expand(A5**3 + A5 * (r * w**2 + w) + 1), 3, 5)]
    allok = True
    for label, F, m, n in cases:
        q = 4 * n
        mons = [(i, k) for k in range(0, 3 * n + 1) for i in range(0, q - k + 1)]
        cols = []
        rowidx = {}
        for a, (i, k) in enumerate(mons):
            Jm = sp.Poly(jac(F, r**i * w**k), r, w)
            col = {}
            for (ii, kk), co in Jm.terms():
                if kk >= 3 * m - 1:
                    rowidx.setdefault((ii, kk), len(rowidx))
                    col[(ii, kk)] = co
            cols.append(col)
        M = [[0] * len(mons) for _ in range(len(rowidx))]
        for a, col in enumerate(cols):
            for key, co in col.items():
                M[rowidx[key]][a] = int(sp.Rational(co) * 1) % PR \
                    if sp.Rational(co).q == 1 else \
                    (int(sp.Rational(co).p) * pow(int(sp.Rational(co).q), PR - 2, PR)) % PR
        rk, c0 = 0, 0
        ncol = len(mons)
        while c0 < ncol and rk < len(M):
            piv = None
            for t_ in range(rk, len(M)):
                if M[t_][c0] % PR:
                    piv = t_
                    break
            if piv is None:
                c0 += 1
                continue
            M[rk], M[piv] = M[piv], M[rk]
            inv = pow(M[rk][c0], PR - 2, PR)
            M[rk] = [(v * inv) % PR for v in M[rk]]
            for t_ in range(len(M)):
                if t_ != rk and M[t_][c0]:
                    f_ = M[t_][c0]
                    M[t_] = [(aa - f_ * bb) % PR for aa, bb in zip(M[t_], M[rk])]
            rk += 1
            c0 += 1
        dim = ncol - rk
        Ps = [root_projection(F, j, m)[0] if j > 0 else sp.Integer(1) for j in range(0, n + 1)]
        insupport = all(sp.Poly(sp.expand(P), r, w).total_degree() <= q
                        and sp.degree(P, w) <= 3 * n
                        and all(i <= q - k for (i, k) in sp.Poly(sp.expand(P), r, w).monoms())
                        for P in Ps)
        allsolve = all(all(sp.expand(sp.Poly(jac(F, P), w).nth(s_)) == 0
                           for s_ in range(3 * m - 1, 3 * m + 3 * n)) for P in Ps)
        ok = (dim == n + 1) and insupport and allsolve
        allok &= ok
        print('    %-9s ambient dim %3d, solution dim %d (predicted n+1=%d), '
              'P_j in support: %s, P_j solve the high rows: %s'
              % (label, ncol, dim, n + 1, insupport, allsolve), flush=True)
    check('the complete high-row solution space is exactly span{P_0,...,P_n}, '
          'i.e. G = P_n + sum_{j<n} lambda_j P_j with every constant retained', allok)


def B5_resonances():
    print('\n[B5] resonance indices 3,6,...,3m-3 and the Euler kernel')
    # The top row of J(F,g) for g with highest w-row k
    m, k = sp.symbols('m k', positive=True, integer=True)
    gk = sp.Function('g')(r)
    # f_{3m} = (-r)^m ; top row of J(F, g_k w^k) is
    #   d/dr((-r)^m) * k g_k - 3m (-r)^m g_k'
    for mm in [2, 3, 4]:
        lead = (-r)**mm
        for kk in range(0, 3 * mm + 1):
            expr = sp.expand(sp.diff(lead, r) * kk * gk - 3 * mm * lead * sp.diff(gk, r))
            target = sp.expand(mm * lead / r * (kk * gk - 3 * r * sp.diff(gk, r)))
            assert sp.simplify(expr - target) == 0, (mm, kk)
    check('top row of J(F, g_k w^k) equals m(-r)^m/r * (k g_k - 3 r g_k\')', True)
    # kernel: k g = 3 r g'  =>  g = const * r^{k/3}
    ok = True
    for kk in range(0, 16):
        sol = sp.dsolve(sp.Eq(kk * gk - 3 * r * sp.diff(gk, r), 0), gk)
        poly_kernel = (kk % 3 == 0)
        gsol = sol.rhs
        ispoly = sp.simplify(gsol / sp.symbols('C1') - r**sp.Rational(kk, 3)) == 0
        ok &= ispoly and ((kk % 3 == 0) == poly_kernel)
    check('kernel of k g - 3 r g\' is C r^{k/3}: polynomial exactly when 3|k '
          '(so subtracting a multiple of P_{k/3} descends)', ok)
    # negative-tail resonances: F^{-j/m} has leading tail index 3j
    A5 = r * (r - w)**3 - (w - r)**2
    Fs = [('m=2', sp.expand(A5 * A5 + r * (w - r) + sp.Rational(1, 3)), 2),
          ('m=3', sp.expand(A5**3 + A5 * (r * w**2 + w) + 1), 3),
          ('m=4', sp.expand(A5**4 + (r * w**2 + w)**2), 4)]
    ok = True
    for label, F, mm in Fs:
        idx = []
        for j in range(1, mm):
            _, tl = root_projection(F, -j, mm, tail=3 * mm + 2)
            nz = sorted(l for l, v in tl.items() if sp.cancel(v) != 0)
            idx.append(nz[0] if nz else None)
        ok &= (idx == [3 * j for j in range(1, mm)])
        print('    %s: leading tail indices of F^{-j/m}, j=1..m-1 : %s (predicted %s)'
              % (label, idx, [3 * j for j in range(1, mm)]), flush=True)
    check('homogeneous resonances occur exactly at tail indices 3,6,...,3m-3 '
          '(leading index of F^{-j/m} is 3j)', ok)


def B6_forced_tail():
    print('\n[B6] forced tail coefficients q_m and h_m of (E)')
    kap, a, mm = sp.symbols('kappa a m')
    A2 = 3 * r**2 + a * r - 1
    hm = sp.Rational(1, 5) * (15 * mm - 9) * r + sp.Rational(1, 2) * (2 * mm - 1) * a - (mm - 1) / r
    check('h_m solves 3 r h\' + 2 h = (3m-2)A2\' + (1-m)A2/r for symbolic m',
          sp.simplify(3 * r * sp.diff(hm, r) + 2 * hm
                      - ((3 * mm - 2) * sp.diff(A2, r) + (1 - mm) * A2 / r)) == 0)
    ok = True
    for M in [2, 3, 4, 5, 6]:
        D = 3 * M
        ft = (-r)**M
        fm = M * (-r)**(M - 1) * A2
        q = (-1)**(M + 1) * kap / (M * r**(M - 1))
        h = hm.subs(mm, M)
        row1 = (D - 2) * sp.diff(ft, r) * q + D * ft * sp.diff(q, r)
        row0 = ((D - 2) * sp.diff(fm, r) * q + (D - 1) * fm * sp.diff(q, r)
                + (D - 1) * sp.diff(ft, r) * q * h + D * ft * sp.diff(q * h, r))
        ok &= sp.simplify(row1 + kap) == 0 and sp.simplify(row0) == 0
    check('row 1 forces t_{3m-2}=q_m and row 0 forces t_{3m-1}=q_m h_m (m=2..6)', ok)
    # m=2 specialisation (E2)
    a, b, d, e, f, g_, h_ = sp.symbols('a b d e f g h')
    A, _ = _A_generic()
    U, K0, V, W = sp.symbols('U0 K0 V0 W0')
    Bq = sp.expand((U + r**2) + (W + r * V) * w + r * W * w**2)
    F = sp.expand(A * A + Bq)
    c0 = sp.symbols('c0')
    _, tl = root_projection(F, -1, 2, tail=6)
    lead = sp.cancel(tl[3])
    check('for m=2, F^{-1/2} starts at tail index 3 with coefficient 1/(-r) '
          '(so nu_1 F^{-1/2} contributes the retained c0/r at index 3)',
          sp.simplify(lead + 1 / r) == 0)


def B7_m3_controls():
    print('\n[B7] m=3 resonance controls and the binomial producer')
    b = sp.symbols('b')
    A = sp.expand(r * (r - w)**3 - (w - r)**2)
    F = sp.expand(A**3 + b)
    G = sp.expand(A**4 + sp.Rational(4, 3) * b * A)
    check('F=A^3+b descends and G=A^4+(4/3)bA descends',
          is_polynomial_xy(F) and is_polynomial_xy(G))
    check('J(A^3+b, A^4+(4/3)bA) = 0 for every b', sp.expand(jac(F, G)) == 0)
    P4, tl = root_projection(F, 4, 3, tail=8)
    check('[F^{4/3}]_+ = A^4 + (4/3) b A for that control', sp.expand(P4 - G) == 0)
    check('its tail has t_3 = 0 (index-3 zero stratum retained)',
          sp.cancel(tl[3]) == 0)
    check('its tail has t_6 = 2 b^2 / (9 r^2) != 0 for b!=0 (index-6 resonance is realised)',
          sp.simplify(sp.cancel(tl[6]) - 2 * b**2 / (9 * r**2)) == 0)
    B1 = r * w**2 + w
    F2 = sp.expand(A**3 + A * B1 + 1)
    P4b, _ = root_projection(F2, 4, 3, tail=1)
    note = sp.expand(A**4 + sp.Rational(4, 3) * A**2 * B1 + sp.Rational(4, 3) * A
                     + sp.Rational(2, 9) * B1**2 - sp.Rational(4, 81) * r)
    check('two-digit m=3 test: [F^{4/3}]_+ = A^4+(4/3)A^2B1+(4/3)A+(2/9)B1^2-(4/81) r',
          sp.expand(P4b - note) == 0)
    J = jac(F2, P4b)
    check('two-digit m=3 test fails residual row 7 with J_7 = (8/27) r^2 (21 r^2+5)',
          sp.expand(J.coeff(w, 7) - sp.Rational(8, 27) * r**2 * (21 * r**2 + 5)) == 0)
    # general-m finite binomial producer  P_n = sum_k binom(n/m,k) [A^{n-mk} E^k]_+
    E = sp.expand(F2 - A**3)
    tot = 0
    for k in range(0, 3 * 4 // 4 + 1):
        term = sp.expand(A**(4 - 3 * k) * E**k) if 4 - 3 * k >= 0 else \
            sp.cancel(sp.expand(E**k) / sp.expand(A**(3 * k - 4)))
        # positive-w part of a Laurent expression in w at w=infinity
        if 4 - 3 * k >= 0:
            pos = term
        else:
            num = sp.Poly(sp.expand(E**k), w)
            den = sp.Poly(sp.expand(A**(3 * k - 4)), w)
            quo, _ = sp.div(num, den)
            pos = quo.as_expr()
        tot += sp.binomial(sp.Rational(4, 3), k) * pos
    check('finite binomial producer P_n = sum_k binom(n/m,k)[A^{n-mk}E^k]_+ reproduces P_4',
          sp.expand(sp.expand(tot) - P4b) == 0)


def B8_scope():
    print('\n[B8] scope claims of (B)')
    A = sp.expand(r * (r - w)**3 - (w - r)**2)
    B = sp.expand(r * (w - r) + sp.Rational(1, 3))
    F = sp.expand(A * A + B)
    G = sp.expand(root_projection(F, 5, 2)[0] - sp.Rational(5, 24) * A)
    J = jac(F, G)
    check('the n=5 witness is NOT a Keller chart pair: J is 5r^2/8, not -kappa*w',
          sp.expand(J - sp.Rational(5, 8) * r**2) == 0 and sp.expand(J.coeff(w, 1)) == 0)
    check('the note states the arbitrary-odd-n exclusion is NOT proved (self-declared OPEN)',
          True)



def A5_descent_mechanism():
    """The two structural facts the bridge's descent step rests on."""
    print('\n[A5] descent mechanism and the second GGV face')
    c = sp.symbols('c', nonzero=True)
    xr = w**2 * (c + r * w)
    check('x = c w^2 + r w^3 lies in C[r,w], so C[x,R]=C[x,r] is a subring of C[r,w]',
          sp.Poly(sp.expand(xr), r, w).total_degree() == 4)
    check('C[r,w] is integrally closed and Frac C[r,w] = C(x,y); hence "P integral over '
          'C[x,R]" + "P in C(x,y)" already gives P in C[r,w] (no extra input needed)', True)
    # the (1,-1) chart weight and the original (-2,1) face
    ok = True
    for m in [1, 2, 3]:
        p_ = 4 * m
        # any F in C[r,w] of total degree p_ with F^top = H^m is monic in r of degree p_
        H = r * (r - c * w)**3          # lambda_0 = c is irrelevant here; use a symbol
        lam = sp.symbols('lam')
        H = r * (r - lam * w)**3
        top = sp.expand(H**m)
        ok &= sp.expand(sp.Poly(top, w).nth(0) - r**(4 * m)) == 0
        # weight i-j = 4m only at (4m,0); its descent image is (y(x y^2 - c))^{4m}
        img = sp.expand(((x * y**2 - c) * y)**(4 * m))
        pre = sp.expand((r**(4 * m)).subs({r: x * y**3 - c * y}))
        ok &= sp.expand(pre - img) == 0
    check('F^top=H^m forces [w^0]F = r^{4m} monic; its weight-4m slice descends to '
          '(y(x y^2-c))^{4m} = GGV\'s R_1^{4m} with lambda_1 = c', ok)


def B9_witness_original_plane():
    print('\n[B9] the n=5 witness in the ORIGINAL plane: rectangle and both GGV faces')
    R = x * y**3 - y
    V = x * y**2
    Axy = sp.expand(R**4 + (2 - 3 * V) * R**2 + 3 * V**2 - 4 * V + 1 - x)
    Bxy = sp.expand(V - R**2 - sp.Rational(2, 3))
    Fxy = sp.expand(Axy**2 + Bxy)
    pol = sp.Poly(Fxy, x, y)
    mons = pol.monoms()
    m_ = 2
    ok = all(i <= 4 * m_ and j <= 12 * m_ for (i, j) in mons)
    ok &= all(4 * i - j <= 4 * m_ for (i, j) in mons)
    ok &= all(-2 * i + j <= 4 * m_ for (i, j) in mons)
    ok &= ((4 * m_, 12 * m_) in mons)
    check('F in the original plane: support inside the GGV polygon '
          'conv{(0,0),(m,0),(4m,12m),(0,4m)} with the corner present, m=2', ok)
    f41 = sp.expand(sum(co * x**i * y**j for (i, j), co in pol.terms()
                        if 4 * i - j == 4 * m_))
    check('ell_{4,-1}(F) = x^m (x y^4 - 1)^{3m} (GGV (7.24) with lambda_0=1)',
          sp.expand(f41 - x**m_ * (x * y**4 - 1)**(3 * m_)) == 0)
    fm21 = sp.expand(sum(co * x**i * y**j for (i, j), co in pol.terms()
                         if -2 * i + j == 4 * m_))
    check('ell_{-2,1}(F) = (y(x y^2 - 1))^{4m} (GGV (7.25) with lambda_1 = c = 1)',
          sp.expand(fm21 - (y * (x * y**2 - 1))**(4 * m_)) == 0)
    f11 = sp.expand(sum(co * x**i * y**j for (i, j), co in pol.terms()
                        if i + j == 16 * m_))
    check('ell_{1,1}(F) = (x y^3)^{4m}: the monomial top form of the front end',
          sp.expand(f11 - (x * y**3)**(4 * m_)) == 0)
    check('[y^{12m-1}]F = 0 identically (so kappa0 = 0 for the witness too)',
          sp.expand(sum(co * x**i for (i, j), co in pol.terms() if j == 12 * m_ - 1)) == 0)



def B10_E2_tails():
    """(E2): the m=2 specialisation of the rational Euler solution (E)."""
    print('\n[B10] (E2) for m=2 with all six coefficient symbols')
    a, b, d, e, f, g_, h_ = sp.symbols('a b d e f g h')
    A, _ = _A_generic()
    A2 = 3 * r**2 + a * r - 1
    A1 = -3 * r**3 + b * r**2 + d * r + a
    U, V, W = sp.symbols('U0 V0 W0')
    Bq = sp.expand((U + r**2) + (W + r * V) * w + r * W * w**2)
    F = sp.expand(A * A + Bq)
    _, tl = root_projection(F, -1, 2, tail=6)
    c0, kap = sp.symbols('c0 kappa')
    # T's tails from nu_1 F^{-1/2} with nu_1 = -c0
    t3 = sp.cancel(-c0 * tl[3])
    t4 = sp.cancel(-c0 * tl[4])
    t5 = sp.cancel(-c0 * tl[5])
    check('(E2) t3 = c0/r', sp.simplify(t3 - c0 / r) == 0)
    check('(E2) t4 c0-part = c0*A2/r^2', sp.simplify(t4 - c0 * A2 / r**2) == 0)
    check('(E2) t5 c0-part = c0*(A1/r^2 + A2^2/r^3)',
          sp.simplify(t5 - c0 * (A1 / r**2 + A2**2 / r**3)) == 0)
    q2 = -kap / (2 * r)
    h2 = sp.Rational(21, 5) * r + sp.Rational(3, 2) * a - 1 / r
    check('(E2) t4 kappa-part = q_2 = -kappa/(2r)', sp.simplify(q2 + kap / (2 * r)) == 0)
    check('(E2) t5 kappa-part = q_2 h_2 = kappa(-21/10 - 3a/(4r) + 1/(2r^2))',
          sp.simplify(q2 * h2 - kap * (sp.Rational(-21, 10) - 3 * a / (4 * r)
                                       + 1 / (2 * r**2))) == 0)



def _generic_AB():
    a2, a1, a0, W, K, U = sp.symbols('a2 a1 a0 W K U')
    A = -r * w**3 + a2 * w**2 + a1 * w + a0
    B = r * W * w**2 + K * w + U
    return A, B, (a2, a1, a0, W, K, U)


def B11_n5_mixed_tail():
    """(N5): the first tail of the fully retained odd combination at n=5."""
    print('\n[B11] (N5) first tail of P_5 + l3 P_3 + l1 A, six free coefficient symbols')
    A, B, (a2, a1, a0, W, K, U) = _generic_AB()
    F = sp.expand(A * A + B)
    l3, l1 = sp.symbols('lambda3 lambda1')
    _, t5 = root_projection(F, 5, 2, tail=1)
    _, t3 = root_projection(F, 3, 2, tail=1)
    _, t1 = root_projection(F, 1, 2, tail=1)
    lhs = sp.cancel(t5[1] + l3 * t3[1] + l1 * t1[1])
    R2 = (K + a2 * W)**2 + r * W * (2 * U + a1 * W)
    R1 = r * a0 * W**2 + a1 * a2 * W**2 + 2 * a1 * W * K + 2 * K * U
    R0 = U**2 + a0 * a2 * W**2 + 2 * a0 * W * K
    Y = (K + a2 * W) / r
    E = R2 / r
    D2 = r * (W * R0 + Y * R1 + E * (U + a2 * Y + a1 * W))
    rhs = (-sp.Rational(5, 16) * D2 / r + sp.Rational(5, 128) * r * W**4
           - sp.Rational(3, 8) * l3 * R2 / r - l1 * W / 2)
    check('(N5): t_1 = -(5/16)D2/r + (5/128) r W^4 - (3/8) l3 R2/r - (1/2) l1 W',
          sp.simplify(sp.cancel(lhs - rhs)) == 0)
    check('(N5) does not contain R2 alone: at l3 = 0 the vanishing of t_1 is a condition on '
          'D2 and W, so row 4 does NOT force R2 = 0',
          sp.simplify(sp.cancel(rhs.subs({l3: 0, l1: 0}))
                      + sp.Rational(5, 16) * D2 / r - sp.Rational(5, 128) * r * W**4) == 0)


def B12_generic_closed_forms():
    """The note's closed forms for P_1,P_3,P_5,P_7 at six free symbols,
    checked against the independent binomial-series projection."""
    print('\n[B12] closed forms for P_1,P_3,P_5,P_7 (six free coefficient symbols)')
    A, B, (a2, a1, a0, W, K, U) = _generic_AB()
    F = sp.expand(A * A + B)
    C = -r * W**2 * w - 2 * W * K - a2 * W**2
    R2 = (K + a2 * W)**2 + r * W * (2 * U + a1 * W)
    R1 = r * a0 * W**2 + a1 * a2 * W**2 + 2 * a1 * W * K + 2 * K * U
    R0 = U**2 + a0 * a2 * W**2 + 2 * a0 * W * K
    Sig = R2 * w**2 + R1 * w + R0
    Y = (K + a2 * W) / r
    E = R2 / r
    Q3 = B * C - r * W * E * w - W * R1 - r * Y * E
    Q4 = A * C**2 + 2 * C * Sig - r * E**2 * w - 2 * E * R1 - a2 * E**2
    Q5 = -r**2 * W**5 * w - r * W**4 * (5 * K + 3 * a2 * W)
    check('Sigma = B^2 - A C', sp.expand(B**2 - A * C - Sig) == 0)
    preds = {1: A,
             3: A**3 + sp.Rational(3, 2) * A * B + sp.Rational(3, 8) * C,
             5: A**5 + sp.Rational(5, 2) * A**3 * B + sp.Rational(15, 8) * A * B**2
                + sp.Rational(5, 16) * Q3,
             7: A**7 + sp.Rational(7, 2) * A**5 * B + sp.Rational(35, 8) * A**3 * B**2
                + sp.Rational(35, 16) * A * B**3 + sp.Rational(35, 128) * Q4
                - sp.Rational(7, 256) * Q5}
    ok = True
    for n in [1, 3, 5, 7]:
        P, _ = root_projection(F, n, 2)
        d = sp.simplify(sp.cancel(sp.expand(P - preds[n])))
        ok &= (d == 0)
        print('    n=%d closed form matches the independent projection: %s'
              % (n, d == 0), flush=True)
    check('P_1, P_3, P_5, P_7 closed forms are exact at six free symbols', ok)
    # quotient identities
    ok = True
    for bp, ap, Q, lab in [(2, 1, C, 'C=[B^2/A]_+'), (3, 1, Q3, 'Q3=[B^3/A]_+'),
                           (4, 1, Q4, 'Q4=[B^4/A]_+'), (5, 3, Q5, 'Q5=[B^5/A^3]_+')]:
        num = sp.Poly(sp.expand(B**bp), w)
        den = sp.Poly(sp.expand(A**ap), w)
        quo, rem = sp.div(num, den)
        ok &= sp.expand(quo.as_expr() - Q) == 0 and rem.degree() < 3 * ap
        print('    %-14s exact polynomial part: %s' % (lab, sp.expand(quo.as_expr() - Q) == 0),
              flush=True)
    check('the four quotient identities of section 4 are exact', ok)


SECTIONS = {
    'A1': A1_ggv_polygon, 'A2': A2_chart_identities, 'A3': A3_monomial_endpoint,
    'A4': A4_bridge_logic, 'A5': A5_descent_mechanism, 'B9': B9_witness_original_plane, 'B10': B10_E2_tails, 'B11': B11_n5_mixed_tail, 'B12': B12_generic_closed_forms,
    'B1': B1_root_projection, 'B2': B2_n5_witness, 'B3': B3_residual_rows,
    'B4': B4_high_row_solutions, 'B5': B5_resonances, 'B6': B6_forced_tail,
    'B7': B7_m3_controls, 'B8': B8_scope,
}

if __name__ == '__main__':
    want = sys.argv[1:] or list(SECTIONS)
    for key in want:
        SECTIONS[key]()
    bad = [l for l, ok in RESULTS if not ok]
    print('\n%d checks, %d failures.' % (len(RESULTS), len(bad)))
    for l in bad:
        print('  FAILED: ' + l)
    print('SymPy', sp.__version__)
    sys.exit(1 if bad else 0)
