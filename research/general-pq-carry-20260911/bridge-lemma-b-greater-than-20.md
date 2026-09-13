# The bridge lemma: emptiness of the d=4 chart systems gives B>20 directly

13 September 2026 (repaired 14 September after review). **PROVED HERE
(conditional) at the stated scope, relative to GGV Corollaries 7.12 and
7.13 with Theorem 7.11 (QUOTED-CHECKED), the Makar-Limanov active-gcd
exclusion as consumed in `universal-finite-contact-active-gcd.md` section
6 (QUOTED-CHECKED through the polynomial-key bridge), the audited g=1
integrality theorem and the g=2 Type I pole exclusion (audited AUTHOR
PROOF): Sol one-shot, lane L-K, 232 exact arithmetic assertions;
independent Opus review CONDITIONAL PASS with three repairs applied below
(recorded in `chris-wave-independent-reviews-20260913.md`).** Outcome: the
publishable statement needs no minimality adapter.

**Theorem (conditional).** If for every coprime pair (m,n) with n>m>=2
the exact literal d=4 chart system is empty (F,G in the descent ring
A=C[x,xy,xy^2,xy^3-cy] with the support bounds, leading forms H^m, H^n,
H=r(r-lambda_0 w)^3, all zero strata retained, J_(r,w)(F,G)=-kappa*w with
kappa!=0), then GGV's B is not 16, hence B>20 by their dichotomy
(Corollary 7.12).

Audit of minimality uses in `unrestricted-minimal-source-front-end.md`:
degree-sum minimality is used exactly in (i) choosing a minimum-degree-sum
counterexample, (ii) excluding deg P | deg Q by a degree-lowering target
shear, (iii) excluding the positive-weight u=1, v>=2 branch by a source
automorphism lowering both degrees, and (iv) the strict-reduction summary
of section 8. Sections 4 to 6 (primitive top factors, rectangle,
arbitrary-gcd alignment, signed strip, depression, marked descent
identities) do not use it once the monomial top form is supplied. For B=16
take instead a GGV degree-gcd-minimal pair: Corollary 5.21 (built from
Propositions 3.7, 4.7 and 5.20) together with Theorem 7.11 and Corollary
7.13 supplies coprime 1<m<n, ordinary degrees (16m,16n), the rectangle
corner (4m,12m), monic top forms and the full polygon
conv{(0,0),(m,0),(4m,12m),(0,4m)}; the unique signed-strip endpoint, the
identity [x^p]P=lambda_P y^(3p) (hence [x^p y^(3p-1)]P=0) and even
[y^(3p-1)]P=0 (so kappa_0=0 without the residue theorem) are all read off
that polygon (review oracle A1); no y-translation is used after the
(4,-1) face is read off, since it would destroy that face; the literal
corner theorem uses no degree-sum minimality. Active-gcd sector: for the
GGV pair d=gcd(4m,4n)=4; the actual active gcd satisfies g | p by
definition and g | q because the leading Magnus mode r=q is active, so
g | d, and g<d by `universal-finite-contact-active-gcd.md` section 6 (13),
which invokes the QUOTED-CHECKED Makar-Limanov two-characteristic-pair
theorem through the polynomial-key bridge; hence g in {1,2}. With
Delta=2 this is g*Delta=2 (the cubic model) or g*Delta=4 with
(alpha,beta)=(1,3), i.e. Type I; Type II is (3,5) and is excluded by
ell_(1,1)(P)=(xy^3)^(4m). Descent is the only non-formal point: for g=1 the
theorem that P,Q are integral over C[x,R] does not use minimality, and for
g=2 the Type I pole exclusion gives the identical polynomial chart;
minimality enters `immersed-source-cyclic-keller-reduction.md` only when a
smaller Keller pair is compared with the minimal one, which the
certificates never use. Hence B=16 would produce a forbidden system. The
weaker inference "the degree-sum minimizer has gcd not 16, therefore
B!=16" is invalid on its own; the theorem above avoids it.

JC2 remains OPEN. Frozen lane files: candidate SHA256 `a5cd4c41fb72edc75e7c087dbb49f2a3d8cba41ad5e0bd1bfaceec1d3036519c`, checker
SHA256 `883c4703348ffedfa68a89a43a08426b6ef7d1e8446b03d1728b7676d2f227d9` (copied verbatim as `check_bridge_lemma_b_gt_20.py`).

The lane text follows unchanged.

---

# Candidate bridge audit (working draft)

MODE: REVIEW / REPAIR.

TERMINAL CLAIM: Determine the exact implication for GGV's global minimum
\(B=\min\{\gcd(\deg P,\deg Q):(P,Q)\text{ is a plane Keller counterexample}\}\)
of emptiness, for every coprime \((m,n)\), of the literal \(d=4\), shape
\((1,3)\) chart system.

ESTABLISHED (to be source-audited): the fixed chart certificates prove
emptiness for the systems they encode; a degree-sum-minimal counterexample is
the object used in the repository front end; GGV Proposition 4.7 and 5.20 are
reported to normalize a gcd-minimal pair with \(B=16\) to a standard pair
with rectangle corner \((4m,12m)\).

FIRST GAP: whether every hypothesis feeding the literal chart system follows
for that GGV-normalized gcd-minimal pair, without invoking degree-sum
minimality.

FALSIFIER: any chart input (rectangle, monic top forms, unique signed-strip
endpoint, the coefficient vanishing, or descent/integrality) whose available
proof genuinely uses degree-sum minimality and is not supplied by GGV's
gcd-minimal normalization.

FORBIDDEN INFERENCES: fixed-system certificates do not construct their chart
hypotheses; descent over a fraction field is not polynomial descent; zero
strata cannot be discarded; certificates independent of immersion do not
inherit an immersion hypothesis.

CHECK: dependency/source audit, plus only exact arithmetic checks needed to
confirm degree/gcd parameter bookkeeping.

## Audit table

The following predictions are stated before the arithmetic checker is run.

- **P1 (degree dictionary).** For coprime `m,n`, the GGV corner
  `(4m,12m)` / `(4n,12n)` gives ordinary degrees `16m,16n`, hence degree
  gcd exactly `16`.
- **P2 (chart determinant).** For `r=x*y^3-c*y`, `w=1/y`, the inverse is
  `x=w^2(c+r*w)`, `y=1/w`, and a constant original Jacobian `kappa`
  becomes `J_(r,w)(F,G)=-kappa*w`.
- **P3 (strict strip).** In the GGV polygon
  `conv{(0,0),(m,0),(4m,12m),(0,4m)}`, the functional `j-i` has its
  unique maximum `8m` at `(4m,12m)`.
- **P4 (depression).** A constant `y`-translation uniquely kills the
  coefficient immediately below the monic `y^(3p)` term in `[x^p]P`,
  without changing the rectangle or the upper-right corner.

| Input to corner theorem / finite system | Where obtained | Uses global degree-sum minimality? | Audit conclusion |
|---|---|---:|---|
| Positive proportional rectangles | Front end section 5 after the common top form; alternatively GGV Proposition 4.7 for a GGV-minimal pair | No in the rectangle argument. GGV 4.7 uses **gcd-minimality**, a different hypothesis. | Available if `B=16` by choosing a pair attaining `B` and applying GGV. |
| Monic top forms `(x*y^3)^p,(x*y^3)^q` | GGV's degree-preserving monomial normalization plus constant target scalings; also front end sections 3--5 | No after the normalization input is supplied. | Available for the GGV-normalized `B=16` pair. |
| Unique signed-strip endpoint | GGV Proposition 4.7's strict successor inequalities, preserved by Proposition 5.20; equivalently the full Corollary 7.13 polygon | No degree-sum minimality; Proposition 4.7 uses gcd-minimality. | The endpoint `(p,3p)` uniquely maximizes `j-i`; this is stronger than the weak strip inequality. |
| `[x^p*y^(3p-1)]P=0` | A constant source translation in `y`; after the full GGV face it is automatic because `[x^p]P=y^(3p)` | No. | Depression is degree preserving and does not delete a coefficient stratum. |
| Triple-root and `(4,-1)` faces | Literal corner theorem: Proposition 5.20, Proposition 6.1(9), Theorem 7.11, and face arithmetic | No. The theorem explicitly applies to any actual Keller pair satisfying its literal rectangle hypotheses. | Once the preceding inputs hold, the theorem forces the required `H^m,H^n` leading forms. |
| Literal chart polynomiality / descent `F,G in A_c=C[x,y] intersection C[r,w]` | For the cubic `g=1` sector, the source integrality theorem gives `P,Q` integral over `C[x,R]` and hence regularity at `w=0`; for `g=2` Type I, the separate pole exclusion gives `a=0`, hence the same polynomial chart. Membership in the intersection is then literal. | **No in these descent/integrality proofs.** Their hypotheses are actual Keller/source-chart hypotheses. Minimality is used later in the immersed reduction only to contradict a smaller counterexample, not to prove integrality or chart polynomiality. | This is not a consequence of polygon support alone, but the repository supplies it independently of degree-sum minimality for the two `B=16` sectors. |
| Finite support, forced top slices, row bounds, root-projection normal form | `chart-polygon-consequences.md` and `uniform-chart-reduction-and-n5-witness.md` | No; conditional only on literal chart, polygon, descent, and Keller determinant. | The certificates do not use immersion and retain all constants/zero strata. |

### Every use of degree-sum minimality in `unrestricted-minimal-source-front-end.md`

1. Section 2 chooses a counterexample minimizing `deg(P)+deg(Q)` (existence
   follows from well-ordering).
2. Section 2 excludes `deg(P) | deg(Q)` (including equal degrees): the
   target shear lowers the second degree, and global degree-sum minimality
   supplies the contradiction.
3. Section 3 excludes the positive-weight case `u=1, v>=2`: the displayed
   polynomial source automorphism lowers **both** component degrees, and
   global degree-sum minimality supplies the contradiction.
4. Section 8's statement that reciprocal-slope branches are excluded by a
   strict reduction is a summary of the preceding reduction use, not a new
   use.

Sections 4--6 (two positive primitive multiplicities, rectangle theorem,
arbitrary-gcd alignment, signed strip, constant translations, and the
literal/marked descent identities) do not invoke degree-sum minimality once
their common monomial top input is present. In particular, minimality is not
used to prove the descent equations. The later theorem `P,Q` integral over
`C[x,R]` in `active-gap-two-finite-source-model.md`, sections 1--3, likewise
does not invoke it. The word “minimal” reappearing in the immersed cyclic
reduction is used only at its final strict-degree contradiction, after chart
polynomiality has already been proved.

## Candidate theorem and bridge verdict

### Precise chart-exclusion theorem

Let `B` be GGV's minimum of `gcd(deg P,deg Q)` over polynomial Keller
counterexamples over `C`, with `B=infinity` if none exists. Assume the
quoted GGV results `B=16 or B>20`, Propositions 4.7 and 5.20, and Theorem
7.11 / Corollary 7.13 at the scopes recorded in
`ggv-literal-chart-corner-theorem.md`.

For `c,lambda,kappa in C*` and coprime integers `1<m<n`, put

    p=4m, q=4n,
    r=x*y^3-c*y, w=1/y,
    H=r*(r-lambda*w)^3.

Suppose the following universal certificate statement has been proved:
there do not exist `F,G in C[r,w]` such that

1. `F,G` lie in the literal descent ring
   `A_c=C[x,y] intersection C[r,w]` under
   `x=w^2(c+r*w), y=w^(-1)`;
2. `deg F=p`, `deg G=q`, `deg_w F=3m`, `deg_w G=3n`, and, writing
   `F=sum F_j(r)w^j`, `G=sum G_j(r)w^j`,
   `deg_r F_j<=p-j`, `deg_r G_j<=q-j`;
3. `F^top=H^m`, `G^top=H^n`, together with all forced top-slice
   identities implied by descent (equivalently: the exact support/top/descent
   system of `chart-polygon-consequences.md`, with no coefficient or zero
   stratum removed);
4. `J_(r,w)(F,G)=-kappa*w`.

Then no polynomial Keller counterexample has degree gcd `16`, and hence
`B>20` (where `infinity>20`). The normalization `c=lambda=1` may replace
the quantification over nonzero `c,lambda` only after the invertible
diagonal scaling proof recorded with the chart certificates.

This is the publishable statement delivered by certificates for **all**
coprime `(m,n)`. A theorem only for selected pairs such as `(2,3)`, `(2,5)`,
and `(2,7)` has only those fixed-system consequences.

### Bridge proof

Assume for contradiction that `B=16`. Choose a GGV-minimal polynomial
counterexample attaining `B`. Proposition 4.7 and Proposition 5.20 (or
directly Corollary 7.13) give a degree-preserving polynomially normalized
standard pair with coprime `1<m<n` and corner `(4m,12m)`, and ordinary
degrees `(16m,16n)`. This step uses gcd-minimality, which is automatic for
a pair attaining `B`; it does not use global degree-sum minimality.

The GGV rectangle/strict-successor data provide the rectangle, monic corner
and unique signed-strip endpoint. A constant `y`-translation provides the
depression coefficient condition. The literal corner theorem, whose proof
uses Proposition 5.20 and universal Theorem 7.11 but no minimality, supplies
the `(4,-1)` faces and pure highest-`x` rows. Equivalently Corollary 7.13
already supplies the two faces for its chosen representative.

The only non-formal bridge is polynomial descent. Polygon support by itself
does **not** imply `F,G in C[r,w]`. At the repository's proved scopes, the
`g=1` cubic sector is covered by the actual-source integrality theorem
`P,Q` integral over `C[x,R]`; its proof does not use degree-sum minimality.
The only other `B=16` sector is `g=2` Type I; the proved pole exclusion
forces its pole coefficient to zero and yields the identical polynomial
chart. These are precisely the two sectors recorded in
`chart-polygon-consequences.md`, section 7. Hence the chosen GGV pair yields
`F,G` satisfying the universally empty system, contradiction. GGV's
dichotomy then gives `B>20`.

It is logically unnecessary to prove that **every** gcd-16 counterexample
lands in the chart: existence of one chart representative under `B=16`
already contradicts universal emptiness. Proposition 4.7 in fact starts
from every GGV-minimal pair, but the existential consequence is sufficient.

### What would remain if descent coverage were not accepted

The weaker statement

> the degree-sum-minimal counterexample has degree gcd different from 16

does **not** imply `B!=16`: a different counterexample can attain the
minimum degree gcd. Minimizing degree sum inside the gcd-16 subclass does
not repair this unless every reduction/normalization is proved to preserve
degree gcd 16, which the immersed quotient does not.

The exact missing lemma would instead be:

> **GGV-to-literal-chart coverage lemma.** If `B=16`, then for some coprime
> `1<m<n` and nonzero `c,lambda,kappa`, a GGV-minimal counterexample has a
> degree-preserving polynomial normalization whose literal transforms
> satisfy conditions 1--4 of the chart-exclusion theorem, including full
> descent and every active-gcd/zero-coefficient sector.

The requested sources supply this lemma by combining GGV normalization,
the minimality-free corner theorem, the minimality-free `g=1` integrality
argument, and the `g=2` Type-I pole exclusion. No “minimal within a suitable
sense” lemma is needed.

## Check result

`python3 -B check_candidate.py` reports `PASS: 232 exact assertions`.
These checks verify only the degree dictionary, chart Jacobian, generator
identities, polygon functional, and depression arithmetic. The universal
bridge is the source audit and proof above, not finite computation.

## Verdict

**PASS / REPAIR.** Universal emptiness of the exact literal `d=4` chart
systems implies `B>20` directly. The wording in the existing chart notes
that mentions only the degree-sum-minimal counterexample is sound at that
narrow scope but is not the strongest consequence. The repaired bridge
changes the chosen representative from degree-sum-minimal to GGV
degree-gcd-minimal and observes that all subsequent chart inputs used here
are independent of degree-sum minimality.

FIRST BAD BRIDGE in the weaker promotion: “the degree-sum-minimal
counterexample has gcd not 16, therefore `B!=16`.” This implication is
invalid. Its surviving conditional suffix is the fixed-chart exclusion;
the exact repair is the GGV-to-literal-chart coverage argument above.
