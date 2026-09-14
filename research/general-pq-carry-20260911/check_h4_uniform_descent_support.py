#!/usr/bin/env python3
"""Exact bounded controls for h4-uniform-descent-support-sonnet-20260914.md.

Independent oracle: every check computes the chart transform by LITERAL
substitution into the original (x,y) definitions and Laurent expansion,
never by re-using the note's own derived formulas as ground truth (except
where explicitly re-deriving an already-audited identity, section 3 below,
which is a legitimate from-scratch replay of g2-delta2-higher-root-reduction.md
equation (7)).

PREDICTIONS, stated before running (see the note for the matching sections):

1. Monomial/toric chart x=r*w**B, y=1/w (C=1). For P in C[x,y] with
   monomial support {(a_k,b_k)}, F=P(r*w**B,1/w) lies in C[r,w] (no
   negative power of w) IFF B*a_k>=b_k for every k. Tested at B=3 (the
   audited d=4, alpha=1, beta=3 corner) and B=4 (a Delta=3, (alpha,beta)
   =(1,4) control corner, delta-three-maximal-face-classification.md
   section "Arithmetic", item 2), on several polynomials with support
   fully inside and with at least one term outside the cone.

2. Cyclic-cover chart x=r*w**5, y=w**(-3) (B=5,C=3, the H5 cover chart of
   alpha-greater-than-one-cover-chart-test.md section 2). Same predicted
   iff with 5*a-3*b>=0 in place of B*a>=b.

3. Shifted (audited) Type I chart x=c*w**2+r*w**3, y=1/w, beta=3. Direct
   substitution of D=x*y**3-c*y+d0 and R=D**2+A*x*y**2+B1*x*y+C1*x+a1*y+b1
   (g2-delta2-higher-root-reduction.md section 4, equation (6)) is
   predicted to reproduce equation (7) EXACTLY: the unique negative power
   of R is a single simple pole a1/w, with no w**(-2) term or worse, for
   every value of A,B1,C1,a1,b1,d0,c (c!=0).

4. FALSIFIER (the first gap): the lone monomial x*y**3 satisfies the naive
   cone test at B=3 WITH EQUALITY (3*1>=3), yet its own chart transform
   under the shifted chart has a nonzero w**(-1) term (c/w). The naive
   per-monomial test on ORIGINAL (x,y) support therefore does not decide
   descent once a shift is present: only the exact combination D=x*y**3
   -c*y+d0 (whose second term individually FAILS the naive test, since
   3*0=0<1) cancels that pole and descends to r+d0. We predict SymPy
   confirms (i) the standalone pole, (ii) the exact cancellation, and
   (iii) that a mismatched coefficient (2 instead of 1 on x*y**3) leaves
   a residual pole, so the cancellation is non-generic.

5. Alpha>1 violation (Type II, g2-delta2-higher-root-reduction.md section
   6, equations (12)-(16)). Substituting u=x*y**2, v=1/y into
   R=D**2-4*c**3*y+E (D as in equation (12), E ranging over a random
   admissible representative of its support 0<=i<=5, 0<=j<=4,
   2*j-3*i<=1) is predicted to give a genuine, uncancellable v**(-1) term
   of coefficient exactly -4*c**3, independent of every free coefficient
   in D and E; this single term individually fails the naive B=2 cone
   test (2*0=0<1) with no possible cancellation, since (section 1 below,
   proved) every E and D**2 monomial independently satisfies the cone
   bound.

All checks run in well under a minute with plain SymPy substitution and
`Poly`/`together`; no Groebner basis, no msolve, no run over 60s.
"""

import sympy as sp

r, w, x, y, c, d0 = sp.symbols("r w x y c d0")
A, B1, C1, a1, b1 = sp.symbols("A B1 C1 a1 b1")

PASS = 0
FAIL = 0


def check(label, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS: {label}")
    else:
        FAIL += 1
        print(f"FAIL: {label}")


def w_term_exponents(expr, wsym):
    """Independent oracle: clear denominators by `together`, then read off
    the exponent of wsym on every surviving monomial of the numerator.
    Returns the list of those exponents (each already reduced by the
    denominator's own w-power). expr must have a denominator that is a
    pure power of wsym (true for every chart substitution used below,
    since y or v is always exactly 1/w or w**(-C))."""
    num, den = sp.fraction(sp.together(sp.expand(expr)))
    den = sp.expand(den)
    k = sp.degree(den, wsym) if den.has(wsym) else 0
    num = sp.expand(num)
    exps = []
    for term in sp.Add.make_args(num):
        j = sp.degree(term, gen=wsym) if term.has(wsym) else 0
        exps.append(j - k)
    if not exps:
        exps = [0]
    return exps


def is_poly_in_w(expr, wsym):
    return all(e >= 0 for e in w_term_exponents(expr, wsym))


# ---------------------------------------------------------------------
# Section 1. Monomial/toric chart: the clean iff, at B=3 and B=4.
# ---------------------------------------------------------------------

def monomial_chart_test(B, supports_inside, supports_outside, label):
    chart_x, chart_y = r * w**B, 1 / w
    for supp in supports_inside:
        P = sum(coeff * x**a * y**b for (a, b, coeff) in supp)
        F = P.subs({x: chart_x, y: chart_y}, simultaneous=True)
        predicted = all(B * a >= b for (a, b, _) in supp)
        check(
            f"{label} B={B} inside-cone support {[(a,b) for a,b,_ in supp]}: "
            f"predicted descend={predicted}, got {is_poly_in_w(F, w)}",
            is_poly_in_w(F, w) == predicted and predicted,
        )
    for supp in supports_outside:
        P = sum(coeff * x**a * y**b for (a, b, coeff) in supp)
        F = P.subs({x: chart_x, y: chart_y}, simultaneous=True)
        predicted = all(B * a >= b for (a, b, _) in supp)
        check(
            f"{label} B={B} outside-cone support {[(a,b) for a,b,_ in supp]}: "
            f"predicted descend={predicted}, got {is_poly_in_w(F, w)}",
            is_poly_in_w(F, w) == predicted and not predicted,
        )


# B=3: audited d=4, alpha=1, beta=3 corner (unshifted monomial part).
monomial_chart_test(
    3,
    supports_inside=[
        [(1, 3, 1), (2, 5, 2)],           # 3*1=3>=3, 3*2=6>=5 : both admissible
        [(0, 0, 5), (3, 9, 1), (1, 2, 7)],  # 0>=0, 9>=9, 3>=2
    ],
    supports_outside=[
        [(1, 3, 1), (0, 1, 4)],           # (0,1): 0>=1 fails
        [(2, 7, 1)],                        # 6>=7 fails by one
    ],
    label="monomial chart",
)

# B=4: Delta=3 control corner (alpha,beta)=(1,4), the "(xy^4-cy)^p" face
# named in delta-three-maximal-face-classification.md section "Arithmetic",
# item 2 (a genuine Delta=3, K=1 type; used here ONLY as a second value of
# B to confirm the theorem is uniform in the chart data, not to work the
# thirteen-type classification, which is T3's task, owner max).
monomial_chart_test(
    4,
    supports_inside=[
        [(1, 4, 1), (2, 8, 3), (0, 0, 1)],
    ],
    supports_outside=[
        [(1, 4, 1), (1, 5, 1)],            # (1,5): 4>=5 fails
    ],
    label="Delta=3 control chart",
)

# ---------------------------------------------------------------------
# Section 2. Cyclic-cover chart, B=5, C=3 (H5, alpha-greater-than-one-
# cover-chart-test.md section 2: x=r*w**5, y=w**(-3)).
# ---------------------------------------------------------------------

def cover_chart_test(B, C, supports_inside, supports_outside, label):
    chart_x, chart_y = r * w**B, w**(-C)
    for supp in supports_inside:
        P = sum(coeff * x**a * y**b for (a, b, coeff) in supp)
        F = P.subs({x: chart_x, y: chart_y}, simultaneous=True)
        predicted = all(B * a - C * b >= 0 for (a, b, _) in supp)
        check(
            f"{label} inside-cone support {[(a,b) for a,b,_ in supp]}: "
            f"predicted descend={predicted}, got {is_poly_in_w(F, w)}",
            is_poly_in_w(F, w) == predicted and predicted,
        )
    for supp in supports_outside:
        P = sum(coeff * x**a * y**b for (a, b, coeff) in supp)
        F = P.subs({x: chart_x, y: chart_y}, simultaneous=True)
        predicted = all(B * a - C * b >= 0 for (a, b, _) in supp)
        check(
            f"{label} outside-cone support {[(a,b) for a,b,_ in supp]}: "
            f"predicted descend={predicted}, got {is_poly_in_w(F, w)}",
            is_poly_in_w(F, w) == predicted and not predicted,
        )


cover_chart_test(
    5, 3,
    supports_inside=[
        [(0, 0, 1), (3, 5, 2), (1, 1, 1)],   # 0>=0, 15-15=0, 5-3=2
    ],
    supports_outside=[
        [(0, 1, 1)],                          # 0 - 3 = -3 < 0 : the exact
                                               # compulsory-face shape of
                                               # alpha-greater-than-one-cover-
                                               # chart-test.md section 2
                                               # ("equality is possible only
                                               # at a=0, b=p/2")
    ],
    label="cyclic-cover chart",
)

# ---------------------------------------------------------------------
# Section 3. Shifted Type I chart: replay of g2-delta2-higher-root-
# reduction.md section 4, equation (7), from the DEFINITIONS.
# ---------------------------------------------------------------------

shifted_x, shifted_y = c * w**2 + r * w**3, 1 / w

D_def = x * y**3 - c * y + d0
R_def = D_def**2 + A * x * y**2 + B1 * x * y + C1 * x + a1 * y + b1

R_chart = sp.expand(R_def.subs({x: shifted_x, y: shifted_y}, simultaneous=True))

R_predicted = (
    (r + d0) ** 2
    + A * c + b1
    + a1 / w
    + (A * r + B1 * c) * w
    + (B1 * r + C1 * c) * w**2
    + C1 * r * w**3
)

check(
    "section 3: direct substitution of D,R reproduces equation (7) exactly",
    sp.simplify(sp.together(R_chart - R_predicted)) == 0,
)

exps_R = w_term_exponents(R_chart, w)
check(
    "section 3: minimal w-exponent of R's chart transform is exactly -1 "
    "(a single simple pole, generic a1)",
    min(exps_R) == -1,
)

# ---------------------------------------------------------------------
# Section 4. FALSIFIER: the shift breaks the naive per-monomial cone test.
# ---------------------------------------------------------------------

lone_term = (x * y**3).subs({x: shifted_x, y: shifted_y}, simultaneous=True)
lone_term = sp.expand(lone_term)
check(
    "section 4: naive cone test PASSES for x*y^3 alone (3*1>=3) yet its "
    "chart transform has a nonzero w^-1 term (disagreement)",
    (3 * 1 >= 3) and (min(w_term_exponents(lone_term, w)) == -1)
    and sp.simplify(lone_term - (c / w + r)) == 0,
)

D_chart = sp.expand(D_def.subs({x: shifted_x, y: shifted_y}, simultaneous=True))
check(
    "section 4: the individually-failing term -c*y (0*3=0<1) exactly "
    "cancels the pole of x*y^3 inside D, giving D -> r + d0 (no pole)",
    sp.simplify(sp.together(D_chart - (r + d0))) == 0
    and is_poly_in_w(D_chart, w),
)

mismatched = sp.expand(
    (2 * x * y**3 - c * y + d0).subs(
        {x: shifted_x, y: shifted_y}, simultaneous=True
    )
)
check(
    "section 4: a mismatched coefficient (2*x*y^3 - c*y) leaves a residual "
    "w^-1 pole -- the cancellation is a nongeneric, exactly-tuned fact",
    min(w_term_exponents(mismatched, w)) == -1,
)

# ---------------------------------------------------------------------
# Section 5. Alpha>1 violation: Type II symplectic chart, equations
# (12)-(16) of g2-delta2-higher-root-reduction.md.
# ---------------------------------------------------------------------

u, v = sp.symbols("u v")
a3, a2, a1_, a0, b1_, b0 = sp.symbols("a3 a2 a1_ a0 b1_ b0")

D_II = (
    x**3 * y**5 - 3 * c * x * y**2
    + x**2 * (a3 * y**3 + a2 * y**2 + a1_ * y + a0)
    + x * (b1_ * y + b0)
    + d0
)

# A random admissible representative of E: support 0<=i<=5, 0<=j<=4,
# 2*j-3*i<=1, coefficients fixed (not generic-zero, not tuned).
E_support = []
for i in range(0, 6):
    for j in range(0, 5):
        if 2 * j - 3 * i <= 1:
            E_support.append((i, j))
e_coeffs = {(i, j): sp.Integer(3 * i - 2 * j + 7) for (i, j) in E_support}
E_II = sum(e_coeffs[(i, j)] * x**i * y**j for (i, j) in E_support)

# Sanity: every (i,j) actually used already satisfies the B=2 cone bound
# (2*i>=j) on its own -- proved combinatorially in the note, checked here
# term by term as an independent confirmation.
check(
    "section 5: every admissible E monomial (2j-3i<=1) independently "
    "satisfies the B=2 naive cone bound 2i>=j",
    all(2 * i >= j for (i, j) in E_support),
)
D_II_monoms = sp.Poly(D_II, x, y).monoms()
check(
    "section 5: every D_II monomial independently satisfies the B=2 cone "
    "bound 2i>=j (so D_II contributes no negative v-power)",
    all(2 * i >= j for (i, j) in D_II_monoms),
)

R_II = sp.expand(D_II**2 - 4 * c**3 * y + E_II)

chart_x2, chart_y2 = u * v**2, 1 / v
R_II_chart = sp.expand(R_II.subs({x: chart_x2, y: chart_y2}, simultaneous=True))

exps_v = w_term_exponents(R_II_chart, v)
check(
    "section 5: R (Type II) has minimal v-exponent exactly -1 (a genuine, "
    "compulsory pole) for this admissible D_II, E_II",
    min(exps_v) == -1,
)

# Extract the coefficient of v**-1 directly: multiply by v and set v=0
# (valid since the minimal exponent found above is exactly -1, so v*R has
# no remaining pole at v=0).
coeff_v_inv = sp.simplify(sp.expand(R_II_chart * v).subs(v, 0))
check(
    "section 5: the coefficient of the compulsory v^-1 pole is exactly "
    "-4*c**3, independent of D_II's and E_II's free coefficients",
    sp.simplify(coeff_v_inv - (-4 * c**3)) == 0,
)

# ---------------------------------------------------------------------
# Section 6. Abhyankar weight-(1,0) hostile control (AGENTS.md, mandatory).
# C=x**2*y*(y+1)**3, D=x*y*(y+1): dC^dD = C*dx^dy, and C is not a unit
# times a monomial x**a*y**b (it factors as x**2*y*(y+1)**3, three
# distinct irreducibles). Neither Lemma 1 nor Lemma 2 of the note
# depends on kappa or on any perfect-power inference, so this control
# is orthogonal to both; recorded here only to confirm the identity
# itself from the definitions.
# ---------------------------------------------------------------------

C_control = x**2 * y * (y + 1) ** 3
D_control = x * y * (y + 1)
jac_control = sp.diff(C_control, x) * sp.diff(D_control, y) - sp.diff(
    C_control, y
) * sp.diff(D_control, x)
check(
    "section 6: Abhyankar control satisfies dC^dD = C*dx^dy exactly",
    sp.simplify(jac_control - C_control) == 0,
)
check(
    "section 6: Abhyankar C is not (unit)*x^a*y^b -- it has 3 distinct "
    "irreducible factors x, y, (y+1)",
    len(sp.factor_list(C_control)[1]) == 3,
)

print(f"\n{PASS} PASS, {FAIL} FAIL")
if FAIL:
    raise SystemExit(1)
