# GGV normalization dictionary: what Corollary 7.13 says in the literal chart

13 September 2026. **QUOTED (primary source arXiv:1401.1784v3, PDF and TeX
source) plus PROVED HERE arithmetic (Sol one-shot with web access, lane
MC-10, checker `check_ggv_normalization_dictionary.py`); independent audit
pending.** Task GGV-1 of `literature-transfer-audit-20260912.md`. Outcome:

1. **Minimality.** GGV define B as the minimum of gcd(v_(1,1)(P),
   v_(1,1)(Q)) over all counterexamples and a minimal pair as one attaining
   it. This is not the repository's minimum ordinary degree sum. But for a
   literal cubic pair with d=gcd(p,q)=4, gcd(deg P,deg Q)=4d=16, and GGV's
   B>=16 makes that pair GGV-minimal as well. The minimality mismatch of
   `gcd16-corner-normalization-and-controls.md` is therefore void at d=4.
2. **Corner dictionary.** Conditional on identifying the same top corner in
   both charts, m=p/d, n=q/d, A_0=(alpha d, beta d); in the cubic case
   A_0=(4,12), p=4m, q=4n. In Corollary 7.13's own coordinates
   R_0=x(xy^4-lambda_0)^3 and ell_(4,-1)(P)=lambda_P R_0^m give
   [x^(4m)]P=lambda_P y^(12m)=lambda_P y^(3p); a constant target scaling
   makes the coefficient y^(3p).
3. **The transfer stops at an exact bridge (REFUTED as stated).**
   Corollary 7.13 is existential: if B=16 there EXISTS a specially
   normalized standard minimal pair. Its proof takes the Corollary 5.21
   representative, obtained from a minimal pair by the unspecified source
   automorphism phi in Aut(L) of Proposition 4.7 (whose proof also arranges
   the successor condition (-1,1)<Succ(1,0)<(-1,0)) and then, if needed, the
   translation tau_lambda: x->x, y->y+lambda of Proposition 5.20. The
   translation preserves total degrees, ell_(1,1) and en_(1,0) and shifts
   the roots of [x^p]P while preserving their multiplicities; the preceding
   automorphism can change the Newton polygon and the coefficient itself
   (exact shear example x^p(y^3+y+1)+x^(p-1)y under y->y+x, verified by the
   checker). Hence Corollary 7.13 alone does not force [x^p]P=y^(3p) in the
   repository chart, and a y-translation cannot turn a squarefree root
   configuration into a triple root.
4. **What would close it.** Prove that the literal degree-sum-minimal d=4
   pair already satisfies the full Corollary 5.21 normalization (it has
   monomial top forms (xy^3)^p, (xy^3)^q, so the remaining item is the
   successor condition), or that Proposition 4.7's automorphism can be
   chosen as a y-translation with tracked target scalings and
   translations. GGV v3 supplies neither. If supplied, the thirteen
   squarefree d=4 strata are excluded by claim 2 and only the triple-root
   stratum survives.

Frozen lane files: dictionary SHA256 `7f0c54483a6730b7546de392776f3e9143e8838fd100ad034c78e28c6d3bfe63`, checker SHA256 `91745a36cb0221b81e2b5f87aac6177ba3223f090362a855192c7a6695376bcb`. The
lane text follows unchanged.

---

# GGV normalization dictionary

## Named prediction (recorded before fetching the paper)

I predict that GGV's normalization does **not** necessarily preserve the
repository literal chart's coefficient `[x^p]P`.  In particular, if the
normalization uses a source shear mixing `x` and `y`, the support, Newton
polygon, and literal highest-`x` coefficient can change.  Consequently I do
not expect Corollary 7.13 alone to exclude the repository's squarefree cubic
strata until the precise coordinate transformation is identified.

## Frontier packet

MODE: REVIEW / REPAIR.

TERMINAL CLAIM: determine whether the correctly quantified GGV Corollary 7.13
transports to the repository's degree-sum-minimal literal cubic chart and
forces `[x^p]P=y^(3p)` there (or in explicitly related coordinates).

ESTABLISHED: the repository front end produces a degree-sum-minimal literal
chart by explicit polynomial source and target automorphisms; MC-6 identifies
the missing GGV coordinate/quantifier bridge.

FIRST GAP: the exact normalization and quantifiers surrounding GGV Corollary
7.13, and their effect on the literal coefficient and Newton data.

FALSIFIER: a GGV source automorphism that changes `[x^p]P`, or a mismatch
between GGV gcd-minimality and repository degree-sum minimality.

FORBIDDEN INFERENCES: do not identify Laurent standardness with plane
polynomiality; do not identify gcd-minimal and degree-sum-minimal choices; do
not transport a face across an untracked source change.

CHECK: primary-source quotation plus exact degree and substitution arithmetic.

## Primary source and conventions

QUOTED source throughout: J. A. Guccione, J. J. Guccione and C. Valqui,
*On the shape of possible counterexamples to the Jacobian Conjecture*,
arXiv:1401.1784v3 (30 May 2016),
<https://arxiv.org/abs/1401.1784>.  The downloaded v3 PDF and TeX source
agree.  Page references below are PDF page numbers.  The paper assumes a
characteristic-zero field, and from Section 5 onward normally assumes it is
algebraically closed unless stated otherwise.  Corollary 7.12 explicitly
returns to a not-necessarily-algebraically-closed characteristic-zero field.

## QUOTED definitions (exact mathematical transcription)

### Section 1, pp. 3--4: `L^(l)`, `ell`, `st`, `en`, and `Dir`

> For each `l in N`, we consider the commutative `K`-algebra `L^(l)`,
> generated by variables `x^(1/l)`, `x^(-1/l)` and `y`, subject to the
> relation `x^(1/l)x^(-1/l)=1`.  In other words
> `L^(l):=K[x^(1/l),x^(-1/l),y]`.

For `(rho,sigma) in V` and
`P=sum a_(i/l,j)x^(i/l)y^j != 0`, Definition 1.2 reads

> `v_(rho,sigma)(P):=max{rho i/l+sigma j:a_(i/l,j)!=0}`,

and defines the leading map by

> `ell_(rho,sigma)(P):=sum_{rho i/l+sigma j=v_(rho,sigma)(P)}
> a_(i/l,j)x^(i/l)y^j`.

Notation 1.6 says that `st_(rho,sigma)(P)` and
`en_(rho,sigma)(P)` are, respectively, the first and last points on the
convex hull of `Supp(ell_(rho,sigma)(P))` encountered while running
counterclockwise along the boundary of the Newton polygon of `P`.

Definition 2.9 reads

> `Dir(P):={(rho,sigma) in V:#Supp(ell_(rho,sigma)(P))>1}`.

Thus `L^(1)=K[x,x^(-1),y]`, whereas the paper separately writes
`L=K[x,y]`.  Membership in `L^(1)` is Laurent polynomiality, not plane
polynomiality.

### Section 4, p. 14: minimum and standard `(m,n)`-pair

The exact minimum is

> `B:=infinity` if JC is true, and otherwise
> `B:=min gcd(v_(1,1)(P),v_(1,1)(Q))`, where `(P,Q)` runs over all
> counterexamples.

The next sentence is:

> A minimal pair is a counterexample `(P,Q)` to JC such that
> `B=gcd(v_(1,1)(P),v_(1,1)(Q))`.

Definition 4.3 is:

> Let `m,n in N` be coprime with `n,m>1`.  A pair `(P,Q)` of elements
> `P,Q in L^(l)` (respectively `P,Q in L`) is called an `(m,n)`-pair in
> `L^(l)` (respectively in `L`), if
> `[P,Q] in K^x`,
> `v_(1,1)(P)/v_(1,1)(Q)=v_(1,0)(P)/v_(1,0)(Q)=m/n`, and
> `v_(1,-1)(en_(1,0)(P))<0`.  An `(m,n)`-pair `(P,Q)` is called a
> standard `(m,n)`-pair if `P,Q in L^(1)` and
> `v_(1,-1)(st_(1,0)(P))<0`.

### Section 5, p. 21: regular corner

Definition 5.5 is:

> A regular corner of an `(m,n)`-pair `(P,Q)` in `L^(l)` is a pair
> `(A,(rho,sigma))`, where `A=(a/l,b) in (1/l)Z x N_0` and
> `(rho,sigma) in I:=](1,-1),(1,0)]`, such that
> (1) `b>=1` and `b>a/l`; (2) `(rho,sigma) in Dir(P)`; and
> (3) `(a/l,b)=(1/m)en_(rho,sigma)(P)`.
> A regular corner `(A,(rho,sigma))` is said to be at the point `A`.

## QUOTED normalization and requested results

### Proposition 4.7, Section 4, pp. 16--18

> Let `(P,Q)` be a minimal pair. Then there exist coprime `m,n in N` and
> `phi in Aut(L)` such that `(phi(P),phi(Q))` is an `(m,n)`-pair satisfying
> `v_(1,1)(phi(P))=v_(1,1)(P)` and
> `v_(1,1)(phi(Q))=v_(1,1)(Q)`. Moreover,
> `(-1,1)<Succ_(phi(P))(1,0),Succ_(phi(Q))(1,0)<(-1,0)`.

The proof's top-form normalization is exact:

> There exist `phi in Aut(L)` and `1<=a<=b` such that
> `(a,b) in Supp(phi(P)) subset {(i,j):0<=i<=a,0<=j<=b}`.

It later records

> `ell_(1,1)(bar P)=lambda_P x^a y^b`.

Thus Proposition 4.7 preserves the two total degrees for a GGV-minimal
pair, but its initial `phi` is only existential and is imported from van den
Essen, Corollary 10.2.21.  GGV do not give a formula for it.

Corollary 5.21 (needed to expose the normalization assumed later) states
that if `B<infinity`, there exist coprime `m,n>1` and a Jacobian pair
`(P,Q)` such that it is a standard `(m,n)`-pair in `L`, is minimal,
`st_(1,1)(P)=en_(1,0)(P)`, and
`(-1,1)<Succ_P(1,0),Succ_Q(1,0)<(-1,0)`.

### Corollary 7.9, Section 7, p. 45

> Let `(P,Q)` be a standard `(m,n)`-pair in `L`. Write
> `(a,b):=(1/m)en_(1,0)(P)`. Then `(a,b) in N x N` and
> `gcd(a,b)>2`. Furthermore `B!=p` and `B!=2p` for any prime `p`, where
> `B` is as at the beginning of Section 4.

The second sentence is proved only after specializing to the pair supplied
by Corollary 5.21; it is not a claim that an arbitrary standard pair realizes
`B`.

### Corollary 7.12, Section 7, p. 47

> Let `L=K[x,y]` be the polynomial algebra over a not necessarily
> algebraically closed characteristic zero field `K`. We have `B=16` or
> `B>20`.

### Corollary 7.13, Section 7, pp. 47--48

The full quantified introduction is existential:

> If `B=16`, then there exist coprime integers `m,n>1`, a standard
> `(m,n)`-pair `(P,Q)` that is a minimal pair, and
> `lambda_0,lambda_1,lambda_P,lambda_Q in K^x` such that

> `Dir(P)=Dir(Q)={(4,-1),(-2,1),(-1,0),(0,-1)}`,

> `R_0:=x(xy^4-lambda_0)^3`,
> `ell_(4,-1)(P)=lambda_P R_0^m`,
> `ell_(4,-1)(Q)=lambda_Q R_0^n`,

> `R_1:=y(xy^2-lambda_1)`,
> `ell_(-2,1)(P)=lambda_P R_1^(4m)`, and
> `ell_(-2,1)(Q)=lambda_Q R_1^(4n)`.

It adds that the `(4,-1)`-homogeneous `F` of Theorem 2.6 satisfies
`en_(rho,sigma)(F)=(3,9)` (here `(rho,sigma)=(4,-1)` by its proof).

The proof begins by choosing the pair from Corollary 5.21.  At its end it
adds constants to `P` and `Q`, if necessary, so their constant terms are
nonzero; these are target translations and do not change positive-weight
faces.  No additional source automorphism occurs inside the proof of
Corollary 7.13.

### Remark 7.14, Section 7, pp. 48--49

The authors first warn that, while `B=16` remains, describing admissible
`A_0` values gives no real progress, and say that the following complete
small list is submitted without proof.  With
`B_0=(1/m)st_(1,0)(P)` and `B_1=(1/m)en_(1,0)(P)`, if `B<=50` then:

> `A_0` belongs to
> `{(4,12),(5,20),(6,15),(6,30),(7,21),(7,35),(7,42),(8,24),(8,28),
> (9,21),(9,24),(9,36),(10,25),(10,30),(10,40),(11,33),(12,28),
> (12,30),(12,33),(12,36),(14,35),(15,35),(18,30)}`;

> `B_0` belongs to that set, or `B_0=(8,40)` and `A_0=(4,12)`;

> `B_1` belongs to that set or to
> `{(8,32),(8,40),(6,18),(6,24),(6,36),(6,42),(9,27)}`.

Additionally: `B_1=(8,32)` forces `B_0=(8,28)`;
`B_1=(8,40)` forces `B_0=B_1` or `(8,28)`;
`B_1=(6,18+6k)` forces `B_0=(6,15)`; and `B_1=(9,27)` forces
`B_0=(9,21)` or `(9,24)`.  The paper says the first two lists agree with
Heitmann's list after swapping coordinates and identifies five extra cases
in the third list.  This remark is explicitly unproved and is not used in
the dictionary below.

## PROVED HERE: exact dictionary

### 1. Degree and corner arithmetic

In the repository literal chart,

`top(P)=(x^alpha y^beta)^p`, `top(Q)=(x^alpha y^beta)^q`,
`gcd(alpha,beta)=1`.  Put `d=gcd(p,q)`, `m=p/d`, `n=q/d`.  Then

`deg(P)=(alpha+beta)p`, `deg(Q)=(alpha+beta)q`,

`gcd(deg P,deg Q)=(alpha+beta)d`.  **Conditional on identifying this same
top corner with GGV's starting corner** (an identification valid inside the
displayed Corollary 7.13 polygon but not invariant under an untracked source
automorphism), its normalized value is

`A_0=(1/m)(alpha p,beta p)=(alpha d,beta d)`.

For `(alpha,beta)=(1,3)` and `d=4`, this is

`A_0=(4,12)`, `p=4m`, `q=4n`,
`(deg P,deg Q)=(16m,16n)`.

These are identities after that corner identification, not a coordinate
change.  `check_dictionary.py` replays them exactly.

### 2. The two notions of minimality differ

GGV minimize `gcd(deg P,deg Q)` over all counterexamples.  The repository
front end chooses a counterexample minimizing `deg P+deg Q`.  Neither
integer objective is a monotone function of the other: pairs of degree
data `(16,80)` and `(30,45)`, for example, have sums `96,75` but gcds
`16,15`.  Therefore the two definitions need not select the same
counterexample, and no equivalence is proved.

There is one decisive specialization.  If a repository literal cubic
`d=4` counterexample exists, its ordinary degree gcd is `16`.  GGV
Corollary 6.6 gives `B>=16`, while its existence gives `B<=16`; hence
`B=16`, and this particular pair is GGV-minimal as well as repository
degree-sum-minimal.  Outside that specialization a repository-minimal pair
need not be GGV-minimal, so Proposition 4.7's degree-preservation argument
cannot simply be imported.

### 3. What the GGV source and target changes preserve

Starting with a GGV-minimal pair, Proposition 4.7 applies an unspecified
polynomial **source** automorphism `phi in Aut K[x,y]`.  It preserves the
two total degrees in the minimal-pair argument, but the paper does not say
that it preserves the input Newton polygons, the rectangle/strip, or an
input coefficient `[x^p]P`.  Its proof cites an external subrectangular
normalization; a footnote uses flips and translations while arranging the
successor condition, but does not turn the initial existential `phi` into
an explicit transformation of the repository chart.

Proposition 5.20 then standardizes an `(m,n)`-pair.  For polynomial inputs
the relevant automorphism is explicitly

`tau_lambda(x)=x`, `tau_lambda(y)=y+lambda`.

It preserves both total degrees, `ell_(1,1)(P)`, and `en_(1,0)(P)`, but it
replaces the literal right coefficient `A_p(y)=[x^p]P` by
`A_p(y+lambda)`.  Thus it shifts roots and preserves their multiplicities;
it need not preserve the full support, the lower endpoints, `Dir(P)`, or
the literal depressed coordinate.  The final additions of constants in
Corollary 7.13 are **target translations**.  A constant target scaling can
subsequently replace `lambda_P` by one, but this normalization is ours,
not part of the corollary's quantified assertion.

For contrast, the legal source shear `s_h(x)=x`, `s_h(y)=y+h(x)` can alter
the right coefficient and even the `x`-degree: already
`x^p(y^3+y+1)+x^(p-1)y` becomes
`x^p((y+x)^3+(y+x)+1)+x^(p-1)(y+x)` for `h=x`, of `x`-degree `p+3`, and
its old `[x^p]` coefficient changes from `y^3+y+1` to `y^3+y+2`.
This is the exact obstruction to treating the unspecified
Proposition 4.7 automorphism as Newton-data preserving.  The checker
verifies this identity.

The repository's own front end uses explicit source linear maps,
translations and triangular changes, plus target interchange, scalings and
a degree-lowering target shear during the minimality argument.  Its final
literal chart is therefore an explicitly tracked representative, but it is
not identified in GGV with the representative chosen by Corollary 5.21.

### 4. What Corollary 7.13 says about the highest-`x` coefficient

In the coordinates of Corollary 7.13 itself,

`R_0^m=x^m(xy^4-lambda_0)^(3m)`.

Its largest `x` exponent is `4m`, and the corresponding coefficient is
`y^(12m)`.  Hence

`[x^(4m)]P=lambda_P y^(12m)=lambda_P y^(3p)` with `p=4m`.

After the harmless constant target scaling `P -> lambda_P^(-1)P`, it is
literally `y^(3p)`.  This is PROVED HERE by the binomial expansion and is
checked independently in `check_dictionary.py`.

## Verdict and first unsupported inference

**REFUTED as stated:** Corollary 7.13 does not by itself imply that the
repository literal chart, or a chart obtained from it by a fully explicit
named transformation, has `[x^p]P=y^(3p)`.

The corollary has the quantifier

`B=16 => there exists a specially normalized standard minimal pair`.

It does not say that every standard minimal pair has the displayed shape,
nor that its existential pair is source-automorphic to a separately given
counterexample.  Its proof uses the additional Corollary 5.21 normalization,
including the successor condition.  From the repository literal pair one
can explicitly apply only the Proposition 5.20 translation to make it
standard; that does not establish the Corollary 5.21 successor condition.
Alternatively, Proposition 4.7 supplies the condition through an
existential `phi`, but `phi` can change the Newton polygon and `[x^p]P`.

Consequently Corollary 7.13 excludes the thirteen squarefree cubic strata
only **conditionally**: it would do so if one proved that the repository
literal `d=4` pair already satisfies the full Corollary 5.21 normalization,
or that the required Proposition 4.7 automorphism can be chosen to be only
a `y`-translation (and tracked target scalings/translations).  A
`y`-translation cannot turn a squarefree root configuration into a triple
root because it preserves multiplicities.  No such choice theorem appears
in GGV v3.  This missing coordinate/quantifier bridge is the first
unsupported implication, so the transfer stops here.

No use of arXiv:2204.14178 is needed: the obstruction already occurs in
the exact v3 normalization preceding Corollary 7.13.

## Evidence status and nonclaims

- **QUOTED:** definitions and theorem/corollary content above, checked
  against both v3 PDF text and v3 TeX source.
- **PROVED HERE:** the degree/corner dictionary; the `B=16` specialization;
  the coefficient extraction from `R_0^m`; and the translation/shear
  identities.
- **OPEN:** compatibility of the repository literal chart with the full
  Corollary 5.21 normalization without a Newton-changing source map.
- **NON-CLAIMS:** no squarefree stratum is excluded unconditionally; no
  counterexample is constructed; no unrestricted JC2 progress is claimed.
