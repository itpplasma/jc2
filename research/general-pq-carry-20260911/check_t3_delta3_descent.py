#!/usr/bin/env python3
"""Exact bounded checks for t3-delta3-descent-sonnet-20260914.md
(escalated to Opus, 14 September 2026).

Independent oracle throughout. For EVERY alpha=1 stratum of each of the
thirteen Delta=3 types inside a finite window, the integer face data
(h,e,l,r,S_i) are generated from the multiplicity tables (9),(10) and the
K=2 table of delta-three-maximal-face-classification.md (the
definitions of the strata), the face F=x^l*y^r*prod(u-c_i)^S_i is built
by DIRECT EXPANSION at random distinct nonzero integer c_i, its x-degree
p and its top x-coefficient are read off the expanded polynomial, and nu
is recomputed from DEFINITION (8), nu=p/gcd(p,r,S_1,...,S_s), never from
the table's nu column. The gcd facts of the note's Lemma 1 are checked by
brute force. Descent/pole behaviour is decided by literal substitution
x=(r*w^4-Bt(w))/Ct(w), y=1/w with a GENERIC SYMBOLIC B=b1*y+...+b4*y^4
and SymPy's cancel(), never by invoking Theorems 1-3 as formulas. The
alpha>1 checks use the ACTUAL types' face monomials on the pure cover
chart and replay the cited (3,5) cover from its displayed root.

The finite window (K=1: h<=4, V or v<=6; K=2: h in {1,3,5}, v<=6) is a
regression of Lemma 1 on finitely many strata; the proof of Lemma 1 for
all strata is in the note, not here.

PREDICTIONS (stated before running; note sections in brackets):

P1 [sec 2, Lemma 1, every stratum in the window]: for every generated
   stratum, deg_x F = l+h*sum(S_i) (alpha=1), [x^p]F = y^(4p) (beta=4),
   and nu>=2, EXCEPT exactly the strata (K,type,h)=(1,II,1) and (2,A,1),
   where nu=1 for every scale. Types VII, VIII, IX, X, B, C have no
   stratum at h=1 (l<0 or h>=3). Minimal nu per type in the window:
   I 2, II 1 (h=1) and 4 (h>=2), III 2, IV 4, V 4, VI 4, VII 10,
   VIII 20, IX 10, X 20, A 1 (h=1) and 7 (h>=3), B 7, C 21.

P2 [sec 2, Lemma 1 arithmetic]: for v<=30: v/gcd(v,k)>=2 for 0<k<v;
   v/gcd(v,j)>=2 for 0<j<2v, j!=v; V/gcd(V,k,t-k)>=2 for 0<k<t<V;
   v/gcd(v,j,k)>=2 for j,k>0, j+k<v.

P3 [sec 1, sec 3, generic B]: with C=y^4 and B=b1*y+b2*y^2+b3*y^3+b4*y^4
   symbolic, each g_k (k=0..4) of H4 (3) maps to H4 (2); D=x*y^4+B maps
   to r exactly; x maps to the polynomial r*w^4-Bt(w); y maps to 1/w;
   D^2+x lies in C[r,w] and D^2+y does not (v_0=-1): C=y^4 alone does
   not decide membership in A.

P4 [sec 3, open branch]: with C=y^3*(y-c), c symbolic nonzero, x maps to
   (r*w^4-Bt(w))/(1-c*w), a genuine non-monomial denominator: x is not
   Laurent (Theorem 1(i)), no Keller pair descends there (Theorem 2).

P5 [sec 4, Lemma 3]: for each of the thirteen types at its smallest
   alpha>1 stratum in the window, under the PURE cover chart x=r*w^beta,
   y=w^(-alpha): u=x^h*y^e maps to r^h*w^K, the face image has lowest
   w-exponent -K*sum(S_i) with coefficient r^l*prod(-c_i)^S_i and highest
   w-exponent 0 with coefficient r^(alpha*p).

P6 [sec 4, cited (3,5) cover, regression]: the displayed Type II root D
   maps under x=r*w^5, y=w^(-3) to -3c*r/w + (polynomial in r,w), and
   D^2-4c^3*y maps to -4c^3*w^(-3)+9c^2*r^2*w^(-2)+O(w^(-1)).

All checks PASS. SymPy 1.14.0 (or compatible). Runtime < 60 s. No
Groebner basis, no run over 60 s.
"""

import random
import sys
import time
from functools import reduce
from math import gcd

import sympy as sp

T0 = time.time()
PASS = 0
FAIL = 0
random.seed(20260914)


def check(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name}")
    else:
        FAIL += 1
        print(f"FAIL {name}")


def gcd_list(xs):
    return reduce(gcd, xs)


x, y, r, w = sp.symbols("x y r w")

# ---------------------------------------------------------------------
# Stratum generators: the integer face data of every type, from the
# multiplicity tables of the classification (definitions, not results).
# Each entry: (type, K, h, e, delta, l, r, S, params).
# ---------------------------------------------------------------------


def k1_strata(hmax, vmax):
    out = []
    for h in range(1, hmax + 1):
        K = 1
        delta = 3 * h - K  # alpha = 1
        e = h + delta
        # (9): delta | p, v = p/delta, j = (r-l)/delta, l = h*j - v, r = e*j - v
        for v in range(1, vmax + 1):
            def add(name, j, S, params):
                l = h * j - v
                rr = e * j - v
                if l >= 0 and all(s > 0 for s in S):
                    out.append((name, K, h, e, delta, l, rr, tuple(S), params))

            add("I", 2 * v, [v], {"v": v})
            add("III", v, [v, v], {"v": v})
            for k in range(1, v):
                add("IV", 2 * v, [k, v - k], {"v": v, "k": k})
                add("V", v, [v, k, v - k], {"v": v, "k": k})
            for j in range(1, 2 * v):
                if j != v:
                    add("VI", j, [v, 2 * v - j], {"v": v, "j": j})
            for j in range(1, v):
                add("IX", j, [v, v, v - j], {"v": v, "j": j})
                for k in range(1, v - j):
                    add("X", j, [v, v, k, v - j - k], {"v": v, "j": j, "k": k})
        # (10): even-delta branch, V = p/delta0, v = V/eps (half-integer allowed)
        eps = gcd(delta, 2)
        delta0 = delta // eps
        for V in range(1, vmax + 1):
            v = sp.Rational(V, eps)
            Sc = 2 * v
            if Sc != int(Sc):
                continue

            def add10(name, t, extra, params):
                l = (h - 1) * v - h * t
                rr = (e - 1) * v - e * t
                S = [int(Sc)] + extra
                if l >= 0 and l == int(l) and rr == int(rr) and all(s > 0 for s in S):
                    out.append((name, K, h, e, delta, int(l), int(rr), tuple(S), params))

            add10("II", 0, [], {"V": V})
            for t in range(1, int(sp.ceiling(v))):
                if t < v:
                    add10("VII", t, [t], {"V": V, "t": t})
                    for k in range(1, t):
                        add10("VIII", t, [k, t - k], {"V": V, "k": k, "t": t})
    return out


def k2_strata(hmax, vmax):
    out = []
    for h in range(1, hmax + 1, 2):  # delta odd forces h odd
        K = 2
        delta = 3 * h - K
        e = h + delta
        for v in range(1, vmax + 1):
            def add(name, j, S, params, cond=True):
                l = h * j - 2 * v
                rr = e * j - 2 * v
                if cond and l >= 0 and all(s > 0 for s in S):
                    out.append((name, K, h, e, delta, l, rr, tuple(S), params))

            add("A", 2 * v, [v], {"v": v})
            add("B", v, [2 * v], {"v": v}, cond=(h >= 2))
            for j in range(1, v):
                add("C", j, [2 * v, v - j], {"v": v, "j": j}, cond=(h * j >= 2 * v))
    return out


def build_face(h, e, l, rr, S):
    """F = x^l y^r prod (u-c_i)^S_i at random distinct nonzero integer c_i."""
    cs = random.sample(range(2, 40), len(S))
    u = sp.Poly(x**h * y**e, x, y)
    F = sp.Poly(x**l * y**rr, x, y)
    for c, s in zip(cs, S):
        F = F * (u - sp.Poly(c, x, y)) ** s
    return F, cs


# ---------------------------------------------------------------------
print("=== P1: every alpha=1 stratum in the window (independent expansion) ===")
strata = k1_strata(4, 6) + k2_strata(5, 6)
minnu = {}
h1_types = set()
bad = []
n_strata = 0
for (name, K, h, e, delta, l, rr, S, params) in strata:
    F, cs = build_face(h, e, l, rr, S)
    p = F.degree(x)
    top = sp.Poly(F.as_expr().coeff(x, p), y)
    ok_deg = p == l + h * sum(S)
    ok_top = top.as_expr() == y ** (4 * p)
    nu = p // gcd_list([p, rr] + list(S))
    key = (K, name)
    tag = (K, name, h)
    minnu[tag] = min(minnu.get(tag, 10**9), nu)
    if h == 1:
        h1_types.add(key)
    expect_one = tag in {(1, "II", 1), (2, "A", 1)}
    ok_nu = (nu == 1) if expect_one else (nu >= 2)
    if not (ok_deg and ok_top and ok_nu):
        bad.append((name, K, h, l, rr, S, p, nu))
    n_strata += 1
print(f"  strata generated: {n_strata}")
check("P1 every stratum: deg_x F = l+h*sum(S) and [x^p]F = y^(4p) and nu as predicted",
      not bad)
if bad:
    print("  offenders:", bad[:10])
check("P1 the only strata with nu=1 are (1,II,h=1) and (2,A,h=1)",
      all((minnu[t] == 1) == (t in {(1, "II", 1), (2, "A", 1)}) for t in minnu))
check("P1 no h=1 stratum for VII, VIII, IX, X, B, C",
      not ({(1, "VII"), (1, "VIII"), (1, "IX"), (1, "X"), (2, "B"), (2, "C")} & h1_types))
per_type_min = {}
per_type_min_h2 = {}
for (K, name, h), v in minnu.items():
    per_type_min[(K, name)] = min(per_type_min.get((K, name), 10**9), v)
    if (K == 1 and h >= 2) or (K == 2 and h >= 3):
        per_type_min_h2[(K, name)] = min(per_type_min_h2.get((K, name), 10**9), v)
pred_min = {(1, "I"): 2, (1, "II"): 1, (1, "III"): 2, (1, "IV"): 4, (1, "V"): 4,
            (1, "VI"): 4, (1, "VII"): 10, (1, "VIII"): 20, (1, "IX"): 10,
            (1, "X"): 20, (2, "A"): 1, (2, "B"): 7, (2, "C"): 21}
for key in sorted(pred_min, key=lambda t: (t[0], len(t[1]), t[1])):
    check(f"P1 min nu in window for {key[0]},{key[1]} = {pred_min[key]} (got {per_type_min.get(key)})",
          per_type_min.get(key) == pred_min[key])
check("P1 Type II at h>=2: min nu = 4", per_type_min_h2.get((1, "II")) == 4)
check("P1 Type A at h>=3: min nu = 7", per_type_min_h2.get((2, "A")) == 7)

# ---------------------------------------------------------------------
print("=== P2: the gcd facts of Lemma 1 (brute force, v<=30) ===")
ok = True
for v in range(1, 31):
    ok &= all(v // gcd(v, k) >= 2 for k in range(1, v))
    ok &= all(v // gcd(v, j) >= 2 for j in range(1, 2 * v) if j != v)
    ok &= all(v // gcd_list([v, k, t - k]) >= 2 for t in range(2, v) for k in range(1, t))
    ok &= all(v // gcd_list([v, j, k]) >= 2 for j in range(1, v) for k in range(1, v - j))
check("P2 v/gcd(v,k)>=2 (0<k<v); v/gcd(v,j)>=2 (0<j<2v, j!=v); "
      "V/gcd(V,k,t-k)>=2 (0<k<t<V); v/gcd(v,j,k)>=2 (j,k>0, j+k<v)", ok)
check("P2 delta0(3h-1)=1 iff h=1, and delta0>=3 for 2<=h<=50",
      all(((3 * h - 1) // gcd(3 * h - 1, 2) == 1) == (h == 1) for h in range(1, 51))
      and all((3 * h - 1) // gcd(3 * h - 1, 2) >= 3 for h in range(2, 51)))

# ---------------------------------------------------------------------
print("=== P3: generic symbolic B, C=y^4: descent ring generators and the pole gap ===")
b1, b2, b3, b4 = sp.symbols("b1 b2 b3 b4")
B = b1 * y + b2 * y**2 + b3 * y**3 + b4 * y**4
Bt = sp.expand(w**4 * B.subs(y, 1 / w))
xsub = r * w**4 - Bt          # x = (r w^4 - Bt)/Ct with Ct = 1
ysub = 1 / w


def image(expr):
    return sp.cancel(sp.expand(expr.subs({x: xsub, y: ysub})))


def is_poly_rw(expr):
    num, den = sp.fraction(sp.cancel(expr))
    return sp.Poly(den, r, w).total_degree() == 0


def is_laurent_rw(expr):
    num, den = sp.fraction(sp.cancel(expr))
    dp = sp.Poly(den, r, w)
    return len(dp.terms()) == 1 and dp.degree(r) == 0


def lexp(term, var):
    """Exponent of var in a single Laurent monomial term."""
    return sp.degree(sp.expand(term * var**40), var) - 40


def pos_part_y(expr):
    """[h]_{>0}: the part of a Laurent polynomial in y with positive y-exponents."""
    return sum(t for t in sp.Add.make_args(sp.expand(expr)) if lexp(t, y) > 0)


def nonneg_part_w(expr):
    return sum(t for t in sp.Add.make_args(sp.expand(expr)) if lexp(t, w) >= 0)


ok = True
for k in range(0, 5):
    g_xy = x * y ** (4 - k) + pos_part_y(sp.expand(y ** (-k) * B))          # H4 (3)
    g_rw = r * w**k - nonneg_part_w(sp.expand(w**k * B.subs(y, 1 / w)))     # H4 (2)
    ok &= sp.simplify(image(g_xy) - g_rw) == 0
check("P3 g_k (k=0..4) of H4 (3) map to H4 (2) for generic symbolic B", ok)
D = x * y**4 + B
check("P3 D = x*y^4 + B maps to r exactly", sp.simplify(image(D) - r) == 0)
check("P3 x maps to the polynomial r*w^4 - Bt(w)", is_poly_rw(image(x)))
check("P3 y maps to 1/w (v_0 = -1, not in C[r,w])", not is_poly_rw(image(y)) and is_laurent_rw(image(y)))
check("P3 D^2 + x lies in C[r,w]", is_poly_rw(image(D**2 + x)))
check("P3 D^2 + y is Laurent but not in C[r,w] (C=y^4 does not decide membership)",
      is_laurent_rw(image(D**2 + y)) and not is_poly_rw(image(D**2 + y)))

# ---------------------------------------------------------------------
print("=== P4: C = y^3*(y-c), c != 0: x itself is not Laurent ===")
c = sp.symbols("c", nonzero=True)
C4 = y**3 * (y - c)
Ct4 = sp.expand(w**4 * C4.subs(y, 1 / w))
x4 = sp.cancel((r * w**4 - Bt) / Ct4)
num4, den4 = sp.fraction(x4)
check("P4 Ct(w) = 1 - c*w", sp.expand(Ct4 - (1 - c * w)) == 0)
check("P4 image of x has the non-monomial denominator 1 - c*w (not Laurent)",
      sp.Poly(den4, w).degree() == 1 and sp.Poly(den4, w).eval(0) != 0)

# ---------------------------------------------------------------------
print("=== P5: pure cover face identity at the smallest alpha>1 stratum of each type ===")


def alpha_gt1_strata(hmax, vmax):
    """Every stratum with alpha>1 in the window, from the same tables."""
    out = []
    for K in (1, 2):
        for h in range(1, hmax + 1):
            num = 3 * h - K
            for delta in range(1, num + 1):
                if num % delta:
                    continue
                alpha = num // delta
                if alpha == 1 or gcd(h, delta) != 1:
                    continue
                if K == 2 and delta % 2 == 0:
                    continue
                e = h + delta
                if (3 * e - K) % delta:
                    continue
                beta = (3 * e - K) // delta
                if K == 1:
                    for v in range(1, vmax + 1):
                        def add(name, j, S):
                            l = h * j - v
                            rr = e * j - v
                            if l >= 0 and all(s > 0 for s in S):
                                out.append((name, K, alpha, beta, h, e, l, rr, tuple(S)))
                        add("I", 2 * v, [v]); add("III", v, [v, v])
                        for k in range(1, v):
                            add("IV", 2 * v, [k, v - k]); add("V", v, [v, k, v - k])
                        for j in range(1, 2 * v):
                            if j != v:
                                add("VI", j, [v, 2 * v - j])
                        for j in range(1, v):
                            add("IX", j, [v, v, v - j])
                            for k in range(1, v - j):
                                add("X", j, [v, v, k, v - j - k])
                    eps = gcd(delta, 2)
                    for V in range(1, vmax + 1):
                        v = sp.Rational(V, eps)
                        if 2 * v != int(2 * v):
                            continue
                        def add10(name, t, extra):
                            l = (h - 1) * v - h * t
                            rr = (e - 1) * v - e * t
                            S = [int(2 * v)] + extra
                            if l >= 0 and l == int(l) and rr == int(rr) and all(s > 0 for s in S):
                                out.append((name, K, alpha, beta, h, e, int(l), int(rr), tuple(S)))
                        add10("II", 0, [])
                        for t in range(1, int(sp.ceiling(v))):
                            if t < v:
                                add10("VII", t, [t])
                                for k in range(1, t):
                                    add10("VIII", t, [k, t - k])
                else:
                    for v in range(1, vmax + 1):
                        def add2(name, j, S, cond=True):
                            l = h * j - 2 * v
                            rr = e * j - 2 * v
                            if cond and l >= 0 and all(s > 0 for s in S):
                                out.append((name, K, alpha, beta, h, e, l, rr, tuple(S)))
                        add2("A", 2 * v, [v]); add2("B", v, [2 * v], cond=(h >= 2))
                        for j in range(1, v):
                            add2("C", j, [2 * v, v - j], cond=(h * j >= 2 * v))
    return out


gt1 = alpha_gt1_strata(4, 3)
smallest = {}
for st in sorted(gt1, key=lambda s: (s[2], s[4], sum(s[8]))):
    key = (st[1], st[0])
    if key not in smallest:
        smallest[key] = st
ok_all = True
for key in sorted(smallest, key=lambda t: (t[0], len(t[1]), t[1])):
    name, K, alpha, beta, h, e, l, rr, S = smallest[key]
    F, cs = build_face(h, e, l, rr, S)
    p = F.degree(x) // alpha
    Fw = sp.expand(F.as_expr().subs({x: r * w**beta, y: w ** (-alpha)}))
    terms = sp.Poly(sp.expand(Fw * w ** (K * sum(S))), r, w)  # shift to a polynomial
    wexps = [m[1] - K * sum(S) for m in terms.monoms()]
    lo, hi = min(wexps), max(wexps)
    coef_lo = sp.expand(sum(cf * r ** m[0] for m, cf in terms.terms() if m[1] == 0))
    coef_hi = sp.expand(sum(cf * r ** m[0] for m, cf in terms.terms() if m[1] - K * sum(S) == 0))
    u_img = sp.expand((x**h * y**e).subs({x: r * w**beta, y: w ** (-alpha)}))
    pred_lo = r**l * sp.prod([(-ci) ** si for ci, si in zip(cs, S)])
    ok = (F.degree(x) == alpha * p and u_img == r**h * w**K and lo == -K * sum(S)
          and hi == 0 and coef_lo == pred_lo and coef_hi == r ** (alpha * p))
    ok_all &= ok
    check(f"P5 {K},{name} at (alpha,beta)=({alpha},{beta}), h={h}, S={S}: "
          f"u -> r^h w^K, lowest row w^({-K*sum(S)}) = r^l prod(-c_i)^S_i, top row r^(alpha p)", ok)
check("P5 all thirteen types have an alpha>1 stratum in the window", len(smallest) == 13)

# ---------------------------------------------------------------------
print("=== P6: regression of the cited Type II (3,5) cover (Delta=2, not Delta=3) ===")
a0, a1, a2, a3, bb0, bb1, d0 = sp.symbols("a0 a1 a2 a3 b0 b1 d0")
D35 = (x**3 * y**5 - 3 * c * x * y**2 + x**2 * (a3 * y**3 + a2 * y**2 + a1 * y + a0)
       + x * (bb1 * y + bb0) + d0)
Dt = sp.expand(D35.subs({x: r * w**5, y: w ** (-3)}))
pred_Dt = (-3 * c * r / w + r**3 + d0 + a3 * r**2 * w + bb1 * r * w**2 + a2 * r**2 * w**4
           + bb0 * r * w**5 + a1 * r**2 * w**7 + a0 * r**2 * w**10)
check("P6 D(r w^5, w^-3) = -3c r/w + polynomial, as displayed in the cover-chart note",
      sp.expand(Dt - pred_Dt) == 0)
Rt = sp.expand((D35**2 - 4 * c**3 * y).subs({x: r * w**5, y: w ** (-3)}))
Rt_poly = sp.Poly(sp.expand(Rt * w**3), r, w)
low = {m[1] - 3: cf for m, cf in Rt_poly.terms() if m[1] - 3 < -1}
row = lambda k: sp.expand(sum(cf * r ** m[0] * w ** (m[1] - 3)
                                for m, cf in Rt_poly.terms() if m[1] - 3 == k))
check("P6 (D^2 - 4c^3 y) has exactly the rows -4c^3 w^-3 and 9c^2 r^2 w^-2 below w^-1",
      min(m[1] - 3 for m in Rt_poly.monoms()) == -3
      and sp.expand(row(-3) + 4 * c**3 * w ** (-3)) == 0
      and sp.expand(row(-2) - 9 * c**2 * r**2 * w ** (-2)) == 0)

print()
print(f"TOTAL: {PASS} PASS, {FAIL} FAIL   ({time.time() - T0:.1f} s)")
sys.exit(1 if FAIL else 0)
