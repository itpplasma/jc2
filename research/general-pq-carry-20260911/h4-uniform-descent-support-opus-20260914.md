# H4: the descent ring of the adapted chart, uniform statement (Opus escalation)

14 September 2026. Worker packet on blocker H4 (`PLAN.md` section 3),
slug `h4-uniform-descent-support`, model Opus, escalated from the Sonnet
attempt `h4-uniform-descent-support-sonnet-20260914.md` (review FAIL; its
Lemma 1 for pure monomial charts and Lemma 2 are kept at the scope the
review accepted). Reviewed twice 14 September (GPT Luna, max effort; logs
`controller-uniform/reviews/h4-opus.md` and `h4-opus-repaired.md`): the
first review FAIL on citation scope, the re-review of the repaired note
FAIL on two sentences of wording/scope (sections 7 and 8, corrected at
integration as marked) with Theorems 1, 2, 3, Proposition 4 and Lemma 6
judged PROVED IN FULL and every citation OK at its scope; the reviewer's
own oracle verified the C_0 | kappa mechanism and the generator/denominator
mechanism from the definitions. Status after integration: PROVED HERE at
scope for the ring theorems (Theorems 1-3, Proposition 4, Lemma 6);
the H4 blocker stays CONDITIONAL: for alpha=1, g=1 corners beyond d=4
with Kummer degree 1 < h < p, h | gcd(p,q), no theorem excludes the
strata with C(y) != y^beta (a corner-theory question, R2/H6).
Original unrestricted JC2 remains OPEN. Checker:
`check_h4_uniform_descent_support_opus.py` (40 exact checks, 4 s).

Repaired 14 September (REPAIR mode, after the GPT Luna review
`controller-uniform/reviews/h4-opus.md`: FAIL on citation scope,
Theorems 1-3 and Proposition 4 judged proved in full). Changed: (1) the
delta-three note is cited as audited at face scope
(`controller-uniform/reviews/delta-three-audit.md`, CONDITIONAL-PASS);
only its polynomial primitive root and [C(x,y):C(D,y)]=alpha are inputs,
no descent is inferred from it; (2) section 3: the "h=1, tau!=0 stratum
with simple roots" was a misreading of horizontal-corner-comparison.md
section 3; rewritten with the Kummer-degree scope, and the reviewer's
derivation is Lemma 6 with proof (h=1 gives A=C^p, then (1),(3) give
yC'=beta C, C=y^beta), verified in the checker from the displayed
equation without assuming the form of C (P8). The first gap moves from
h=1 to 1<h<p, h|gcd(p,q); it does NOT close (section 8); (3) section 7:
ambient image C[u^i v^j : i>=0, j<=2i], strong-descent subring 0<=j<=2i;
"no ring" replaced by "C[D,1/y] has a proper fraction field"; (4)
citations: Type II is g2-delta2 section 6; the literal-chart corner
theorem carries its hypotheses; the Sonnet Lemmas 1-2 are unreviewed,
status from `controller-uniform/reviews/h4-sonnet.md`; docs/hard-blockers
is not a proof source; (5) controls: the reviewer's Type II remark and
the h=p family added. Predecessor commits 72c1ffa, 7b9267e.

## Working packet

```
TERMINAL CLAIM: for every adapted chart (r,w)=(D-D(0,0),1/y) of an alpha=1
corner, D=xC(y)+B(y) with C monic of degree beta, an explicit finite
generating set of the descent ring A=C[x,y] cap C[r,w] in terms of
beta, C, B; (a) at d=4 the ring is A=C[r,rw,w(c+rw),w^2(c+rw)] and the
audited g=1 and g=2 Type I descents are "F,G in A"; (b) whether the
actual corners have C(y)=y^beta; (c) what the alpha>1 charts violate;
(d) ambient membership, shifted coefficient constraints and "F,G in
C[r,w]" stated separately.

ESTABLISHED (used): the front-end chart and rectangles
(unrestricted-minimal-source-front-end.md sections 1, 6, audited);
R=(P^(g/p))_+ in C[x,y] with deg_y R=beta g, deg_x R<=alpha g, and P,Q
integral over C[x,R] (all-polar-window-and-effective-root.md section 4,
(10),(12),(13), audited); at g=1 this R is D=(P^(1/p))_+, so D in
C[x,y] with deg_x D<=alpha is audited at g=1 from (10) alone. For g>=2
the polynomial primitive root D=(P^(1/p))_+ in C[x,y] and the field
statement [C(x,y):C(D,y)]=alpha, hence (D,1/y) birational iff alpha=1,
D=xC(y)+B(y) with C monic of degree beta, are the two inputs taken from
delta-three-maximal-face-classification.md ("Polynomial primitive root",
"Exactly when the chart (D,1/y) is birational"), audited CONDITIONAL-
PASS at face scope (controller-uniform/reviews/delta-three-audit.md:
hypotheses an actual degree-sum-minimal Keller pair, its nonmonomial
actual maximal face, the audited full-window power theorem and source
bound, the strict-slope theorem; Delta=3; both statements proved in full
there). That note makes no descent claim and none is inferred from it
here: Theorems 1-3 and Proposition 4 take D=xC(y)+B(y) with C monic as
their hypothesis and hold for every such chart. Further:
[x^(alpha p)]P=y^(beta p) when alpha>1 or g>1 (horizontal-corner-
comparison.md (10), audited) and the displayed equations (1), (3) and
the Kummer statement (9) of that note (sections 1, 3, audited); at the
d=4 (1,3) chart, [x^p]P=y^(3p) for every actual Keller pair WITH p=4m,
q=4n, gcd(m,n)=1, m,n>1, monic top forms (xy^3)^p, (xy^3)^q, the
rectangle, unique signed-strip endpoint and depression [y^(3p-1)]P=0
(ggv-literal-chart-corner-theorem.md, "direct regular-corner theorem",
audited); the Type I root (6),(7) and the a=0 descent argument
(g2-delta2-higher-root-reduction.md sections 4, 5) and the Type II
symplectic statement (its section 6); a=0 (type-one-pole-exclusion-
moving-chart.md, audited, g=2 even p); the cover chart and its
compulsory pole (alpha-greater-than-one-cover-chart-test.md sections
1, 2, scoped to g=2, even p, d=6 the first live case); the d=4 ring A
(descent-versus-boundary-cusp.md, "Exact diagonal descent equations",
"Local equality of rings", audited). The Sonnet note h4-uniform-
descent-support-sonnet-20260914.md is UNREVIEWED as a note (review
FAIL); the status of its Lemma 1 (accepted for s=0 pure monomial
charts, with the coefficient-uniqueness caveat) and Lemma 2 (accepted
under v(x),v(R)>=0 and integrality; it is the standard fact that a
valuation ring is integrally closed) is taken from the review verdict
controller-uniform/reviews/h4-sonnet.md, not from the note. docs/hard-
blockers-20260914.md is not a proof source and is not cited for any
step.

FIRST GAP: none inside Theorems 1-3, Proposition 4, Lemma 6 (elementary
algebra, proved in full below). For blocker H4 as a whole the first open
point is named in "First gap": for alpha=1, g=1 corners beyond d=4 the
Kummer degree h=[C(y,a):C(y)], a=A^(1/p), A=[x^p]P, satisfies h|gcd(p,q),
h<p by (9); Lemma 6 gives C(y)=y^beta at h=1; for 1<h<p no audited note
forces C(y)=y^beta, and Theorem 2 shows that in a chart with
C(y)!=y^beta NO Keller pair descends.

FALSIFIER: a polynomial P whose chart image is in C[r,w] but not in the
ring C[g_0..g_mu] of Theorem 3, or in that ring but not in C[r,w]
(checker P2, P3, P5: kernel dimension of the independent linear descent
conditions versus generator span, random P in and out, the P=x
example); the alpha>1 chart must come out Laurent (P7); the automorphism
control P=x+y^n, Q=y+P^k must fail descent although J=1 (P7); the
Abhyankar control (Theorems 1-3 make no perfect-power inference; Lemma
6's conclusion A=y^(beta p) must visibly rest on h=1 and on the constant
Jacobian behind (1), and the control must fail both; P7, P8e). For Lemma
6: a monic C!=y^beta with A=C^p satisfying (1) and (3) (P8a), or a
polynomial H solving (1) with A=C^p and C!=y^beta (P8b), would refute
it; the h=p family must satisfy (1),(3) with C!=y^3 (P8d), else the
scope statement "h=1 only" is unsupported.

FORBIDDEN INFERENCES: fraction-field finiteness, Laurent polynomiality
or integrality are not descent (AGENTS.md; Theorem 1 separates the three
exactly); the monomial semigroup S(beta,1) used for the shifted chart
(the review's oracle: P=x has image cw^2+rw^3 with (0,2) outside
S(3,1); here (0,2) is inside the ring because A is NOT a semigroup
algebra, Theorem 3); all-alpha or all-p wording for the Type II pole
(kept at g=2, even p); citing docs/hard-blockers for the g=1 regularity
(section 6 derives it from the audited integrality (12),(13) instead);
reading "the h=1 stratum is retained" of horizontal-corner-comparison.md
as a stratum with nonpure C (Lemma 6: at h=1, C=y^beta).

CHECK: check_h4_uniform_descent_support_opus.py, predictions P1-P8 in
its header, independent oracle by literal substitution and by the
kernel of the linear descent conditions in bounded boxes; for Lemma 6
the checker substitutes into the displayed equation (1) with generic
monic C and solves for C (P8), and separately solves (1) for an unknown
polynomial H without assuming (3); 40 checks, 4 s; no Groebner
basis, no run over 60 s.
```

Status: Theorems 1-3, Proposition 4 and Lemma 6 are AUTHOR PROOF,
unconditional, without Keller hypothesis (Theorems 1, 3, Proposition 4)
or with only J(P,Q)=kappa!=0 (Theorem 2), or with the audited (1), (3)
of horizontal-corner-comparison.md as inputs (Lemma 6).
Corollary 5 (the two audited d=4 descents are "F,G in A") is AUTHOR PROOF
conditional on the cited audited notes. Item (b) of the TERMINAL CLAIM is
answered as: C(y)=y^beta is NECESSARY for descent of a Keller pair
(Theorem 2), is PROVED for g>=2, at the d=4 corner under the hypotheses
of the literal-chart corner theorem, and at g=1 whenever the Kummer
degree h is 1 (Lemma 6), and is OPEN for alpha=1, g=1, 1<h<p beyond d=4
(section 3 and "First gap").

## 1. Setting and the three separate statements (item (d))

Fix an alpha=1 corner of the front end. The input is D=(P^(1/p))_+ in
C[x,y] with deg_x D<=alpha=1 and leading term x y^beta: at g=1 this is
the audited (10) of all-polar-window-and-effective-root.md (R=D there);
at g>=2 it is the polynomial primitive root of `delta-three-maximal-
face-classification.md` ("Polynomial primitive root"), audited
CONDITIONAL-PASS at face scope (Delta=3, hypotheses listed in
ESTABLISHED). Hence D = x C(y)+B(y), C monic of degree beta, B in C[y],
deg B<=beta (the rectangle), with the rational inverse y=1/w,
x=(D-B(1/w))/C(1/w) ("Exactly when the chart (D,1/y) is birational",
proved in full there; that section states explicitly that this is a
function-field statement and not a polynomiality claim for the
transforms, and nothing below infers descent from it). Write
D(0,0)=B(0)=b_0 and use the chart

    r = D - b_0 = x C(y) + B(y) - b_0,   w = 1/y,
    Ct(w) = w^beta C(1/w), Ct(0)=1,   Bt(w) = w^beta (B(1/w)-b_0),
    x = (r w^beta - Bt(w)) / Ct(w),      y = 1/w.                  (1)

Replacing B by B-b_0 is the automorphism r -> r-b_0 of C[r,w]; below
B(0)=0 is assumed and B means B-b_0. Let mu=ord_{y=0} C and C=y^mu C_0(y),
C_0(0)!=0 (so C_0=1 iff C=y^beta, and then mu=beta). Since C(x,y)=C(r,w)
(alpha=1), the literal transforms F=P(x(r,w),1/w), G=Q(x(r,w),1/w) are
rational functions of (r,w), and the three statements of item (d) are:

(B) AMBIENT (Laurent) membership: F in C[r,w,w^(-1)]. By Theorem 1(i)
    this holds for every P in C[x,y] iff C_0=1; for C_0=1 the image of a
    single monomial is x^a y^b -> w^(-b) (r w^beta - Bt(w))^a, whose
    support is NOT a cone: P=x gives r w^3 + c w^2 at d=4.
(S) SHIFTED coefficient constraints: which F in C[r,w] are images of
    some P in C[x,y] (section 5, the Taylor criterion (7)).
(A) DESCENT: F in C[r,w] AND F is the image of P in C[x,y], i.e.
    P in A := C[x,y] cap C[r,w]. Only (A) is descent in the sense of
    AGENTS.md and R3: (A) is (S) together with F in C[r,w]; (B) is a
    necessary condition that says nothing about poles along w=0.

## 2. Theorem 1: valuative description of the descent ring

**Theorem 1.** With (1) and C=y^mu C_0(y) as above:

(i) C[x,y] cap C[r,w,w^(-1)] = C[x C_0(y), y]. In particular the whole
    of C[x,y] is Laurent in the chart iff C_0=1.

(ii) Let v_0 be the w-adic valuation of C(r,w)=C(x,y) (order along the
    divisor E_0={w=0} of the (r,w)-plane). Put u=1/y and x'=r u^mu.
    Then v_0 is the monomial valuation of C(x',u) with weights
    v_0(x')=mu, v_0(u)=1, and

        A = C[x,y] cap C[r,w] = { P in C[x C_0(y), y] : v_0(P) >= 0 }.

(iii) Equivalently, P in C[x,y] descends iff (a) C_0(y)^a divides the
    x^a-coefficient P_a(y) of P for every a, and (b) v_0(P)>=0. Condition
    (a) is regularity along the divisors {w=w_0}, Ct(w_0)=0 (the
    rational unit 1/Ct(w) of the review's first gap); (b) is regularity
    along {w=0}. No other divisor of the (r,w)-plane imposes a condition.

**Proof.** (i) C[r,w,w^(-1)] = C[r,y,y^(-1)] = C[xC(y)+B(y),y,y^(-1)]
= C[xC(y),y,y^(-1)] = C[x y^mu C_0(y), y, y^(-1)] = C[x C_0(y), y, y^(-1)],
the last two steps subtracting B(y) and multiplying by the unit y^(-mu).
An element of this ring is uniquely sum_a g_a(y) C_0(y)^a x^a with g_a in
C[y,y^(-1)] (the powers of x are C(y)-linearly independent). It lies in
C[x,y] iff g_a C_0^a in C[y] for every a, iff g_a in C[y], because
C_0(0)!=0 cannot cancel a pole of g_a at y=0. Hence the intersection is
C[x C_0(y), y].

(ii) C[r,w] = C[r,w,w^(-1)] cap {v_0>=0}, since an element sum_k g_k(r)w^k
of C[r,w,w^(-1)] has v_0 = min{k : g_k!=0}. Intersecting with C[x,y] and
using (i) gives the displayed description of A. For the monomial claim:
x'^i u^j = r^i w^(mu i+j), so for a finite sum f=sum c_{ij} x'^i u^j the
coefficient of w^n in f is sum_{mu i+j=n} c_{ij} r^i, which is nonzero as
soon as one c_{ij} with mu i+j=n is nonzero (distinct i give distinct
powers of r). Hence v_0(f)=min{mu i+j : c_{ij}!=0}, and v_0 is the
monomial valuation on C(x',u)=C(r,w). Since x C_0(y) = (r - B(y)) y^(-mu)
= x' - u^mu B(1/u), the ring C[xC_0(y),y] sits inside C[x',u,u^(-1)] and
v_0 is computed there monomially.

(iii) is (ii) written out: (a) is membership in C[x C_0(y), y] by the
uniqueness in (i). The divisors of the (r,w)-plane along which some
element of C[x,y] has a pole are exactly {w=0} (where y=1/w has a pole)
and {w=w_0} with Ct(w_0)=0 (where x has a pole of order the multiplicity
of w_0 in Ct, the numerator r w_0^beta - Bt(w_0) being a nonconstant
polynomial in r as w_0!=0); along every other prime divisor of the
normal surface A^2_{r,w} both x and y are regular, hence so is every
polynomial. QED.

The review's example C(y)=y^4+y has mu=1, C_0=y^3+1, and (i) says the
Laurent image of C[x,y] is C[x(y^3+1),y,y^(-1)]: x itself is not even
Laurent (checker P3: the image of x has denominator 1+w^2 for
C=y^3+y). Sonnet's Lemma 1(i) ("membership in S(B,C) is automatic") is
therefore the C_0=1, B=0 case only.

## 3. Theorem 2: descent of a Keller pair forces C(y)=y^beta (item (b))

**Theorem 2.** Let J_{x,y}(P,Q)=kappa in C^*. If both F and G lie in
C[r,w] (or only in C[r,w,w^(-1)]), then C_0=1, i.e. C(y)=y^beta.

**Proof.** By Theorem 1(i), P,Q in C[X,y] with X=xC_0(y). Write
P=P~(X,y), Q=Q~(X,y) with P~,Q~ polynomials. The chain rule gives
partial_x = C_0(y) partial_X and partial_y = partial_y|_X + x C_0'(y)
partial_X, hence

    kappa = J_{x,y}(P,Q) = C_0(y) J_{X,y}(P~,Q~)(X,y),

with J_{X,y}(P~,Q~) a polynomial in X,y. Substituting X=xC_0(y) back,
C_0(y) divides the constant kappa!=0 in C[x,y], so C_0 is a nonzero
constant; C_0 is monic, so C_0=1. QED. (Checker P4: for random P,Q in
C[x(y^2+1),y] and in the ring of the chart C=y^2(y+1), the Jacobian is
divisible by y^2+1, resp. y+1.)

Consequences for item (b). Descent in the chart (D,1/y) is possible for
a Keller pair only when the x-coefficient of the primitive root is the
pure monomial y^beta. Here C(y) = (A(y)^(1/p))_+ with A(y)=[x^p]P monic
of degree beta p: by the rectangle, P/(x^p y^(beta p)) = 1 + sum_k c_k(x)
y^(-k) with deg_x c_k <= 0, so the x^1-coefficient of the root series
x y^beta (1+sum c_k y^(-k))^(1/p) is y^beta (1+sum c_k(infinity)
y^(-k))^(1/p) = A(y)^(1/p), and its polynomial part is C (the same
identity is recorded as C=(A_p^(1/p))_+ in ggv-literal-chart-corner-
theorem.md). Hence C=y^beta holds whenever the pure edge
[x^p]P=y^(beta p) holds, and the audited record is:

- g>=2 (any alpha=1 corner): [x^p]P=y^(beta p) by horizontal-corner-
  comparison.md (10). So C=y^beta.
- d=4, g=1 (the (1,3) cubic chart): [x^p]P=y^(3p) for every actual Keller
  pair in the literal (1,3) rectangle with p=4m, q=4n, gcd(m,n)=1,
  m,n>1, monic top forms (xy^3)^p, (xy^3)^q, unique signed-strip
  endpoint and [y^(3p-1)]P=0, by the direct regular-corner theorem of
  ggv-literal-chart-corner-theorem.md (only the triple root survives).
  So C=y^3 under those hypotheses.
- alpha=1, g=1 beyond d=4: what horizontal-corner-comparison.md
  section 3 (audited) actually says. With a=A^(1/p), A=[x^p]P, and
  h=[C(y,a):C(y)] the Kummer degree, (9) gives h|p and h| every active
  index r in [2-p,q], so h|gcd(p,q) and h<p when p does not divide q;
  if C!=y^beta then (3) forces tau!=0 and (8) forces a_(1-p)!=0, so
  g=1. The sentence "the h=1 stratum is retained: its character
  condition is vacuous and does not force tau=0" means only that the
  Kummer-character constraint (9) says nothing at h=1; it does not
  assert a stratum with C of simple roots, and my earlier reading
  ("h=1, tau!=0, C with simple roots") was a misreading. Lemma 6 below
  settles h=1 outright: at h=1, C=y^beta. So the strata with
  C!=y^beta at g=1 have 1<h<p, h|gcd(p,q); for those no audited note
  forces C=y^beta, and the ODE (1) alone cannot (control: the h=p family
  of that note's section 4, see "Controls"). By Theorem 2 such a chart
  is never a descent chart; whether the corner theory excludes these
  strata beyond B=16 is the H6/R2 question, not an H4 question.

**Lemma 6 (Kummer degree one forces the pure edge).** Let P,Q in C[x,y]
with J_{x,y}(P,Q)=kappa in C^*, alpha=1, p=deg_x P, A(y)=[x^p]P monic of
degree beta p with beta>=2 and depressed ([y^(beta p-1)]A=0), and let
a=A^(1/p) be the branch with a ~ y^beta at infinity and C=(a)_+ its
polynomial part. If h=[C(y,a):C(y)]=1, then A=y^(beta p) and C=y^beta.

**Proof.** Inputs from horizontal-corner-comparison.md section 1
(audited, "the argument includes h=1"): H=(p/kappa) a b_(1-p) is a
polynomial in C[y] satisfying

    H' - (A'/(pA)) H = 1,                                           (1)

and, by depression and (H/a)'=1/a expanded at infinity,

    H = tau C - y/(beta-1),   tau in C.                             (3)

Step 1: a is a polynomial. h=1 means a in C(y). Since a^p=A in C[y], a
is integral over C[y]; C[y] is a UFD, hence integrally closed in C(y),
so a in C[y]. Then C=(a)_+=a, C is monic of degree beta (the chosen
branch), and A=a^p=C^p.

Step 2: A'/(pA) = p C^(p-1) C'/(p C^p) = C'/C.

Step 3: substitute (3) into (1). H' = tau C' - 1/(beta-1), and
(C'/C) H = tau C' - y C'/((beta-1) C). Hence

    H' - (C'/C) H = ( y C' - C ) / ((beta-1) C),

and (1) reads y C' - C = (beta-1) C, i.e. y C' = beta C. The constant tau
cancels. Writing C = sum_k c_k y^k, the coefficient of y^k in y C' - beta C
is (k-beta) c_k, so c_k=0 for every k!=beta; C monic gives C=y^beta and
A=C^p=y^(beta p). QED.

Remarks. (i) Without depression the same computation gives
(y - k(beta-1)) C' = beta C for the constant k=[y^0](H - tau C + y/(beta-1)),
i.e. C=(y-rho)^beta, a translated pure power; depression makes rho=0
(checker P8, generic non-depressed C at beta=2). (ii) The hypothesis h=1
is used exactly once, in Step 1, to make A a p-th power of a polynomial;
for 1<h<p the ODE (1) with (3) has solutions with C!=y^beta: for p=2M
the section 4 family of the audited note, A=y^(p+2)(y^2-1)^(p-1),
H=(p/2)y(y^2-1), tau=p/2, C=y^3-(1-1/p)y, has h=p, and the pair
(A^k, kp) has the same a and Kummer degree h=p<kp (checker P8 at
p=2,4,6: (1) and (3) hold, A is not a d-th power for any d|p, d>1). The
lemma therefore closes h=1 only. (iii) Lemma 6 is an ODE statement about
the top x-row of P; it does not use the chart, the ring A, or any
perfect-power inference on a lower row.

So the answer to "prove or refute C(y)=y^beta for the actual corners" is:
proved for g>=2 (by (10)), at d=4 under the hypotheses of the literal-
chart corner theorem, and at g=1 whenever h=1 (Lemma 6); open for g=1,
1<h<p, h|gcd(p,q) beyond d=4 (at d=4 these are h in {2,4}, excluded by
the literal-chart corner theorem). In the open case the alternative is
not "handle the rational unit 1/Ct(w)" but "no Keller pair descends
there" (the chart is Laurent at best, as for alpha>1). Repair 2 asked
whether "descent forces C=y^beta" becomes unconditional at alpha=1,
g=1: it does not; the reviewer's derivation stops at Step 1 for h>1.

## 4. Theorem 3: the generating set of the descent ring

**Theorem 3.** With (1), B(0)=0, mu=ord_{y=0}C, C=y^mu C_0(y):

    A = C[x,y] cap C[r,w] = C[g_0, g_1, ..., g_mu],

    g_k = r w^k - [ w^k B(1/w) ]_{>=0}      (k=0,...,mu),               (2)

where [f]_{>=0} is the part of the Laurent polynomial f with nonnegative
w-exponents. In original coordinates

    g_k = x C_0(y) y^(mu-k) + [ y^(-k) B(y) ]_{>0},                     (3)

[h]_{>0} the part with positive y-exponents. In particular:

- if mu=0 (C(0)!=0): A=C[r], and (Theorem 2) no Keller pair descends;
- if C=y^beta: mu=beta and g_k = x y^(beta-k) + [y^(-k)B(y)]_{>0},
  k=0..beta; these are beta+1 generators, x-linear, with top
  x-coefficients y^beta, y^(beta-1), ..., 1;
- at d=4 (beta=3, C=y^3, B=-cy): g_0=r, g_1=rw+c, g_2=w(c+rw),
  g_3=w^2(c+rw), i.e. r, xy^2, xy, x: the ring A of descent-versus-
  boundary-cusp.md, item (a) of the TERMINAL CLAIM (checker P1).

**Proof.** By Theorem 1, A = { P in C[X,y] : v_0(P)>=0 } with X=xC_0(y),
r = X y^mu + B(y), x' = r u^mu = X + u^mu B(1/u), u=1/y, and v_0 monomial
in (x',u) with weights (mu,1). Note u^mu B(1/u) is a Laurent polynomial
in u (deg B may exceed mu), so C[X,y] subset C[x',u,u^(-1)].

Step 1: the g_k lie in A. From (3), g_k = X y^(mu-k) + [y^(-k)B]_{>0} is
in C[X,y]. In (x',u): X y^(mu-k) = (x' - u^mu B(1/u)) u^(k-mu)
= x' u^(k-mu) - u^k B(1/u), and u^k B(1/u) = y^(-k)B(y); hence

    g_k = x' u^(k-mu) - [ y^(-k)B(y) ]_{<=0} ,

where [.]_{<=0} collects the y-exponents <=0, i.e. the u-exponents >=0.
The first term has weight mu+(k-mu)=k>=0, the second has weight >=0, so
v_0(g_k)>=0 and g_k in A. Written in (r,w) the same computation gives
(2): X y^(mu-k) = r w^k - w^k B(1/w), so g_k = r w^k - w^k B(1/w)
+ [w^k B(1/w)]_{<0} = r w^k - [w^k B(1/w)]_{>=0}.

Step 2: degree bound. Let P in A have X-degree a with top coefficient
P_a(y) (so P = P_a(y) X^a + lower X-powers). Substituting X = x' -
u^mu B(1/u), the x'^a-coefficient of P is exactly P_a(u^(-1)), and
v_0(P)>=0 forces every monomial u^(-b) of it to satisfy mu a - b >= 0:
deg_y P_a <= mu a. (This is the cone condition of the review's oracle,
but on the TOP X-row only; lower rows are shifted.)

Step 3: induction on a=deg_X P. If a=0, P=P_0(y) and v_0(P_0)=-deg P_0,
so P is a constant. If a>=1, every monomial y^e of P_a with e<=mu a is
y^(s_1+...+s_a) with 0<=s_i<=mu, and the product g_{mu-s_1}...g_{mu-s_a}
has X-degree a with top coefficient y^(s_1+...+s_a) by (3). Subtracting
the matching combination leaves an element of A of X-degree <a, which
lies in C[g_0..g_mu] by induction. Hence A = C[g_0,...,g_mu]. QED.

Remarks. (1) The generators are x-linear; A has Krull dimension 2, so the
mu+1 generators satisfy relations (at d=4: g_1 g_3 = g_2^2 and
g_0 g_3 = g_1 g_2 - c g_2; the checker compares dimensions, not a
presentation). (2) The subtraction in Step 3 does not raise the y-degree:
deg_y (g_{mu-s_1}...g_{mu-s_a}) = s_1+...+s_a + a deg C_0, so A cap
{deg_X<=a, deg_y<=b} is spanned by the products in the same box. This is
what the checker tests (P2, P3, P4, P5): the dimension of the descent
space in a box, computed as the kernel of the linear conditions
"numerator divisible by Ct(w)^amax w^bmax" from (1) alone, equals the rank
of the products of generators in the box, at d=4 (boxes (2,7), (3,9)),
at C=y^3+y, at C=y^2(y+1), at beta=3 with B=by^2+cy and at beta=4 with
B=-cy^2+by. (3) The rule (2) is the requested rule "producing r, rw,
w^k(c+rw) from beta, C, B": r w^k corrected by the polynomial part of
w^k B(1/w), for k up to the order of C at y=0. (4) When B has several
monomials the ring differs from the ring of the leading monomial of B
(checker P5: r descends in its own chart and not in the chart with B
replaced by by^2), so the "pure-top" shift is not a valid substitute;
this is the precise content of Sonnet's section 6 falsifier.

## 5. The shifted coefficient constraints (item (d), statement (S))

**Proposition 4 (Taylor criterion, C=y^beta).** F in C[r,w] is the image
of some P in C[x,y] iff for every a>=0 the Laurent polynomial
(partial_r^a F)(B(1/w), w) has no w-exponent above beta a:

    deg_w (partial_r^a F)(B(1/w),w) <= beta a     for all a>=0.          (7)

**Proof.** With x = w^beta (r - B(1/w)), Taylor expansion of F in r around
r=B(1/w) gives F = sum_a (1/a!) (partial_r^a F)(B(1/w),w) w^(-beta a) x^a,
so the x^a-coefficient of the candidate P is P_a(y) = (1/a!) y^(beta a)
(partial_r^a F)(B(y),1/y), a Laurent polynomial in y; P in C[x,y] iff each
P_a in C[y] iff (7). QED. (Checker P6: agreement with the substitution
oracle on 30 random F, 14 of which descend.) The constraints (7) are
linear in the coefficients of F and mix its rows: this is the "shift"
that no support condition on F captures.

## 6. Corollary 5: the audited d=4 descents are "F,G in A" (item (a))

Let alpha=1, C=y^beta (so C_0=1, mu=beta, A=C[g_0..g_beta]) and let
R=(P^(g/p))_+ with P,Q integral over C[x,R] (all-polar-window-and-
effective-root.md (12),(13), audited, general front-end scope).

**Corollary 5.** If v_0(R)>=0 (R regular along w=0), then F,G in C[r,w],
equivalently P,Q in A. Proof: x = r w^beta - Bt(w) in C[r,w] (deg B<=beta),
so v_0(x)>=0; with v_0(R)>=0 the valuation ring of v_0 contains C[x,R],
is integrally closed (a valuation ring is integrally closed in its
fraction field: if z^N + s_1 z^(N-1) + ... + s_N = 0 with v(s_i)>=0 and
v(z)<0, the term z^N has valuation N v(z), strictly below every other
term, contradiction; this is the content of the Sonnet Lemma 2 as
accepted by controller-uniform/reviews/h4-sonnet.md, restated here so
that nothing rests on the unreviewed note), and contains the integral
elements P,Q: v_0(F),v_0(G)>=0. By Theorem 1(i) with C_0=1, F,G are in
C[r,w,w^(-1)], hence in C[r,w] by Theorem 1(ii). QED.

The two audited instances at d=4 (beta=3, B=-cy):
- g=1 (the cubic, triple-root chart; C=y^3 by the direct regular-corner
  theorem of ggv-literal-chart-corner-theorem.md for an actual Keller
  pair in the literal (1,3) rectangle with p=4m, q=4n, gcd(m,n)=1,
  m,n>1, monic top forms, unique signed-strip endpoint and
  [y^(3p-1)]P=0): R=D=r+b_0, so v_0(R)=0 with no computation; Corollary
  5 gives P,Q in A. This is the "g=1 integrality" of PLAN.md, derived
  from the audited (12),(13); docs/hard-blockers-20260914.md is not a
  proof source and is not used.
- g=2 Type I (C=y^3 automatic by horizontal-corner (10)): R by (6),(7) of
  g2-delta2-higher-root-reduction.md is r-polynomial plus a/w; the
  audited a=0 (type-one-pole-exclusion-moving-chart.md, even p) gives
  v_0(R)>=0 and Corollary 5 is exactly section 5 of g2-delta2, now with
  the ring named: F,G in A=C[r, rw+c, w(c+rw), w^2(c+rw)].

Uniform reading of H4 at alpha=1: the descent ring is always (2); F,G lie
in it as soon as C=y^beta and R is regular along w=0. At g=1 the second
condition is automatic (R=r+b_0); at g>=2 it is the per-corner pole
question and the first condition is automatic. What Corollary 5 does not
give: deg_r F=p with r-leading coefficient 1 needs [x^p]P=y^(beta p) (the
r^p coefficient is w^(beta p)[x^p]P(1/w)); this is the pure edge, not a
consequence of C=y^beta by elementary means, and is cited where needed.

## 7. What the alpha>1 charts violate (item (c))

For alpha>1 the map (x,y)->(D,1/y) has field degree alpha
([C(x,y):C(D,y)]=alpha, delta-three "Exactly when the chart (D,1/y) is
birational", proved in full there): C[D,1/y] has the proper fraction
field C(D,y) of index alpha in C(x,y), so (A), membership of P in a
polynomial ring in birational coordinates, is not available in the
coordinates (D,1/y), and descent has to be stated on a cover. The live
construction is the pure cover chart x=r w^5, y=w^(-3) of alpha-greater-
than-one-cover-chart-test.md (section 2; B=0, a 3-fold cover). Sonnet's
Lemma 1, accepted for s=0 by controller-uniform/reviews/h4-sonnet.md,
gives the image of C[x,y] as the semigroup algebra of

    S = {(i,j) : i>=0, j<=5i, i+j = 0 mod 3},   x^a y^b -> r^a w^(5a-3b),

and the descent ring of that chart is C[S cap {j>=0}] = C[x^a y^b :
3b<=5a]. What the Type II pair violates is ord_w>=0: the compulsory face
term (a,b)=(0,p/2) of P with coefficient (-4c^3)^(p/2) maps to
w^(-3p/2), and the monomial map is injective on exponents, so

    F in C[S cap {j >= -3p/2}],  G in C[S cap {j >= -3q/2}],
    J_{r,w}(F,G) = -3 kappa w,

with nonzero coefficients at the bottom rows (alpha-greater-than-one-
cover-chart-test.md, "Compulsory poles"; scope g=2, even p, the d=6
corner A_0=(18,30)). This is H5 as a Laurent system with the stated
support cone; the strong-descent subring C[S ∩ {j >= 0}] exists, but the
actual Type II transforms and R itself are outside it (ord_w R = -3,
checker P7), so v_w(R) < 0 and the valuation-ring bridge of Corollary 5
cannot be applied (wording corrected at integration, from the re-review).
For the d=4 symplectic chart u=xy^2, v=1/y (g2-delta2 section 6, the
Type II statement) the same statement reads: x=uv^2, y=v^(-1), so
x^a y^b -> u^a v^(2a-b) and the ambient image of C[x,y] is the semigroup
algebra C[u^i v^j : i>=0, j<=2i], unbounded below in j; the strong-
descent subring (the image intersected with C[u,v]) is C[u^i v^j :
0<=j<=2i]; and R=-4c^3/v+H with H polynomial violates the latter by the
single term (i,j)=(0,-1) (checker P7: the monomial map, the two
semigroups, and y^b -> v^(-b) outside the subring). That corner is
excluded as a live case by the scope correction of the cover-chart note
and is quoted only as the shape.

## 8. First gap

Theorems 1-3, Proposition 4, Corollary 5 and Lemma 6 have no gap: the
descent ring of every chart (D-b_0,1/y) is C[g_0..g_mu] with g_k of (2),
for arbitrary monic C and arbitrary B, by elementary commutative
algebra, and the checker's independent kernel computation agrees at
five charts; at Kummer degree h=1 the pure edge follows from the
audited (1), (3) by Lemma 6.

The first unsupported step for blocker H4 as stated in PLAN.md ("descent
in every adapted chart") is: for alpha=1, g=1 corners beyond d=4 with
Kummer degree 1<h<p, h|gcd(p,q), it is not known that C(y)=y^beta. The
repair asked whether Lemma 6 closes this gap: it does not. The
derivation goes through exactly at h=1 (a rational, hence polynomial,
A=C^p) and stops at Step 1 for h>1, where A is only a (p/h)-th power of
a polynomial A_1 with a=A_1^(1/h), and the ODE (1) with (3) admits
non-pure solutions (the h=p family of horizontal-corner-comparison.md
section 4, Controls). What remains is therefore the corner-theory
statement that no actual Keller pair of an alpha=1, g=1 corner beyond
d=4 has 1<h<p; at d=4 this is the literal-chart corner theorem (h in
{2,4} excluded with the triple root). Theorem 2 turns this into the
same dichotomy as before: either the corner theory (R2, GGV beyond B=16,
the H6 gap) forces the pure edge [x^p]P=y^(beta p), and then descent is
automatic at g=1 by Corollary 5, or it does not, and then the chart is
not a descent chart for any Keller pair; whether the corner is then a
Laurent two-row system like H5 is not asserted (Theorem 2 rules out both
transformed Keller components being Laurent in the alpha=1, C != y^beta
case; corrected at integration, from the re-review: the nonpure case is
excluded from descent, not reclassified). There is no third case in which "the
rational unit 1/Ct(w)" has to be handled by a polynomial descent ring:
Theorem 1(i) shows the unit removes x from the Laurent image altogether.
For g>=2 the remaining per-corner input is v_0(R)>=0, proved at d=4 Type
I and open elsewhere (not an H4 statement; it is the pole question of
the corner).

## 9. Controls

| Control | Effect on this note |
|---|---|
| Abhyankar C=x^2y(y+1)^3, D=xy(y+1), dC^dD=C dx^dy | Theorems 1, 3 use no Jacobian; Theorem 2 uses only that kappa is a nonzero constant and concludes C_0 constant, not a power. Lemma 6 does conclude A=y^(beta p), but its perfect-power content is the HYPOTHESIS h=1 (A=C^p by Step 1) and the equation (1) is derived from the constant Jacobian; the control has J(C,D)=C, not a constant, and its top row A=[x^2]C=y(y+1)^3 (p=2, beta=2) is not a square, h=2, so both hypotheses fail and Lemma 6 says nothing about it (P7, P8). |
| Automorphism P=x+y^n, Q=y+P^k | J=1 but the pure-chart image of P is r w^beta + w^(-n): polynomial pair is not descended pair; consistent with Theorem 3 (y^n is not in A). Checker P7 at n=2. |
| Jacobian-zero compositions R^6+1, R^9+R^8 | Lie in A whenever R does (A is a ring); Theorems 1-3 are silent on kappa; expected. |
| Review's oracle P=x at d=4 | Image cw^2+rw^3 = g_3: inside A, outside S(3,1): A is not a semigroup algebra (Theorem 3). |
| Sonnet's section 6 falsifier xy^3 versus xy^3-cy | xy^3 has v_0=-1 (its top X-row passes Step 2 but the lower row fails (7)); xy^3-cy=g_0. Both decided by Theorem 3, checker P2. |
| Synthetic C=y^3+y, C=y^2(y+1) | Theorem 1(i) removes x from the Laurent image; A=C[r,rw+c] resp. C[g_0,g_1,g_2]; Jacobians of descended elements divisible by C_0 resp. y+1 (P3, P4). |
| Type II cover chart x=r w^5, y=w^(-3) (reviewer's remark) | The compulsory negative row (0,p/2) of P maps to w^(-3p/2) and R has ord_w R=-3 (P7), so v_0(R)<0: the valuation-ring bridge of Corollary 5 has no hypothesis to start from and cannot yield descent there; the Laurent statement of section 7 is all that holds. |
| Kummer h=p family A=y^(p+2)(y^2-1)^(p-1), H=(p/2)y(y^2-1) (horizontal-corner-comparison.md section 4) | Satisfies (1) and (3) with tau=p/2 and C=y^3-(1-1/p)y != y^3, and A is not a d-th power for any d\|p, d>1 (P8 at p=2,4,6). Shows Lemma 6 uses h=1 (Step 1) and cannot be extended to h>1 by the ODE alone; it is not a Keller pair (rational Q with affine poles, as that note records). |
| Completion f+alpha w, finite-row family, (32,48), extreme-row | Row-system controls of R4/R5; not engaged by a statement about the descent ring. |
