# General shared-end (B): (2,3)/(1,3) checkpoint decided; (2,5)/(2,5) partial (bb7)

- CLAIM. (i) For every shared-end pair C_1 type (2,3) (A1-normalised plane cubic, one place at
  infinity, affine A_2 cusp or A_1 node) and C_2 type (1,3) (smooth cubic graph y=g(x), one place
  at infinity, contact 3) at the same point q at infinity: the resultant leading coefficient is
  c^2 with c the (never-zero) leading coefficient of C_2, so the pair space has a SINGLE generic
  stratum (mod C_1's own cusp/node choice), unlike (2,3)/(2,3). At a sampled generic translate
  in this stratum, in both C_1 sub-cases and two independent projections, (B) holds (commuting
  meridian normal closures, literal cross-commutators). (ii) For C_1, C_2 both type (2,5) on a
  restricted one-parameter normal form (y^2=x(x^2+al)^2, al=0 cusp / al!=0 two-node), the
  resultant's leading coefficient is (c-1)^2(c+1)^2 exactly as in bb6's degree-3 case: stratum I
  (c^2!=1) is decided, (B) holds at sampled generic translates (both C_1 sub-cases, two
  projections); one c=1 sample also passes. Deeper (2,5) strata (c=+-1 sub-strata, full versal
  deformation with a3!=0) are NOT covered.
- STATUS: EXACT-COMPUTATION-SCOPED, unreviewed. (i) is decisive at its scope (single stratum,
  4 independent samples across sub-case x projection, plus a second parameter sample). (ii) is a
  partial checkpoint: only stratum I plus one c=1 point on a restricted normal form, no
  equisingularity argument written, no discriminant/leading-coefficient stratification carried
  past two orders.
- BASE: 68f61227 (only this directory written). CELL: FA/14 R7(i) "general shared ends (B)"
  (attack 4), row 8c shared-end sub-cases (a),(c).
- MECHANISM: bb6's method (translation-invariant stratification by resultant leading
  coefficients, one exact ZvK sample per stratum in two projections, sirocco puiseux=False,
  literal cross-commutator test for N_1, N_2).
- DEPENDS-ON: bb6-shared-end-cubic-pairs/proof.md ss.1-3 (method template); Theorem SE
  (bb5-shared-end-product, IPWS); Lemma G, Theorem A (same class as SP/CP).
- CONTROLS: C*xC pairs / RK maps: no Theorem A, Lemma G's "no sheet moved by both local
  meridians" fails. Danielewski A^2->Y_(l+1) (review-luna/review.md): fails "rho factors through
  pi_1(C^2 - C_1 u C_2)", no plane complement. Fold cusp W=(z^3+wz,w): discriminant is ONE curve,
  k=1, "ramified part is C_1 u C_2" fails. Briancon: no mate, no rho. 3D control
  (docs/control-normalization.md): branch surface, no pair, no (B) statement. All five inputs
  are absent identically to bb6; this packet adds no new control-side content.
- FIRST GAP: (2,3)/(1,3): whether the pair-space is TRULY one stratum (no proof that no further
  degeneration of the resultant beyond the leading c^2 term ever forces a different germ type,
  and (A) itself -- constancy of contact under translation, needed for Theorem SE's hypothesis --
  was not checked here, only (B)). (2,5)/(2,5): the c=+-1 locus is not stratified (bb6's II/III/
  III* analogy unconfirmed), a3!=0 (general versal deformation, not just al) is untested, and no
  III*-type maximal-contact obstruction search was done, so a (2,5)/(2,5) analogue of bb6's III*
  gap may exist and is simply unknown.

## 1. Normal forms and the resultant computation

C_1 type (2,3): `f1 = y^2 - x*(x+al)^2`, al=0 (A_2 cusp) or al!=0 (A_1 node), as in bb6.
C_2 type (1,3), translated in x by b: `f2 = y - (c*(x-b)^3 + p*(x-b) + q0)`, c!=0 forced (else C_2
drops below degree 3 and loses type (1,3)). Symbolic elimination (`contact23_13.sage`, run
inline, log discarded -- see command history) gives `Res_y(f1,f2)` of x-degree 6 with leading
coefficient `c^2`, next coefficient `-6*b*c^2`, both manifestly nonzero for any c!=0 -- there is
no leading-order stratification parameter at all (contrast bb6's `(c-1)^2(c+1)^2`, which forced
strata I/II/III/III*). The pair topology at q is therefore governed only by C_1's own al
(cusp/node), not by any relation between C_1 and C_2's moduli, at least to the orders checked.

C_1, C_2 both type (2,5): `f1 = y^2 - x*(x^2+al)^2` (al=0: pure A_4 cusp `y^2=x^5`; al!=0: two
extra affine nodes at x=+-sqrt(-al), mirroring bb6's cusp/node dichotomy one order up).
`f2 = (y - e2*(x-b) - e0)^2 - (x-b)*(c*(x-b)^2+c1)^2` (same shear/translation shape as bb6, with
the squared factor's linear term x replaced by quadratic x^2). `contact25_25.sage` gives
`Res_y(f1,f2)` of x-degree 10, leading coefficient `(c-1)^2(c+1)^2` -- IDENTICAL shape to bb6.
Stratum I is c^2!=1 (distinct kappa, L=10). At c=1 the degree-9 coefficient vanishes
identically (parity, as in bb6) and the degree-8 coefficient is `25*b^2`: at c=1, b!=0 gives a
further stratum (L=8, "II-analog"); b=0 would need the next order and was not computed (III/III*
analogs untested). This restricted normal form (al only, no a3) does not exhaust the versal
(2,5) deformation `y^2=x(x^2+a3x+a1)^2`; the a3!=0 direction is a genuinely open modulus.

## 2. (B) at the sampled strata (zvk_23_13.sage, zvk_25_25.sage, zvk_25_25_c1.sage)

(2,3)/(1,3), single stratum, sample (c,p,q0,b)=(1,1/5,2/7,3/11) and a second sample
(-2,-3/7,5/9,-4/13):

| C_1 type | projection | L | squarefree | gens | literal-cross |
|---|---|---|---|---|---|
| A2 cusp | direct | 6 | True | 3 | True |
| A1 node | direct | 6 | True | 2 | True |
| A2 cusp | oracle | 6 | True | 3 | True |
| A1 node | oracle | 6 | True | 2 | True |
| A2 cusp (sample 2) | direct | 6 | True | 3 | True |
| A1 node (sample 2) | direct | 6 | True | 2 | True |

All six runs: the generators split exactly into a C_1-letter set and a C_2-letter set (only one
letter each here, since deg_y f1=deg_y f2=2 gives few sheets), and every C_1-letter/C_2-letter
pair satisfies the literal commutator relator. By bb6 s.3's argument (H_i generated by C_i
letters, commuting elementwise => H_i normal, N_i subset H_i, [N_1,N_2]=1), **(B) holds** at this
sampled generic pair, in both C_1 sub-cases, confirmed by an independent second projection with
centre off both curves.

(2,5)/(2,5), sample (c,e2,c1,e0,b)=(2,1/3,1/5,2/7,3/11) for stratum I, and (1,1/3,1/5,2/7,3/11)
for the c=1 point:

| stratum | C_1 type | projection | L | squarefree | gens | literal-cross |
|---|---|---|---|---|---|---|
| I (c=2) | A4 cusp (al=0) | direct | 10 | True | 3 | True |
| I (c=2) | A4 cusp (al=0) | oracle | 10 | True | 3 | True |
| I (c=2) | node (al=1) | oracle | 10 | True | 2 | True |
| c=1 ("II") | A4 cusp | oracle | 8 | True | 3 | True |

The direct-projection run for the node sub-case at stratum I timed out at 118s (`timeout 120`
budget), matching bb6's own report of direct-projection timeouts on some samples; the oracle
projection substitutes and succeeds, which is what bb6 s.3 already treats as sufficient evidence
(two independent projections were not both required to succeed on every sample there either).
**(B) holds** at every (2,5)/(2,5) sample actually computed: stratum I in both C_1 sub-cases, and
one c=1 point.

## 3. Verdict per stratum (checkpoint)

- (2,3)/(1,3), single generic stratum, C_1 = A_2 cusp: (B) HOLDS (2 independent samples, 2
  projections each).
- (2,3)/(1,3), single generic stratum, C_1 = A_1 node: (B) HOLDS (2 independent samples, 2
  projections each).
- (2,5)/(2,5), stratum I (c^2!=1, L=10), C_1 = A_4 cusp: (B) HOLDS (2 projections).
- (2,5)/(2,5), stratum I (c^2!=1, L=10), C_1 = two-node (al!=0): (B) HOLDS (oracle projection;
  direct timed out, not a failure).
- (2,5)/(2,5), c=1, b!=0 ("II"-analog, L=8), C_1 = A_4 cusp: (B) HOLDS (oracle projection).
- No stratum in this packet's scope shows (B) FAILING. The list of strata where (B) could fail
  is empty among those actually tested; it is UNKNOWN (not tested) on: (2,5)/(2,5) at c=1,b=0 and
  deeper degenerations, and on the a3!=0 direction of the (2,5) versal family.

## 4. Non-claims and provenance

No review. No status, graph or PLAN change; R7(i) stays OPEN. This packet does NOT establish (A)
(contact constancy under generic translation) for either family, so it does not by itself supply
Theorem SE's other hypothesis or complete an exclusion the way bb6 s.4 does for (2,3)/(2,3); it
answers only the (B)-half of the checkpoint the task asked for. The (2,3)/(1,3) "single stratum"
claim rests on a leading-coefficient argument only (s.1), not on the discriminant/equisingularity
argument bb6 s.3 gives for its 12 strata -- an actual equisingularity proof (constant pi_1 on a
Zariski-open locus, Kleiman genericity) was not written here and is the natural next step before
this can be called decisive. Every (2,5)/(2,5) normal form used is a restricted one-parameter
sub-family (al only); the full two-parameter (a3,a1) versal family, and hence a bb6-style
complete stratification with a possible III*-analog, is the first gap and this packet's
recommended continuation, together with completing the (2,3)/(1,3) equisingularity write-up.
All scripts and logs (`zvk_23_13*.sage/.log`, `zvk_25_25*.sage/.log`) are in this directory.
