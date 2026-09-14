# T4(b): chart-polygon consequences for the literal (1,4) and (1,5) charts

Reviewed twice 14 September (GPT Luna, max effort; logs `controller-uniform/reviews/t4b-sonnet.md` FAIL on unstated descent and an unproved lower-branch w-bound, repaired; `t4b-repaired.md` CONDITIONAL-PASS): CONDITIONAL on the literal chart having C(y) = y^beta and B(y) = -c y, on F, G in A (descent), on the selected single-root branch with a common lambda_0 and compatible face normalization, and, for the (1,5) lower corner, on the support inequalities 3a - b <= 3m, a <= 6m (and the Q analogue), which T2's tables do not prove for the complete pair; the chart map, monomial expansion, Jacobian, total-degree row bound, ordinary-corner depths, the forced-antidiagonal theorem and the (2,3) lattice counts PROVED IN FULL under those hypotheses; the second lower-edge forcing computation OPEN. Not a statement about an actual Keller pair.

14 September 2026. Worker packet on technical package T4(b) (`PLAN.md`
section 4, "T4. Finite systems for the next charts (feeds H5 and H3)"),
slug `t4b-chart-polygon-14-15`, model Sonnet. **CONDITIONAL: on polynomial
descent (F,G in A = C[x,y] cap C[r,w], i.e. P,Q not merely satisfying the
rectangle bound but actually chart-polynomial -- see the Hypothesis in
section 4) and on the single-root, shared-scalar branch of section 3 (see
the Hypothesis in section 3), matching the conditional scope of
chart-polygon-consequences.md at beta=3. No exclusion is claimed and no
status of section 2/3 is promoted. JC2 remains OPEN.** Checker:
`check_t4b_chart_polygon_14_15.py` (independent construction from the
chart-map definitions, not from the closed-form claims of this note; runs
under a minute).

**Repaired 14 September** (Sonnet, repair packet, after GPT Luna review
verdict FAIL): (1) section 4's row/vanishing statements now carry an
explicit descent hypothesis F,G in A (previously used silently); the
note's status is downgraded from AUTHOR PROOF to CONDITIONAL accordingly.
(2) Section 5's lower-branch bound deg_w F=15m (and deg_w G=15n) is no
longer inferred from the top form H alone; a new section 5.1 proves it
from the corner's OTHER supporting half-plane (direction (3,-1):
3a-b<=3m, a<=6m on the original exponents, and the Q analogue with n),
and exhibits the monomial x^4 y^4 (beta=5, m=1) that satisfies the
rectangle bound alone but violates the half-plane bound and produces a
w-row (w^16) above the naive bound 15m -- exactly the reviewer's
counterexample, now explained rather than excluded by fiat. (3) Section 3
now states the single-root, shared-scalar branch as an explicit
Hypothesis, not an unstated choice; section 6.2 is annotated accordingly.
(4) Checker: new Part G checks the half-plane-bound supremum by direct
lattice enumeration and reproduces the x^4 y^4 counterexample row from
the chart-map definition. No other change; sections 1, 2, 6.1, 7 and the
Controls are unchanged in substance.

```
TERMINAL CLAIM: the analogue of chart-polygon-consequences.md for the
literal charts of the (1,4) and (1,5) corners of ggv-corner-tables-
beyond-table-two.md: the chart map, chart total degree = corner weight,
the leading forms (from that note's tables), the w-depths, the row
bounds, the forced slices, and the smallest (m,n) chart system written
explicitly with its parameter count; every statement proved from the
chart map and the corner data, CONDITIONAL on F,G in A (polynomial
descent, section 4) and on the single-root shared-scalar branch
(section 3); every finite check an instance. No exclusion claimed.

ESTABLISHED (used, all audited): the chart-degree identity
deg_(r,w) Fchart = v_(beta+1,-1)(P) for the alpha=1 chart r=xC(y)+B(y),
w=1/y (ggv-corner-tables-beyond-table-two.md, "Alpha=1, ordinary
degree"); the (1,4) d=5 corner A0=(5,20), direction (5,-1) (ordinary),
face R=x*p(xy^5), deg p=4, and its quartic multiplicity-partition table;
the (1,5) d=6 corners A0=(6,30) direction (6,-1) (ordinary, quintic
top-corner face table) and A0=(6,15) direction (3,-1) (NOT ordinary;
ordinary leading form is the monomial c*r^6*w^15, degree 21, quintic
lower-corner face table and "Leading-form input table") (same note); the
descent-ring generating-set theorem for D=xC(y)+B(y), C monic of degree
beta (h4-uniform-descent-support-opus-20260914.md, "Theorem 3: the
generating set of the descent ring", A=C[g_0,...,g_mu],
g_k=r*w^k-[w^k*B(1/w)]_{>=0}), and the Taylor criterion for which F in
C[r,w] are chart images (same note, "Proposition 4"); the method of
chart-polygon-consequences.md sections 1-4 (total degree = weight,
leading forms, forced top rows via the descent divisibility mechanism,
top-down row proportionality), reused here with 3 -> beta, 4 -> beta+1,
and re-derived in full below rather than assumed, because that note's
own proof of the forced-row mechanism is stated only for beta=3.
Whether C(y)=y^beta actually holds at these corners for an actual Keller
pair is OPEN beyond d=4 (h4-uniform-descent-support-opus-20260914.md,
"First gap"; H6/R2 question); this packet treats C=y^beta and a linear
B as the definition of "the literal (1,4)/(1,5) chart" (matching the
audited (1,3) chart's own shape) and derives finite-system consequences
of that hypothesis, exactly mirroring the conditional scope of
chart-polygon-consequences.md itself.

FIRST GAP: whether an actual Keller pair descends to this chart at all
(the H4/H6 question above) is not addressed; within the chart, the
forced-slice computation is carried out only for the two ordinary
corners (beta=4 and beta=5-top); for the (1,5) lower corner (A0=(6,15))
only the single-point top slice is pinned, because the second forcing
would need the OTHER edge of that corner's Newton polygon
((m+k,3k), 0<=k<=5m, from the quintic lower-corner face table), whose
row structure is not built here.

FALSIFIER: a monomial x^a y^b whose chart-image top-degree term is not
r^a w^(beta a - b) at beta=4 or 5 (checker Part A); a face from the T2
tables whose transported leading form is not the stated H^m (checker
Part B); a chart Jacobian for beta=4 or 5 whose w-power is not beta-2
(checker Part C); a descent-ring generator g_k that fails to lie in
C[x,y] or whose (r,w)-form disagrees with the closed formula (checker
Part D); an admissible perturbation of the top face (any monomial with
chart weight strictly below the corner weight) that changes one of the
forced antidiagonal coefficients (checker Part E) -- this is the exact
control the (1,3) note itself needed and did not state explicitly.

FORBIDDEN INFERENCES: finite computation is not a universal proof (every
claim below is either an identity checked at all listed (beta,m) or an
elementary proof valid for every beta,m,n); C(y)=y^beta is a chart
hypothesis, not proved for these corners (H4/H6); "ordinary = primitive"
is false for the (1,5) lower corner and is not assumed there; a forced
coefficient is not a Keller-pair existence claim; no promotion of any
status in section 2/3 of PLAN.md; F,G satisfying the (beta+1,-1)-rectangle
bound does NOT by itself put F,G in C[r,w] (descent must be stated,
section 4's Hypothesis) -- repaired, previously used silently (Luna
review, item 1); deg_w F = D'm does NOT follow from the top form H alone
when D' is not beta -- a lower-total-degree monomial can carry a larger
w-exponent unless the (3,-1) half-plane bound is used or all rows are
retained (section 5.1) -- repaired, previously inferred from H alone
(Luna review, item 2); the leading form R^m with one shared scalar
lambda_0 across the m-fold product is a normalization choice (the source
factorization carries independent nonzero scalars in general), not a
proved consequence of the T2 tables -- repaired, now an explicit
Hypothesis (section 3, Luna review, item 3).

CHECK: check_t4b_chart_polygon_14_15.py builds the chart map from its
own definition (not from this note's closed forms), substitutes the T2
face polynomials, and independently re-derives every closed form
(leading forms, Jacobian weight, generators, forced antidiagonal,
parameter counts) by direct SymPy expansion; predictions stated in its
header; under a minute; no Groebner basis, no run over 60 s. New Part G
(this repair) enumerates the (a,b)-lattice under the half-plane bound to
recompute its supremum 15m independently of section 5.1's algebra, and
recomputes the chart image of x^4 y^4 (beta=5) from the chart-map
definition to reproduce the reviewer's w^16 counterexample row.
```

## 1. The chart map for beta = 4 and beta = 5

Fix alpha=1 and a monic C(y)=y^beta (the pure-monomial case C_0=1 of
h4-uniform-descent-support-opus-20260914.md, "Theorem 1"). The chart of
an adapted corner is

    r = x*y^beta + B(y),   w = 1/y,   B in C[y], deg B <= beta, B(0)=0,
    x = r*w^beta - Bt(w),  Bt(w) = w^beta*B(1/w)   (deg_w Bt <= beta-1),

the beta=3 case of which, with B=-c*y, is exactly r=x*y^3-c*y,
w=1/y, x=w^2(c+r*w) of chart-polygon-consequences.md section 1. For
beta=4 and beta=5 the identical formulas apply verbatim with beta
replaced; throughout, the worked instance uses the single-monomial
correction B(y) = -c*y (deg B=1<=beta), matching the audited (1,3)
choice, so that

    x = w^(beta-1)*(r*w + c).                                          (1)

This is a genuine hypothesis on which polynomial P this chart applies to
(only P with x-coefficient exactly y^beta and this specific linear B);
whether an actual Keller pair at these corners has this shape is the
open H4/H6 question recorded above, not resolved here.

## 2. Chart total degree equals the corner weight (PROVED HERE, general beta)

**Claim.** For a monomial x^a y^b, (1) gives

    x^a y^b = w^(a(beta-1)-b) * (t+c)^a,   t := r*w,                    (2)

a single power of w times a polynomial in t of degree a. Consequently
the top total-(r,w)-degree term of its chart image is r^a w^(beta*a-b)
(the i=a term of (t+c)^a), of total degree (beta+1)*a - b =
v_(beta+1,-1)(x^a y^b); for P with every monomial satisfying
v_(beta+1,-1) <= p (the rectangle bound of the corner), deg_(r,w) Fchart
= p and the leading form is the chart image of the (beta+1,-1)-face,
term by term.

**Proof.** x^a = w^(a(beta-1))(t+c)^a from (1); y^b=w^(-b). Multiply.
Expanding (t+c)^a = sum_(i=0)^a C(a,i) c^(a-i) t^i gives r-power i and
w-power a(beta-1)-b+i, total degree a(beta-1)-b+2i, maximized uniquely
at i=a with value a(beta-1)-b+2a=(beta+1)a-b. Since every monomial's top
term has degree <= p (support constraint) and every one of its i<a
terms has strictly smaller degree (by 2(a-i)), every term of Fchart has
degree <= p, so deg Fchart <= p, with equality and the stated leading
form realized at the top face (checker Part A: verified for beta=3,4,5
on the full monomial grid 0<=a<=3, 0<=b<=4*beta+2). This is precisely
the general statement of ggv-corner-tables-beyond-table-two.md,
"Alpha=1, ordinary degree", specialized to C=y^beta, B=-c*y, and
re-derived here in the (t,w) form (2) that section 6 below uses.

## 3. Leading forms at the (1,4) and (1,5) corners

**Hypothesis (single-root, shared-scalar branch).** ggv-corner-tables-
beyond-table-two.md's quartic and quintic face tables list several
multiplicity partitions of the face polynomial R (a product of distinct
linear-in-Z factors with independent nonzero scalars is possible for
every partition other than the top one); what follows uses only the
partition "(beta)" (a single root, full multiplicity beta) and, for
general GGV exponent m, takes R^m literally, i.e. every one of the m
factors carries the SAME scalar lambda_0. This is a restriction, stated
here and not derived: the source factorization of P's leading term is
not shown to force a single shared scalar across the m copies (repair of
Luna review item 3; the alternative, not carried out here, is to list
every permitted partition of the T2 tables and track its own,
generally distinct, scalars). Sections 3, 6.2 and 7 are conditional on
this Hypothesis; the (1,3) chart's own forced triple root is the
beta=3 instance of the same restriction, not a proof that it holds in
general.

From ggv-corner-tables-beyond-table-two.md's tables, using the
single-root stratum of each face family (partition "(beta)", listed
first in each table, unconstrained by any parameter equation -- the
direct analogue of the (1,3) chart's forced triple root):

- **(1,4), d=5, A0=(5,20), direction (5,-1) (ordinary).** Face
  R=x*(x*y^5-lambda_0)^4 (quartic face table row "(4)": p(Z)=(Z-1)^4,
  rescaled). Applying (2) term by term to R^m = x^m(x*y^5-lambda_0)^(4m)
  gives, by the same substitution as section 2,

      Fchart^top = H^m,   H := r*(r-lambda_0*w)^4,   deg_(r,w) H = 5.

- **(1,5), d=6, A0=(6,30), direction (6,-1) (ordinary).** Face
  R=x*(x*y^6-lambda_0)^5 (quintic top-corner face table row "(5)").
  Same computation:

      Fchart^top = H^m,   H := r*(r-lambda_0*w)^5,   deg_(r,w) H = 6.

- **(1,5), d=6, A0=(6,15), direction (3,-1) (NOT ordinary).** The face
  R has support (1+k,3k), 0<=k<=5 (quintic lower-corner face table);
  under the (6,-1)-ordinary weight, v_(6,-1)(m+k,3k) = 6m+3k (m=1
  unscaled), strictly increasing in k and maximized uniquely at k=5,
  i.e. at the single lattice point (6,15). Hence the ordinary chart
  leading form of R^m is the single monomial c_0^m*x^(6m)*y^(15m), and

      Fchart^top = c_0^m * r^(6m) * w^(15m),   deg_(r,w) = 21*m,

  matching the note's own "H=c*r^6*w^15, degree 21" (checker Part B
  reconstructs both quartic/quintic top-corner forms and this monomial
  form directly from the T2 face polynomials for m=1,2, not from this
  note's closed formulas).

Corner weight D (total chart degree at m=1) is therefore D=5 for (1,4),
D=6 for (1,5)-top, D=21 for (1,5)-lower; p=D*m, q=D*n for a pair with
GGV exponents (m,n), gcd(m,n)=1.

## 4. The chart Jacobian and the single nonzero row (PROVED HERE, general beta)

**Claim.** J_(x,y)(r,w) = -y^(beta-2), hence for J_(x,y)(P,Q)=kappa in
C^*, J_(r,w)(Fchart,Gchart) = -kappa*w^(beta-2).

**Proof.** r_x=y^beta, r_y=B'(y)+beta*x*y^(beta-1), w_x=0, w_y=-y^(-2).
J_(x,y)(r,w)=r_x*w_y-r_y*w_x = -y^(beta-2)-0 = -y^(beta-2) (checker Part
C, symbolic in x,y for beta=3,4,5, and via B=-c*y so the x*y^(beta-1)
term drops out of the final answer as shown). Since F(r,w)=P(x,y),
G(r,w)=Q(x,y), the chain rule gives J_(x,y)(P,Q) =
J_(r,w)(F,G)*J_(x,y)(r,w), hence J_(r,w)(F,G) = kappa/J_(x,y)(r,w) =
-kappa*w^(beta-2). For beta=3 this is -kappa*w, the (1,3) chart's own
identity; for beta=4 it is -kappa*w^2; for beta=5, -kappa*w^3.

**Hypothesis (descent).** Section 2 shows that a monomial x^a y^b maps,
under the substitution (1), to the Laurent monomial-times-polynomial
w^(a(beta-1)-b)(t+c)^a; the rectangle bound v_(beta+1,-1)<=p alone does
NOT force a(beta-1)-b>=0 for every monomial, so the chart image of a
general P satisfying only that rectangle bound is a Laurent polynomial
in w, not a polynomial. Everything below (the row/vanishing system, the
w-depths of section 5, the forced antidiagonal of section 6.2) requires
the stronger hypothesis F, G in C[r,w], equivalently P, Q in the descent
ring A = C[x,y] cap C[r,w] (h4-uniform-descent-support-
opus-20260914.md, Theorem 3 identifies A for C=y^beta, B=-c*y; its
Proposition 4 gives a Taylor criterion for a given F to be a chart image,
but neither theorem puts an arbitrary P with this rectangle bound and
this top face into A). Whether an actual Keller pair descends this way
at these corners is the same open H4/H6 question as the chart hypothesis
itself (section 1); this note's status is CONDITIONAL on this Hypothesis
throughout sections 4-7 (repair of Luna review item 1, previously used
without being stated).

**Consequence (conditional on the descent Hypothesis above).** With
deg_w F=D'*m, deg_w G=D'*n (D'=beta for the two ordinary corners; D'=15
for the (1,5)-lower corner, proved from the half-plane bound in section
5.1, not from the top form alone), J has w-degree <= D'*(m+n)-1, i.e.
D'*(m+n) rows w^0,...,w^(D'(m+n)-1); exactly one row, w^(beta-2), must
equal the constant -kappa, and every other row must vanish identically
as a polynomial in r. At beta=3 the nonzero row is w^1 (matches (1,3));
at beta=4 it is w^2, one row higher; at beta=5 it is w^3, two rows
higher; it never coincides with the top face rows (which live at
w-degree D'*m to D'(m+n)-1, always above beta-2 for m,n>=1).

## 5. w-depths and row bounds (PROVED HERE)

By section 2, every monomial's chart image has total degree <= p, so
every monomial r^i w^j of Fchart satisfies i+j<=p:

    deg_r [w^j] Fchart <= p - j    for all j>=0                        (3)

(no beta-dependence: this is the same elementary bound as
chart-polygon-consequences.md section 2, checker Part A instantiates it
at beta=4,5). For the two ordinary corners, deg_w H = beta (H's own top
w-row, from section 3's product expansion, exactly as (1,3)'s H has
deg_w=3): hence

    deg_w Fchart = beta*m,   deg_w Gchart = beta*n     (ordinary corners),
    deg_w Fchart = 15*m,     deg_w Gchart = 15*n        ((1,5) lower corner,
                                                          proved in 5.1, NOT
                                                          from H alone),

the second line because H=c_0*r^6*w^15 there has all of its total degree
21 concentrated in a single monomial with w-share 15/21=5/7, not
beta/(beta+1)=5/6; the two corners are genuinely different shapes in the
same chart (checker Part B reports both w-degrees from direct
expansion). For the two ordinary corners, deg_w H=beta bounds every
monomial's own contribution because every monomial (a,b) of the face
also lies on the SAME line (beta+1)a-b=p (the face is defined by that
single line, section 3), so its own w-degree beta*a-b is pinned by a
alone there; this argument does not transfer to the (1,5)-lower corner,
where the ordinary-degree face already occupies a range of a-values
(m<=a<=6m, section 3) and the corner's OWN supporting direction is
(3,-1), not (beta+1,-1) -- (5.1) below supplies the bound that (3) alone
cannot (Luna review item 2: "deg_w F=15m from H alone" was the
unsupported inference; H pins only the single point a=6m, not the whole
w-degree of F).

### 5.1 The half-plane bound for the (1,5) lower corner (PROVED HERE, conditional on the stated support hypothesis)

**Hypothesis (support).** The corner A0=(6,15) has its OWN supporting
direction (3,-1) (ggv-corner-tables-beyond-table-two.md's own label for
this corner, section 3 above); every monomial (a,b) of P at this corner
satisfies

    3a - b <= 3m,        a <= 6m,                                      (3')

(and the Q-analogue 3a-b<=3n, a<=6n for Q), the OTHER edge of the local
Newton polygon, complementing the rectangle bound 6a-b<=21m of section 2.
This is a support hypothesis inherited from the corner's polygon shape,
not re-derived from ggv-corner-tables-beyond-table-two.md here; it is
consistent with the face itself, whose points (a,b)=(m+k,3k),
0<=k<=5m (section 6.2) all satisfy 3a-b=3m with equality and a in
[m,6m].

**Claim.** Under (3'), every term r^i w^j of Fchart (0<=i<=a<=6m for the
monomial it comes from) has j<=15m; equality is attained only at the
face vertex (i,j)=(6m,15m).

**Proof.** By (2), a monomial (a,b) contributes r-powers i=0,...,a with
w-power j=4a-b+i (beta-1=4), maximized over its own i-range at i=a,
giving j<=5a-b (the top-term value for that monomial; every i<a gives a
strictly smaller j, since j increases with i). By (3'), b>=3a-3m, so
5a-b <= 5a-(3a-3m) = 2a+3m. Since a<=6m, 2a+3m <= 12m+3m = 15m. Equality
forces a=6m and b=3a-3m=15m, i.e. the single point (6m,15m), which is
the face vertex of section 3 (checker Part G1: verified by direct
enumeration of the integer lattice {(a,b): 0<=a<=6m, b>=max(0,3a-3m)}
for m=1,2,3, independent of this algebra).

**The bound is load-bearing: a counterexample without it.** The monomial
x^4 y^4 (beta=5, so a=4, b=4, take m=1) satisfies the section-2 rectangle
bound alone (6*4-4=20<=21=21m) -- it is a strictly-lower-total-degree
monomial than the face (total chart degree 20<21) -- but violates (3')
(3*4-4=8 > 3=3m). Its own chart image top term is r^4 w^16 (by (2) at
i=a=4: j=4*4-4+4=16), i.e. it produces a nonzero row at w^16, ABOVE the
bound 15m=15 that (3') gives. This is exactly the reviewer's oracle
example (deg_w F=5, m=1, extra term a*x^4*y^4 giving row w^16=a*r^4):
the rectangle bound of section 2 alone never excluded this monomial: an
argument that reads deg_w F=15m off the top form H alone, without (3'),
is refuted by it (checker Part G2 reconstructs r^4 w^16 from the chart
map definition, not from this formula).

## 6. Forced slices: the descent-ring generators and a forced antidiagonal

### 6.1 The descent-ring generators (cite: Theorem 3, C=y^beta, B=-c*y)

By h4-uniform-descent-support-opus-20260914.md Theorem 3 with mu=beta,
C_0=1, B=-c*y: Bt(w)=w^beta*B(1/w)=-c*w^(beta-1), so
[w^k*B(1/w)]_{>=0} = -c*w^(k-1) for k=1,...,beta (already nonnegative)
and 0 for k=0, giving

    g_0 = r,    g_k = r*w^k + c*w^(k-1) = w^(k-1)*(r*w+c),  k=1,...,beta,   (4)

    A = C[x,y] cap C[r,w] = C[g_0, g_1, ..., g_beta] = C[r, g_1, w*g_1, ..., w^(beta-1)*g_1],

beta+1 generators, with g_beta = w^(beta-1)*(r*w+c) = x by (1). At
beta=3 this is g_0=r, g_1=rw+c, g_2=w(c+rw), g_3=w^2(c+rw), i.e.
r,xy^2,xy,x -- exactly h4's own d=4 example. At beta=4 (five
generators): r, r*w+c, w(r*w+c), w^2(r*w+c), w^3(r*w+c), i.e. in
original coordinates r, x*y^3, x*y^2, x*y, x. At beta=5 (six
generators): the same pattern up to w^4*(r*w+c) = x*y^4,...,x. (Checker
Part D verifies (4) by direct substitution of the original-coordinate
form g_k = x*y^(beta-k) + [-c*y^(1-k)]_{>0} into (1) for beta=4,5, and
the relation g_1^2 = g_0*g_2 + c*g_1, which holds for every beta>=2
since it involves only g_0,g_1,g_2.)

### 6.2 A forced antidiagonal for the single-root stratum (PROVED HERE, general beta)

**Claim.** Let F be the chart image of P = x^m*(x*y^(beta+1)-lambda_0)^(beta*m)
plus any monomials of strictly lower (beta+1,-1)-weight than p=(beta+1)m
(so F^top=H^m as in section 3, and F need not otherwise be pure). Then

    [r^i] F_(h*+i) = (-lambda_0)^(beta*m) * C(m,i) * c^(m-i),  i=0,...,m,
    h* := (beta-1)*m,                                                  (5)

independently of every lower-weight monomial added to P.

**Proof.** By (2), x^a y^b contributes only to the fixed w-power minus
r-power value h(a,b):=a(beta-1)-b (constant across its own i=0,...,a
expansion, since (2) is a single power of w times a polynomial in t=r*w).
The antidiagonal j-i=h* therefore receives contributions only from
monomials (a,b) with h(a,b)=h*, i.e. b=a(beta-1)-h*, subject to
0<=i<=a and the rectangle bound (beta+1)a-b<=p. Substituting b:
(beta+1)a-a(beta-1)+h* = 2a+h* <= p, i.e. a <= (p-h*)/2 = m (using
p=(beta+1)m, h*=(beta-1)m); and b>=0 gives a>=h*/(beta-1)=m. Hence a=m
is the unique value contributing to h*, with b=m(beta-1)-h*=0: the
single monomial x^m y^0, whose coefficient is exactly the k=0 term of
the binomial expansion of (x*y^(beta+1)-lambda_0)^(beta*m), namely
(-lambda_0)^(beta*m). By (2) at a=m, this single monomial's own
expansion is w^h* * (-lambda_0)^(beta*m) * (t+c)^m, giving (5) directly
by matching coefficients of t^i=r^i w^i. No other monomial of P
(top-face or added) can reach weight class h*, so (5) is unaffected by
them. QED. (Checker Part E: verified for beta in {3,4,5}, m in {1,2,3},
with two extra generic monomials of weight 0 added to P, confirming the
antidiagonal values are unchanged; at beta=3 this reproduces
chart-polygon-consequences.md section 3's stated formula
"[r^i] F_(2m+i) = (-lambda_0)^(3m) C(m,i) c^(m-i)" as the h*=2m
instance.)

Note h*=(beta-1)m coincides at i=m with the top-face point (i,j)=(m,
beta*m), which is also on the total-degree-p antidiagonal i+j=p; the two
forcing mechanisms (leading form, forced antidiagonal) share exactly
that one point, and (5) supplies m genuinely new forced coefficients
(i=0,...,m-1) beyond the leading form.

**Scope note on the (1,5) lower corner.** The face there sits on the
edge (m+k,3k), 0<=k<=5m, of which only k=5m (the single point (6m,15m))
reaches the ordinary top degree 21m (section 3); the remaining edge
points k<5m sit at ordinary weight 6m+3k<21m and would need a second,
separate forcing computation along that edge, which is not carried out
here (First gap).

## 7. The smallest (m,n) chart system, explicitly

Take (m,n)=(2,3) (gcd=1, matching the audited (1,3) worked instance) at
each corner.

**(1,4), beta=4, D=5.** p=10, q=15. F^top=r^2(r-lambda_0 w)^8 (deg_w=8),
G^top=r^3(r-lambda_0 w)^12 (deg_w=12). Chart Jacobian -kappa*w^2 (beta-2=2).
Total rows beta*(m+n)=4*5=20 (w^0,...,w^19); nonzero row w^2; 19 rows
must vanish identically in r. Forced antidiagonal (h*=(beta-1)m=6 for F,
9 for G): [r^0]F_6=lambda_0^8 c^2, [r^1]F_7=2 lambda_0^8 c, [r^2]F_8=
lambda_0^8; [r^0]G_9=lambda_0^12 c^3, [r^1]G_10=3 lambda_0^12 c^2,
[r^2]G_11=3 lambda_0^12 c, [r^3]G_12=lambda_0^12.

**(1,5)-top, beta=5, D=6.** p=12, q=18. F^top=r^2(r-lambda_0 w)^10
(deg_w=10), G^top=r^3(r-lambda_0 w)^15 (deg_w=15). Chart Jacobian
-kappa*w^3. Total rows 5*5=25 (w^0,...,w^24); nonzero row w^3; 24 rows
vanish. Forced antidiagonal h*=8 for F, 12 for G: [r^0]F_8=lambda_0^10 c^2,
[r^1]F_9=2 lambda_0^10 c, [r^2]F_10=lambda_0^10; [r^0]G_12=-lambda_0^15 c^3,
[r^1]G_13=-3 lambda_0^15 c^2, [r^2]G_14=-3 lambda_0^15 c, [r^3]G_15=
-lambda_0^15.

**(1,5)-lower, beta=5, D=21.** p=42, q=63. F^top=c_0^2 r^12 w^30
(deg_w=30), G^top=c_0^3 r^18 w^45 (deg_w=45). Chart Jacobian still
-kappa*w^3 (same chart, same beta). Total rows 15*(m+n)=15*5=75
(w^0,...,w^74); nonzero row w^3; 74 rows vanish. Only the single top
point ([r^12]F_30=c_0^2, [r^18]G_45=c_0^3) is pinned by the leading
form here; the deeper forcing of section 6.2 is not available (First
gap above).

**Parameter counts.** Parametrize F by its rows F_j(r), deg_r F_j<=p-j,
j=0,...,p: this is (p+1)(p+2)/2 real coefficients before any descent
constraint. The leading form fixes the p+1 coefficients on the
antidiagonal i+j=p; for the two ordinary corners, section 6.2 fixes m
more (the antidiagonal j-i=h*, excluding the one point shared with the
leading-form antidiagonal). Hence

    FreeParams(F) = p(p+1)/2 - m       (ordinary corners: (1,4), (1,5)-top),
    FreeParams(F) = (p+1)p/2           ((1,5) lower corner: leading form only),

and symmetrically for G with (q,n). Numerically, (1,4): FreeParams(F)=
10*11/2-2=53, FreeParams(G)=15*16/2-3=117. (1,5)-top: FreeParams(F)=
12*13/2-2=76, FreeParams(G)=18*19/2-3=168. (1,5)-lower: FreeParams(F)=
42*43/2=903, FreeParams(G)=63*64/2=2016. These are upper bounds on the
true descent-constrained dimension: the deeper root-projection reduction
of uniform-chart-reduction-and-n5-witness.md ("Uniform reduction (m
arbitrary)", "Exhaustive high-row normal form") is proved there only for
beta=3 (it uses the specific fact deg_w H=3, top w-row (-r)^m of that
H); extending it to beta=4,5, or to the (1,5)-lower shape, is not
attempted here. (Checker Part F recomputes every count above by direct
set arithmetic on the (i,j) lattice, independent of the closed formula.)

## 8. What this does and does not establish

New here, for the (1,4) and (1,5) charts specifically: the total-degree
identity instantiated with the T2 face data (section 2-3), the general
Jacobian weight beta-2 and the resulting single nonzero row (section 4,
now with its descent hypothesis stated), the row bounds (section 5,
including the proved half-plane bound of 5.1 for the lower corner), the
explicit descent-ring generators at beta=4,5 (section 6.1), a forced
antidiagonal proved in full generality (section 6.2, not merely asserted
by analogy, and now marked as conditional on the section-3 single-root
Hypothesis), and the explicit smallest system with parameter counts
(section 7). Not established: that C(y)=y^beta actually holds for an
actual Keller pair at these corners (H4/H6, open beyond d=4); that an
actual Keller pair's P,Q satisfy the descent Hypothesis of section 4 or
the support Hypothesis (3') of section 5.1; that the single-root
shared-scalar branch of section 3 is the only one the T2 tables permit;
any row-by-row proportionality analogous to chart-polygon-consequences.md
section 4 (not attempted -- it would need the second-highest row of the
beta(m+n)-row system, not derived here); any exclusion of a Keller pair
at these corners; the deeper root-projection/high-row normal form of
uniform-chart-reduction-and-n5-witness.md, which remains beta=3-specific.

## First gap

The load-bearing gap this note stops short of closing: the second
forced-slice computation for the (1,5) lower corner (A0=(6,15)), which
needs the row structure of the OTHER edge of that face
((m+k,3k), 0<=k<5m) and is not built here (sections 6.2, 7); this is
unchanged by the repair. Three further restrictions are now named
explicitly as Hypotheses rather than left implicit (the repair itself):
polynomial descent F,G in A (section 4), the (3,-1) support bound (3')
for the lower corner (section 5.1), and the single-root shared-scalar
branch (section 3) -- none of these is proved for an actual Keller pair,
so the note's status is CONDITIONAL on all three, not merely on the
open first gap above. Sections 1-2, 4's Jacobian claim, 5's row bound
(3), 5.1, and 6.1 are complete, self-contained proofs from the chart map
and the cited corner data once those three Hypotheses are granted; the
ordinary-corner half of section 6.2/7 is likewise complete conditional
on them.

## Controls

- **Abhyankar weight-(1,0), C=x^2 y (y+1)^3, D=xy(y+1), dC^dD=C dx^dy.**
  No step here infers a perfect power from a leading coefficient without
  using J=-kappa*w^(beta-2), the top forms H^m,H^n and gcd(m,n)=1;
  sections 4 and 6.2 use exactly these three ingredients (the Jacobian
  weight, the specific H, and m fixed and coprime to n) and no other.
  Applying section 6.2's method to C,D directly fails at the first step:
  C,D are not of the chart form (1) (there is no w=1/y grading under
  which both are pure powers of a single H), so no antidiagonal is even
  defined for them.
- **max's finite-row family / the (32,48) near-Keller control.** These
  are controls for chart-polygon-consequences.md's beta=3 chart and are
  not re-run here (different beta); this note's own falsifier is the
  perturbation test of checker Part E (any extra monomial strictly
  below the corner weight left the forced antidiagonal (5) unchanged, as
  proved in section 6.2, not merely checked at one instance).
- **Automorphism P=x+y^n, Q=y+P^k control (h4-uniform-descent-support-
  opus-20260914.md, section 9 table).** Its chart image r*w^beta+w^(-n)
  is Laurent, not polynomial, for n>0: it fails deg Fchart<=p of section
  2 (a genuine pole at w=0), so it never enters the row system of
  section 4-7; consistent with Theorem 3's statement that y^n is not in
  A for n>beta.
