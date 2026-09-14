# H6: a uniform marked Laurent atlas, and the remaining narrow-chart bridge

Reviewed 14 September (GPT Luna, max effort; log `controller-uniform/reviews/h6-astra.md`): CONDITIONAL-PASS with the hypotheses that GGV v3 applies to the chosen B-attaining standard pair, that C_N and L(c; m, n) are instantiated with every listed stratum, and that the universal emptiness premise of section 6 is assumed: sections 1 (affine/minimality and tracked translations), 2 (corner sieve, necessary superset), 3 (exponent cone, face transport, determinant and reconstruction) and 6 (the union theorem, conditional on emptiness of every L) PROVED HERE at their scopes; section 7's CD(N,c)/ADAPT(c) into the pre-existing narrow R4/R5 charts UNSUPPORTED (the note says so); the literal terminal claim (coverage by the narrow charts) is therefore not established, the marked-Laurent reformulation is. Status after review: PROVED HERE at the atlas scope; the universal route (PLAN H8-H10) builds on it.

14 September 2026. **CONDITIONAL** for the packet's bridge into the existing
R3/R4/R5 chart families, on the corner-data/adapter obligations in section 7.
**AUTHOR PROOF**, unreviewed, for the uniform necessary corner envelope, the
explicit corner-normal Laurent atlas and its global exclusion implication
(sections 2, 3, 6). These results do not establish residual emptiness or JC2.

## Working packet

TERMINAL CLAIM: every actual GGV starting corner is covered, through recorded
coordinate operations, by the chart to which its proposed R5 theorem applies;
identify the minimality hypotheses and quantify the union over all corners.
ESTABLISHED: the audited d=4 bridge; the literal-chart corner/family theorems
at their stated scopes; T2's necessary face classifications; GGV v3's general
standard-pair and regular-corner theorems, not Remark 7.14's unproved lists.
FIRST GAP: beyond B=16, starting-face data do not establish the remaining
successor/top-coefficient/descent hypotheses of the smaller R5 chart families.
FALSIFIER: an omitted off-top corner or repeated-root/zero-coefficient stratum;
a transformed support outside the asserted image ring; a claimed polynomial
transform with a pole; an untracked translation after the face was frozen.
FORBIDDEN INFERENCES: degree-gcd = degree-sum minimality; A0 = top vertex in
general; finite tables = all B; an existential automorphism preserves a given
face; Laurent polynomiality = polynomial descent; a new larger atlas = an
already-proved R4/R5 theorem for that atlas.
CHECK: `check_h6_uniform_coverage.py`; predictions P1--P8 are in its header,
with two independent geometric enumerations and direct polynomial-substitution,
face, polygon, determinant, descent-failure and hostile-control oracles.

## 0. Provenance and source-access limit

Repository inputs are frozen at `9e828377c1afc267dcd69ee3389b2e98f651f1f1`
(`chris` and `main` agreed when read). The delivery is based on the later
`chris` commit `ac0f7aff7025aea8ba5c8394dcbc7f16724cccac`; original input
packet notes remain unchanged. All relative notes below are in this folder. The input scopes, not their historical draft verdicts, are used:

- `bridge-lemma-b-greater-than-20.md`, repaired header, audit table and bridge
  proof: B=16, active-gcd input, minimality-free descent at its audited scopes.
- `unrestricted-minimal-source-front-end.md`, sections 2--6; and
  `horizontal-corner-comparison.md`, sections 1--3: the separate degree-sum
  route, marked coordinates, and the precise pure-right-coefficient scopes.
- `ggv-literal-chart-corner-theorem.md`, theorem and upper-face transport;
  `ggv-family-literal-chart-opus-20260914.md`, sections 1--3: tracked replay,
  not transport by the existential Corollary 7.13 alone.
- `ggv-corner-tables-beyond-table-two.md`, corner sieve, successor divisibility
  lemma, complete face-root equations, final table and chart qualifications.
- `ggv-normalization-dictionary.md`, transport warning (superseded at d=4 by
  the literal theorem); `../../docs/hard-blockers-20260914.md`, section 5.

Primary source: Guccione--Guccione--Valqui, arXiv:1401.1784v3 (30 May 2016),
`https://arxiv.org/html/1401.1784v3`, especially 4.7, 5.20--5.22, 6.1--6.7,
7.6--7.13, and the displayed equations in the proof of 7.13. I read the
primary v3 HTML with its TeX mathematical expressions and the source-TeX
blocks preserved in the audited notes. The raw TeX archive could not be
retrieved in this environment; its archived SHA256 was NOT independently
reverified. Thus the packet's request to inspect the raw archive is not
fully satisfied. No new raw-TeX audit or independent-review promotion is claimed.

## 1. Quantifiers, labels, and tracked preparation

Let B be the minimum of gcd(deg P,deg Q) over polynomial Keller
counterexamples, or infinity if there are none. Given B finite, choose an
attaining pair, with its smaller-degree component first. GGV 4.7 and 5.20
supply a degree-preserving standard polynomial (m,n)-pair, 1<m<n coprime,
with the strict successor condition of 5.21. GGV 4.7 uses **degree-gcd
minimality**; 5.20 uses none. No degree-sum minimizer is chosen here.

The affine normalization can be recorded on the actual pair rather than
silently importing another representative's faces. Here is an explicit
reconstruction of the affine part of GGV 4.7. Its proof, ending at (4.14)--
(4.16), shows that its normalizing automorphism is affine. Consequently the
actual original leading form has two independent linear factors L1,L2 with
positive unequal multiplicities. Order them by increasing multiplicity and put
M = inverse of their 2-by-2 coefficient matrix. Substitute (x,y)=M(X,Y)
and scale each target component by the inverse of its leading coefficient.
These are specified invertible operations on the supplied polynomials.

Any affine map giving the ordered GGV monomial top differs from this M by
separate diagonal scalings and translations: each of the two distinct top
factor lines must be sent to its corresponding coordinate axis. The
rectangle is therefore already present, because translations and diagonal
scalings preserve containment in that rectangle. In GGV's output the strict
successor forces the highest-y coefficient to be a pure power of x: another
point on that top horizontal row would violate its supporting inequality.
Thus in the aligned coordinates that coefficient is (x-a)^(mU). Read a
from its next coefficient, translate x by a, and do the same substitution
on Q. The same a works for Q by the existence of the common affine GGV
normalization. After this operation our pair differs from GGV's output
only by diagonal scalings and a y-translation; these preserve the strict
upper successor. Proposition 5.20 then supplies a root lambda of the actual
highest-x coefficient; record and apply y -> y+lambda (or the identity
if already standard). This preserves the top degrees and strict successor.
No choice of an unspecified nonlinear automorphism remains in this procedure.

**Freeze the corner after these operations.** For an already standard pair
whose corner is supplied, start there and skip preparation. This is not a
claim that an arbitrary pair's earlier Newton corner survives preparation.
Diagonal scalings preserve supports, and a translation is always computed
by x^i(y+lambda)^j = sum_k binom(j,k)lambda^(j-k)x^i y^k; cancellations are
retained. Target constants preserve positive-weight faces; scalings change
the bracket by their nonzero product. Every affine operation has its stated
inverse; hence polynomial automorphy/nonautomorphy is preserved both ways.

Write T=(U,V)=en_(1,0)(P)/m, d=gcd(U,V), alpha=U/d, beta=V/d,
p=dm and q=dn. In this normalized polynomial representative U<V,
U+V=B, top(P)=x^(mU)y^(mV), and similarly for Q. The support rectangles
are [0,mU]x[0,mV] and [0,nU]x[0,nV]. GGV 4.7/5.21 supply these properties.
The strict successor, of normal (-t,1) with t>1, implies
j-i <= m(V-U), with equality only at mT: its supporting inequality is
j-ti <= m(V-tU), strict for j-i when i<mU; the right row is immediate.
This proves the full strict strip, not merely a weak supporting bound.

Let c contain T, the **actual** starting triple (A0,A0',(rho,-h)), its
face coefficients/root multiplicities, and any successor data later used.
In general A0 != T. In particular T=(6,30), A0=(6,15) is a T2 survivor.
The tuple (alpha,beta,p,q) describes T, not automatically the starting corner.

## 2. A uniform finite NECESSARY corner envelope for each B

For each positive integer N define C_N by the following finite integer
recipe, with continuous complex face parameters. Take every 0<U<V with
U+V=N and d=gcd(U,V)>2. Within its rectangle enumerate A0=(u,v), E=(f1,f2)
and A0'=(r0,s0) satisfying

    4<=u<=U, u<v<=min(V,u(u-1)), u+v>=16, gcd(u,v)>2,
    E=mu*A0, 0<mu<1, 2<=f1<u, f2 integral, q0=denominator(mu)>2,
    delta=gcd(f1-1,f2-1), rho=(f2-1)/delta, h=(f1-1)/delta,
    1<=h<rho<=u, A0'=A0-L*(h,rho), L>=1 integral, 0<=s0<r0<u,
    rho*U-h*V <= rho*u-h*v.                                  (1)

For u+v<=20 retain only A0=(4,12), (rho,h)=(4,1), E=(3,9), gamma=3.
These are necessary by GGV 6.1, 6.4, 6.5, 6.7, 7.8(4), 7.9 and 7.11.
The bounds u<=U,v<=V come from the ACTUAL rectangle, not an equality A0=T.

Enumerate all partitions e1+...+et=L with ei>0, all distinct nonzero complex
lambda_i, and retain arbitrary internal coefficient cancellations in

    R=x^r0*y^s0*p0(T0), T0=x^h*y^rho,
    p0(T0)=product_i(T0-lambda_i)^ei.                         (2)

A nonzero overall scalar is carried by the separate P/Q face constants.
This is exhaustive for a face with the two endpoints in (1): all lattice
points on its line are A0'+k(h,rho); subtracting the endpoint monomial
gives a univariate polynomial with nonzero constant and leading terms.
Factor it over C. Internal coefficients may vanish; no genericity is used.

There is also an exact, uniform finite equation for the auxiliary face.
Set W=rho*r0-h*s0>0. The auxiliary eigenpolynomial, scaled so [Eaux,R]=R,
is xy*f(T0), with deg f=delta and nonzero leading coefficient. Indeed all
nonnegative integral solutions of rho*i-h*j=rho-h are
(i,j)=(1+h*k,1+rho*k), k>=0. Direct differentiation gives the equation

    (s0-r0)*f*p0 + (rho-h)*T0*f*p0' - W*T0*f'*p0 = p0.       (3)

In particular f(0)=1/(s0-r0). The GGV auxiliary for R^m is Eaux/m.
Retaining (3) as coefficient equations, instead of solving for generic
roots, retains every zero stratum and every unused root of f. This is a
finite face system for EVERY integer tuple, not a finite list extrapolated
to arbitrary N. It is necessary, not a construction of a Keller mate.

The stronger T2 filters may be appended without changing coverage. Choose
a maximal root multiplicity gamma, as permitted in T2's multiplicity
section; mu*gamma>=1. Put a1=rho*r0+h*(gamma-s0). Then 6.4 requires
rho-a1/gamma>1 or gcd(a1,gamma)>1; delta=1 forces gamma=L. The maximum
power of R in the plane is gcd(r0,s0,e1,...,et), whereas on L^(rho) it
is gcd(rho*r0,s0,e1,...,et). For the latter equal to 1 apply the strict
inequality of 7.8(2); apply 7.8(3) only under its stated special hypotheses.
These two gcds, the active Magnus gcd g, and the cover degree below are
four different pieces of data.

If A0 != T, T is the last regular corner. GGV 7.6 gives
q0 | d_k | d and q_k | d, q_k does not divide q0. Thus retain such a tuple
only if q0 divides d and some divisor q_k>1 of d does not divide q0.
This necessary test is not a substitute for an actual successor chain.
For a full recorded chain with k successors, 7.6(8) gives
k<=Omega(d_k)<=Omega(d); each corner lies in the finite rectangle.
One may therefore enumerate all candidate chains as well, retaining all
compatible labels rather than silently asserting that there is no successor.

**Uniform coverage proof for this envelope.** Apply the cited universal
GGV statements to the actual standard pair of section 1. Its lattice
data satisfy (1), its face factors as (2), and its auxiliary satisfies (3).
Every range is finite: u,v are bounded, f1<u, L<=v/rho, and there are finitely
many partitions of L. Face parameters remain quantified over C. Therefore
every actual corner occurs in C_N. This proves a computable necessary
superset for every N, NOT an exact list of realizable corners or a general
Corollary 7.13-level classification. Remark 7.14 is not used.

## 3. Uniform corner-normal cyclic chart: no descent hypothesis required

For an actual corner with primitive normal (rho,-h), define the literal map

    x=z*w^(rho-1), y=w^(-h),
    F=P(z*w^(rho-1),w^(-h)), G=Q(z*w^(rho-1),w^(-h)).        (4)

This is an h-fold torus cover, not an affine-plane automorphism. Its deck
character is (z,w)->(zeta^(1-rho)*z,zeta*w), zeta^h=1. The map on exponents
is injective, (i,j)->(i,k), k=(rho-1)i-h*j. Consequently the EXACT image of
the polynomial source rectangle for P consists of the finite Laurent sums

    0<=i<=mU, (rho-1)i-h*mV <= k <= (rho-1)i,
    k congruent to (rho-1)i modulo h.                       (5)

Conversely each monomial satisfying (5) uniquely reconstructs the original
monomial x^i*y^(( (rho-1)i-k )/h). This proves source polynomiality, not
just invariant-field membership. Invariance alone would not impose the
inequality j>=0. The Q cone uses n. A source inequality a*i+b*j<=m*c
becomes [h*a+b*(rho-1)]i-b*k<=h*m*c, so every additional polygon/strict-strip
condition has an exact marked counterpart. No saturation deletes a stratum.

Direct differentiation gives det D(x,y)/D(z,w)=-h*w^(rho-h-2). Thus

    [F,G]_(z,w)=-h*kappa*w^(rho-h-2).                       (6)

The determinant exponent can be -1. It must not be replaced by the cubic
chart's +1. Conversely, (5) and (6) imply the reconstructed original bracket
is kappa, by injectivity and the same chain rule.

Since i+k=rho*i-h*j, ordinary Laurent total degree is EXACTLY the source
corner weight. Substitution sends the complete leading face to

    H=z^r0*w^nu*product_i(z^h-lambda_i*w^h)^ei,
    nu=(rho-1)*r0-h*s0-h*L, deg H=W.                        (7)

Hence ell_(1,1)(F)=a_P*H^m and ell_(1,1)(G)=a_Q*H^n, with a_P,a_Q nonzero.
All summands of H have degree W; its w exponents need not be nonnegative.
No cancellation with lower source weights is possible because (4) is
injective on monomials. Equation (7) is a homogeneous LAURENT form, not
necessarily the polynomial H assumed in the currently audited d=4 R4.

Define L(c;m,n) as the finite coefficient system (5), the original top and
strict-strip conditions transported as above, the supporting bound
i+k<=mW (respectively nW), faces (7), and (6), with kappa!=0. Include (3)
and any further certified face/chain conditions only when specified in c.
All coefficients in the finite cone are variables, including zero values.
Multiplying two finite Laurent sums and differentiating produces finitely
many equations; there is no unjustified truncation of a formal root series.
The two reconstruction directions prove exact equivalence with the
polynomial Keller equations at these support/face hypotheses. They do not
prove that these systems are empty, nor supply their R4 normal form.

## 4. Calibrations and the source of the polynomial-descent gap

For (A0,rho,h)=((4,12),4,1), (4) is x=z*w^3,y=1/w,
H=z(z-lambda*w)^3 and the multiplier is -w. The actual d=4 machine uses
r=x*y^3-c*y; its transition is z=r+c/w. Polynomiality after this shift is
NOT a consequence of the face. The repaired bridge supplies it separately:
g divides 4 and g<4 uses the quoted Makar-Limanov polynomial-key input;
g=1 uses source integrality, and g=2 uses the Type-I pole exclusion.
Neither descent argument uses degree-sum minimality. These inputs have not
been extended to arbitrary d by this note.

For T=A0=(5,20), rho=5,h=1, the atlas has H=z*product(z-lambda_i*w)^ei,
sum ei=4, determinant multiplier -w^2. For T=(6,30), A0=(6,15), rho=3,h=1,
its pure-root branch instead has H=z*w^(-3)*(z-lambda*w)^5, degree 3,
and multiplier -1. Using x=z*w^5,y=1/w just because beta=5 would send this
primitive face to weight (-2,1); its ordinary leading monomial then loses
the root parameters. The normal-based chart avoids this mistaken identification.
For A0=(18,30), rho=2,h=1 it gives H=z^3*w^(-12)*(z-lambda*w)^15 and
multiplier -w^-1. T2/H5's different cubic cover x=z*w^5,y=w^-3 gives
H=z^3(z-lambda*w)^15 and multiplier -3w. Both are literal, but their cover
and support data must not be interchanged.

For alpha=1 and a pure monomial root coefficient, any shifted chart
r=x*y^b+B(y), w=1/y is the explicit transition z=r-B(1/w) from b=rho-1.
Its determinant is one. Ordinary leading terms persist because every
B(1/w) monomial has degree <=0, whereas r has degree 1; expand each z^i
before collecting terms. Its marked source ring is the image of (5) under
this transition, NOT the same monomial cone. Polynomiality in r,w still
requires every negative w coefficient to vanish. When the effective-root
coefficient is a nonmonomial C(y), even this particular shifted-root formula
is not available without an additional argument. The normal atlas (4)
does not use or assume C=y^beta.

The horizontal comparison proves pure highest-x coefficients under its full
actual Keller hypotheses when alpha>1 or active g>1; it does not give a
universal pure-coefficient theorem for alpha=1,g=1. Depression also needs
care: a y-translation can kill the next coefficient but changes a negative-
y-weight face. At d=4 the polygon forces the translation to be zero. Beyond
that case keep the translation and recompute the faces; do not claim both
standardness and the old depressed face without proving their compatibility.

## 5. Minimality audit

| Step | Exact minimality used |
|---|---|
| Choose B-attaining pair; GGV 4.7's affine conclusion and m,n>1 | degree-gcd |
| Recover factor matrix/centres; constant target scalings | none after 4.7's affine-existence input |
| GGV 5.20; corner, strip and face transport | none |
| GGV 6.1--6.7, 7.6, 7.8; necessary envelope and face equations | none |
| Literal Laurent chart, marked cone, determinant and inverse reconstruction | none |
| d=4 source integrality and Type-I pole exclusion | none, at their audited hypotheses |
| Alternative front-end sections 2,3: eliminate divisibility/positive-weight branch | degree-sum; not used here |
| Global exclusion below | degree-gcd for selecting the representative only |

No minimum-degree-sum adapter is asserted. The front-end's sections 4--6
can be used after their top-form inputs, but its degree-lowering steps cannot
be imported into the GGV route merely by changing the word "minimal".

## 6. The union over corners, with its quantifiers

**Theorem (AUTHOR PROOF, relative to the cited GGV inputs).** Assume that,
for every integer N>=1, every c in C_N, every coprime 1<m<n, and all allowed
complex root/face parameters, the marked Laurent system L(c;m,n) is empty.
Then there are no polynomial Keller counterexamples over C.

Proof. Otherwise the positive integer degree-gcds have a minimum B=N.
Section 1 gives a standard polynomial representative attaining it. Its
actual corner belongs to C_N by section 2. The literal substitution (4)
puts that very pair in L(c;m,n), by the identities in section 3, contradicting
the assumed emptiness. This uses existence of a minimal representative,
not a claim that every initial counterexample is itself minimal. QED.

For a proposed smaller chart theorem S(c), the same implication holds if
one additionally proves, for every ACTUAL representative with label c, a
recorded transformation into S(c) with all that theorem's hypotheses. It is
sufficient to cover those actual representatives; equality of the larger
coefficient spaces is unnecessary. This is the conditional H6 adapter.

The actual successor chain is finite because the actual Newton polygon is
finite; 7.6 further gives the bound in section 2. We do not iterate through
an infinite sequence of hypothetical counterexamples or assume that rational
slopes are well ordered. N, m, n remain unbounded. Tables through any fixed
N0 prove at most B>N0 if their ENTIRE systems are excluded. GGV 7.12 gives
B=16 or B>20; the d=4 bridge plus all its required R5 exclusions eliminates
that first branch only, not the unbounded union by itself.

## 7. First gap

The precise first specialized source inference is Corollary 7.13's (7.27):
the B=16 assumption and 7.11 force the particular starting data. Immediately
thereafter its proof uses v_(1,1)(m*A0)=16m=deg P to remove intermediate
edges. For general B only u+v<=B is supplied; the equality need not hold.
T2's (6,15)->(6,30) branch is the explicit obstruction to reusing that step.

The remaining **CD(N,c)** obligation for a narrow chart is to derive its
complete successor/upper-face and highest-coefficient assertions from the
actual GGV data, with T distinct from A0. The remaining **ADAPT(c)**
obligation is to transport those facts through the recorded translations
and root/cover changes and prove the exact descent/support restrictions
and residual-system hypotheses used by that chart's R4/R5. For the pure
alpha=1,g=1 root-chart route, the unjustified assertion C=y^beta and the
subsequent polynomial descent are particular instances, not established facts.

Sections 2--3 close uniform coverage by a larger, fully marked Laurent
atlas without needing an exact realizability list. They do NOT prove
CD/ADAPT for the pre-existing smaller systems. A generalization of R4/R5
to these L(c;m,n) would bypass that narrower classification obligation;
this note supplies neither that generalization nor its emptiness proof.
The concurrent `h3-uniform-corner-residual-opus-20260914.md`, header and
section 1 at `ac0f7aff7025aea8ba5c8394dcbc7f16724cccac`, was checked before
delivery: its reviewed result assumes polynomial descent, r-collapse and a
degree inequality, and does not supply this Laurent adapter or emptiness.
Raw-TeX retrieval and independent review also remain uncompleted audit tasks.

## 8. Controls and computation record

The checker uses b=3 and b=4 and the source seed
K=x(x*y^(b+1)-1)^b + [y(x*y^(b-1)-1)]^(b+1)-x^(b+1)*y^(b*(b+1)),
P=K^2+1, Q=K^3+x+1. Direct coefficients give the scaled polygons
conv{(0,0),(1,0),(b+1,b(b+1)),(0,b+1)} and both specified faces.
Nevertheless [P,Q]=-2*K*K_y is not constant. In z=r+1/w the seed's first
pole is -b*w^(1-b); therefore ord_w(P),ord_w(Q) are (2(1-b),3(1-b)).
These expected failures disprove only a support-to-polynomial-descent shortcut.

The off-top control independently checks the vertical edge and both charts.
The Abhyankar pair C=x^2*y*(y+1)^3,D=x*y*(y+1) has [C,D]=C and non-square
highest-x coefficient; our transport remains valid but the constant-Keller
hypothesis fails. No perfect-power conclusion is drawn from its eigenidentity.
The automorphisms P=x+y^2,Q=y+P^3 pass the bracket and all four inverse
checks, but have degree ratio 1:3, not coprime m,n>1. Composition controls
have zero bracket and fail kappa!=0. The completion f+alpha*w, finite-row
hostile family, (32,48) near-Keller control and extreme-row control do not
enter the normalization proof: no residual row is dropped or solved here,
and every image-ring condition and every determinant row is retained.
Their recorded failures cannot be used to assert emptiness of this atlas.

Predictions P1--P8 all matched mathematically. The initial expanded-affine
implementation hit its 55-second cap; this differed from the required runtime
expectation. Replacing only that evaluation strategy with SymPy polynomial
translation and caching direct coefficient extraction retained every check:
117 PASS in 5.114 seconds. P8 then adds ten affine-factor reconstruction
checks, predicted before its own replay: final 127 PASS, SymPy 1.14.0,
11.893 seconds. These are
regressions, not a universal proof or an independent author review.

Delivery scope: only this note and its checker are changed. Direct git cloning
failed (DNS); the connected GitHub tree/commit API is used for the handoff.
The standalone checker passed; the full repository gate was not run without
a complete checkout. Controller integration, frozen digests and review remain
separate from this worker commit.
