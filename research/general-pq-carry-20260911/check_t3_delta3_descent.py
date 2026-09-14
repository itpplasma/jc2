#!/usr/bin/env python3
"""Exact bounded checks for t3-delta3-descent-sonnet-20260914.md.

Independent oracle throughout. The face F of each of the thirteen
Delta=3, alpha=1 types is built by DIRECT EXPANSION of
x^l*y^r*prod(u-c_i)^S_i at generic nonzero distinct c_i, never by
copying the note's summary formulas; its x-degree and top x-coefficient
are read off the expanded polynomial. nu is recomputed from its
DEFINITION nu=p/gcd(p,r,S_1,...,S_s) (delta-three-maximal-face-
classification.md eq. (8)), not from the multiplicity-table shortcut
used to derive the note's predictions. Descent/pole behavior is decided
by literal substitution into the chart x=(r*w^4-Bt(w))/Ct(w), y=1/w
(the h4-uniform-descent-support-opus checker's own oracle convention)
and asking SymPy whether the result is a genuine polynomial or Laurent
polynomial in (r,w), never by invoking Theorem 1-3 as formulas.

PREDICTIONS (stated before running; note sections in brackets):

P1 [sec 3, face data]: for each of the 13 types, F=x^l*y^r*prod(u-c_i)^S_i
   built at the tabulated (l,r,S_i,h,e) has deg_x F = the tabulated p,
   and its x^p coefficient is exactly y^(4p) (the face's own top row is
   always pure, independent of the g>=2/Kummer question).

P2 [sec 2, g-forcing lemma]: nu=p/gcd(p,r,S_1,...,S_s), computed from
   the same expanded data, equals 1 for Types 1,II and 2,A and is >=2
   for the other eleven types, matching the g-forcing table exactly.

P3 [sec 1, chart setup]: for mu=4 (C0=1, C=y^4) and a generic B of
   degree <=4, the two equivalent generator formulas (2) [in (r,w)] and
   (3) [in (x,y)] for g_k, k=0..4, agree after substituting r=x*y^4+B(y),
   w=1/y into (2) and comparing to the direct (x,y)-formula (3): an
   independent cross-check of the two stated forms of Theorem 3, not a
   re-derivation of the theorem.

P4 [sec 3, "first gap" #1]: with C=y^4, B=y^2, literal substitution of
   the coordinate D=x*y^4+y^2 gives F=r (v_0=0, automatic, matching
   "R=D=r+b0 always regular at g=1"); literal substitution of the
   DIFFERENT rectangle-compliant monomial x*y^4 gives F=r-w^(-2), a
   genuine pole (v_0=-2<0): C(y)=y^4 alone does not force regularity of
   an arbitrary x,y-polynomial, so Corollary 5's v_0(R)>=0 hypothesis is
   a real, unproved extra condition for g>=2 roots R != D.

P5 [sec 3, Types 1,II/2,A open branch]: with C=y^3*(y-1) (mu=3, C0=y-1
   != 1), literal substitution gives x=r*w^4/(1-w): a genuine
   irreducible denominator in w (pole at w=1), so x itself is not even
   Laurent, matching Theorem 1(i)'s "Laurent iff C0=1" and Theorem 2's
   "no Keller pair descends when C0!=1".

P6 [sec 4, alpha>1]: on the alpha=2, beta=5 cover chart x=r*w^5,
   y=w^(-2), the monomial y^1 maps to w^(-2) (negative power) while x
   maps to r*w^5 (positive power): any P with a nonzero pure-y term
   is Laurent, not polynomial, on this chart.

All checks PASS. SymPy 1.14.0 (or compatible). Runtime < 30 s. No
Groebner basis, no run over 60 s.
"""

import sys
from math import gcd
from functools import reduce
import sympy as sp

x, y, r, w = sp.symbols('x y r w')

PASS = 0
FAIL = 0


def check(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS: {name}")
    else:
        FAIL += 1
        print(f"FAIL: {name}")


# ---------------------------------------------------------------------
# P1, P2: the thirteen types, built from (h, e, l, r, S) by direct
# expansion of x^l*y^r*prod(u-c_i)^S_i, u=x^h*y^e.
# ---------------------------------------------------------------------

# name: (h, e, l, r_exp, S_tuple, predicted_p, predicted_nu, category)
TYPES = {
    "1,I":   (1, 3, 1, 5,  (1,),        2,  2,  "forced"),
    "1,II":  (1, 3, 0, 2,  (2,),        2,  1,  "open-g1"),
    "1,III": (1, 3, 0, 2,  (1, 1),      2,  2,  "forced"),
    "1,IV":  (1, 3, 2, 10, (1, 1),      4,  4,  "forced"),
    "1,V":   (1, 3, 0, 4,  (2, 1, 1),   4,  4,  "forced"),
    "1,VI":  (1, 3, 1, 7,  (2, 1),      4,  4,  "forced"),
    "1,VII": (2, 7, 0, 5,  (4, 1),      10, 10, "forced"),
    "1,VIII":(2, 7, 0, 10, (8, 1, 1),   20, 20, "forced"),
    "1,IX":  (2, 7, 0, 5,  (2, 2, 1),   10, 10, "forced"),
    "1,X":   (2, 7, 0, 10, (4, 4, 1, 1),20, 20, "forced"),
    "2,A":   (1, 2, 0, 2,  (1,),        1,  1,  "open-g1"),
    "2,B":   (3, 10,1, 8,  (2,),        7,  7,  "forced"),
    "2,C":   (3, 10,0, 14, (6, 1),      21, 21, "forced"),
}

# generic nonzero distinct level constants, reused for every type
LEVEL_CONSTS = [sp.Integer(v) for v in (2, 3, 5, 7)]

print("=== P1: face data (independent expansion) ===")
p1_ok = True
p2_ok = True
computed_nu = {}
for name, (h, e, l, r_exp, S, p_pred, nu_pred, cat) in TYPES.items():
    u = x**h * y**e
    F = x**l * y**r_exp
    for Si, ci in zip(S, LEVEL_CONSTS):
        F *= (u - ci) ** Si
    F = sp.expand(F)
    Fpoly = sp.Poly(F, x, y)
    deg_x_F = Fpoly.degree(x)
    top_coeff = sp.expand(sum(c * y**j for (i, j), c in Fpoly.terms() if i == deg_x_F))
    beta = 4
    ok_deg = (deg_x_F == p_pred)
    ok_top = sp.simplify(top_coeff - y**(beta * p_pred)) == 0
    check(f"P1 {name}: deg_x F == p={p_pred}", ok_deg)
    check(f"P1 {name}: top x-coefficient == y^(4p)", ok_top)
    p1_ok = p1_ok and ok_deg and ok_top

    # P2: nu = p / gcd(p, r_exp, S_1,...,S_s), from definition (8).
    g = reduce(gcd, (r_exp,) + S, p_pred)
    nu = p_pred // g
    computed_nu[name] = nu
    ok_nu = (nu == nu_pred)
    check(f"P2 {name}: nu={nu} matches predicted {nu_pred}", ok_nu)
    p2_ok = p2_ok and ok_nu

only_g1_types = {n for n, v in computed_nu.items() if v == 1}
check("P2 g-forcing: exactly {1,II, 2,A} have nu=1",
      only_g1_types == {"1,II", "2,A"})
check("P2 g-forcing: every other type has nu>=2",
      all(v >= 2 for n, v in computed_nu.items() if n not in ("1,II", "2,A")))

# ---------------------------------------------------------------------
# P3: the two equivalent generator formulas for mu=4 (C0=1) agree.
# ---------------------------------------------------------------------
print("=== P3: generator formula cross-check (mu=4, C0=1) ===")
b1, b2, b3, b4 = sp.symbols('b1 b2 b3 b4')
B = b1 * y + b2 * y**2 + b3 * y**3 + b4 * y**4  # B(0)=0

p3_ok = True
for k in range(0, 5):
    # Formula (2): g_k = r*w^k - [w^k * B(1/w)]_{>=0}, in (r,w).
    # w^k*B(1/w) is a genuine Laurent polynomial in w (B has degree <=4,
    # so w^4*B(1/w) is an honest polynomial in w); shift by w^4 to turn
    # it into a polynomial, read off nonnegative-exponent terms, unshift.
    Bt_over_w_expr = sp.expand(w**k * B.subs(y, 1 / w))
    shifted = sp.Poly(sp.expand(Bt_over_w_expr * w**4), w)
    nonneg_part = sp.expand(sp.Add(*[c * w**(e - 4) for (e,), c in shifted.terms()
                                      if e - 4 >= 0]))
    g_k_rw = r * w**k - nonneg_part

    # Substitute r = x*y^4 + B(y), w = 1/y, into (2).
    g_k_from_2 = sp.simplify(g_k_rw.subs({r: x * y**4 + B, w: 1 / y}))
    g_k_from_2 = sp.expand(sp.together(g_k_from_2))

    # Formula (3): g_k = x*y^(4-k) + [y^(-k)*B(y)]_{>0}, directly in (x,y):
    # y^(-k)*B(y) = sum_j b_j*y^(j-k) over B's monomials y^j (j=1..4);
    # keep only the strictly positive powers of y.
    terms_pos = sp.Add(*[c * y**(j - k) for j, c in
                          [(1, b1), (2, b2), (3, b3), (4, b4)] if (j - k) > 0])
    g_k_from_3 = x * y**(4 - k) + terms_pos

    diff = sp.simplify(g_k_from_2 - g_k_from_3)
    ok = (diff == 0)
    check(f"P3 g_{k}: formula (2) == formula (3)", ok)
    p3_ok = p3_ok and ok

# ---------------------------------------------------------------------
# P4: v_0(R) is a genuine extra condition beyond C(y)=y^4.
# ---------------------------------------------------------------------
print("=== P4: pole test, C=y^4, B=y^2 ===")
Ct = sp.Integer(1)            # C0=1
Bt = w**4 * (y**2).subs(y, 1 / w)   # Bt(w) = w^4*B(1/w), B=y^2
Bt = sp.expand(Bt)
x_rw = sp.expand(r * w**4 - Bt) / Ct

D_test = x * y**4 + y**2
F_D = sp.simplify(D_test.subs(x, x_rw).subs(y, 1 / w))
F_D = sp.expand(sp.together(F_D))
check("P4 D=x*y^4+y^2 maps to F=r exactly (v_0=0, automatic)",
      sp.simplify(F_D - r) == 0)

bad = x * y**4
F_bad = sp.simplify(bad.subs(x, x_rw).subs(y, 1 / w))
F_bad = sp.expand(sp.together(F_bad))
predicted_bad = r - w**(-2)
check("P4 x*y^4 maps to F=r-w^(-2) (genuine pole, v_0=-2)",
      sp.simplify(F_bad - predicted_bad) == 0)

# ---------------------------------------------------------------------
# P5: C0 != 1 (mu=3) makes even x itself non-Laurent.
# ---------------------------------------------------------------------
print("=== P5: C0 != 1 pole test (Types 1,II/2,A open branch) ===")
C_mu3 = y**3 * (y - 1)           # mu=3, C0 = y-1
Ct5 = sp.expand(w**4 * C_mu3.subs(y, 1 / w))
Ct5 = sp.simplify(Ct5)
x_rw5 = sp.simplify((r * w**4 - 0) / Ct5)
num5, den5 = sp.fraction(sp.together(x_rw5))
check("P5 Ct(w) = 1-w for C=y^3*(y-1)", sp.simplify(Ct5 - (1 - w)) == 0)
check("P5 x=(r*w^4)/(1-w) has a genuine nonconstant denominator (not Laurent)",
      sp.Poly(den5, w).degree() >= 1)

# ---------------------------------------------------------------------
# P6: alpha>1 cover chart is Laurent.
# ---------------------------------------------------------------------
print("=== P6: alpha=2, beta=5 cover chart ===")
alpha_cov, beta_cov = 2, 5
x_cov = r * w**beta_cov
y_cov = w**(-alpha_cov)
img_x = sp.expand(x_cov)
img_y1 = sp.expand(y_cov)
check("P6 x maps to r*w^5 (positive power)",
      sp.Poly(img_x, w).as_expr() == r * w**5)
check("P6 y maps to w^(-2) (negative power, Laurent not polynomial)",
      sp.simplify(img_y1 - w**(-2)) == 0)

print()
print(f"TOTAL: {PASS} PASS, {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
