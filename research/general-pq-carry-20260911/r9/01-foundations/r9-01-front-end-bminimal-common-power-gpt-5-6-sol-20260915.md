# R9/01 front end: B-minimal witness and native common power

Status: AUTHOR PROOF relative to the explicitly identified QUOTED-CHECKED GGV preparation/starting-corner imports. No repository status is promoted here.

Base main SHA: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-01-foundations-20260915`.

## Theorem

Assume there exists a polynomial Keller counterexample over `C`, i.e. a pair `F=(P,Q)` with `J(P,Q)=kappa in C*` which is not a polynomial automorphism. Then there is a counterexample `F0=(P0,Q0)` with the following properties.

1. `B=gcd(deg P0,deg Q0)` is the minimum degree gcd among all polynomial Keller counterexamples. No degree-sum minimality is used.
2. After the reviewed GGV/H6 preparation, `F0` is a standard polynomial `(m,n)`-pair with `1<m<n`, `gcd(m,n)=1`, the reviewed source rectangles, nonzero monomial top vertex and strict upper successor.
3. All preparatory source/target operations are explicitly invertible polynomial affine operations (plus nonzero target scalings) at the H6 reviewed scope, so counterexample status and `kappa!=0` are preserved. The actual Newton corner is frozen only **after** preparation; no earlier corner is claimed to survive.
4. The actual GGV starting corner has primitive normal `(rho,-h)`, `rho>h>=1`, positive common weight `W`, native lower endpoint `r0>s0>=0`, and leading faces of the form

   `A=a_m R^m`, `B=a_n R^n`

   for one polynomial homogeneous form `R`. The common-power assertion follows directly from the Keller equation, homogeneity and `gcd(m,n)=1`; it need not be imported as an additional research hypothesis.
5. The universal H9/H10 assembly needs no small-corner classification, bounded corner table, eigenform numerical bound, global successor-power chain, Corollary 7.13 classification, or Remark 7.14 list. Those may sharpen the necessary envelope but are not load-bearing because H9 and H10 are quantified over every marked corner of the H6 atlas.

## Proof

### 1. B-minimality is well-defined and is not degree-sum minimality

For a Keller pair with `kappa!=0`, neither component is constant, so both ordinary degrees are positive. If counterexamples exist, the set

`S={gcd(deg P,deg Q): (P,Q) is a polynomial Keller counterexample}`

is therefore a nonempty subset of the positive integers. By well-ordering it has a least element `B`; choose a counterexample attaining it and order the two components by degree. This is the only minimization performed here.

The reviewed H6 section 1 then invokes GGV v3 Proposition 4.7, Proposition 5.20 and Corollary 5.21 at exactly this **degree-gcd-minimal** scope. The independent H6 review `controller-uniform/reviews/h6-astra.md` checked those applications against the GGV source excerpts: Proposition 4.7 supplies the degree-preserving standard `(m,n)` representative with coprime `m,n` and strict successors; Proposition 5.20 supplies the polynomial standardizing translation; Corollary 5.21 supplies existence of the standard B-minimal polynomial pair. The review explicitly rejects replacement of this premise by degree-sum minimality.

### 2. Preparation preserves the counterexample property

H6 records the affine source normalization, the standardizing translations and the nonzero target scalings on the actual selected pair. Abstractly write the resulting map as

`F' = T o F o U`,

where `U` and `T` are polynomial affine automorphisms (target diagonal scalings/translations included). If `G'` were a polynomial inverse of `F'`, then

`G = U o G' o T`

would be a polynomial inverse of `F`, because

`G o F = U o G' o T o F = U o G' o F' o U^(-1) = id`,

and

`F o G = T^(-1) o F' o G' o T = id`.

Conversely an inverse of `F` transports to `U^(-1) o G o T^(-1)`. Hence polynomial automorphy/nonautomorphy is preserved both ways. The chain rule multiplies the Keller constant by the nonzero determinants/scalings of these affine maps, so it remains nonzero.

The H6 review also verifies that the GGV representative is degree-preserving at the point where B-minimality is consumed. Therefore the prepared pair still attains B. We freeze its actual starting corner only after these operations. No claim that a corner of the unprepared witness survives is needed.

### 3. Starting-corner import: exact scope

The reviewed H6 source audit verifies GGV Proposition 6.1/Definition 6.2 at the selected standard pair: there is an actual starting triple with primitive normal `(rho,-h)`, `rho>h>=1`, positive component weights in the ratio `m:n`, a common native face, and integral endpoint data with `r0>s0>=0` at the lower endpoint. The pair is still the same prepared B-attaining witness.

The extra numerical filters of GGV 6.4--6.9 and 7.6--7.11 are valid only at their stated hypotheses and may be retained as necessary marks, but they are not needed in the logical assembly below. In particular, `A0=T` is never inferred.

### 4. Native common-power lemma proved here

Let the two nonzero starting faces be `A,B in C[x,y]`, homogeneous for the primitive derivation

`D=rho*x*d/dx-h*y*d/dy`,

with

`D(A)=mW A`, `D(B)=nW B`, `W!=0`, `gcd(m,n)=1`.

The endpoint data give

`W=rho*r0-h*s0=rho*(r0-s0)+(rho-h)*s0 >= rho`,

because `r0>s0>=0`. Hence

`(m+n)W-(rho-h) >= (m+n-1)rho+h > 0`.

For the `(rho,-h)` grading, a Jacobian bracket lowers total weight by `rho-h`. Therefore the highest possible homogeneous weight of `J(P0,Q0)` coming from the two leading faces is `(m+n)W-(rho-h)>0`, and its component at that weight is exactly `J(A,B)`. But the full bracket is the nonzero constant `kappa`, which has weight zero. Its positive-weight component must vanish, so

`J(A,B)=0`.

The Euler identity gives

`D(A) B_y-A_y D(B)=rho*x*J(A,B)=0`.

Therefore

`m A B_y=n B A_y`,

so in the fraction field

`d/dy (B^m/A^n)=0`.

Thus `B^m/A^n` belongs to `C(x)`. It has D-weight zero, while on `C(x)` the derivation is `rho*x*d/dx`; characteristic zero and `rho>0` force this rational function to be a nonzero scalar `c`. Hence

`B^m=c A^n`.

The UFD `C[x,y]` and `gcd(m,n)=1` now force every irreducible valuation of `A` to be divisible by `m` and every corresponding valuation of `B` by `n`. Constants may be absorbed separately. Therefore there are `R in C[x,y]` and `a_m,a_n in C*` with

`A=a_m R^m`, `B=a_n R^n`.

Applying D to the first identity gives `D(R)=W R`. No genericity or root-separation assumption was used, so repeated roots and zero internal coefficients are retained.

### 5. Why eigenform and deeper successor data are not hidden premises

The H9 packet states its terminal claim for **every marked corner c of the atlas and every coprime (m,n)**. The H10 packet states its terminal claim, under H9, for **every marked corner c and every coprime (m,n)**. Thus an actual prepared witness only needs to reach its actual H6 marked corner and complete U1/R7 system.

The following statements are consequently not prerequisites of the two-open-arrow assembly:

- a bounded enumeration of corners or Theorem 7.11 small-corner elimination;
- the auxiliary eigenform's numerical multiplicity bounds;
- a global successor-power chain or the Corollary 7.13 B=16 equality;
- Remark 7.14's unproved lists;
- polynomial descent into the old narrow d=4/H5 charts.

The **strict upper successor of the prepared standard pair remains load-bearing**, but only for the R7 translation theorem's pure highest-y row. Its applicability is part of the reviewed H6/GGV preparation above. No deeper successor classification is used.

This proves the theorem. QED.

## Provenance boundary

A fresh direct arXiv fetch was attempted in this run and failed with HTTP 503. Therefore this note does not claim a new primary-source transcription. The imported statements are admitted through the existing independent H6 review, which explicitly checked the quoted GGV v3 propositions/corollaries against source excerpts/TeX and recorded their precise hypotheses. The unregistered R8 R2 notes are not promoted or used as premises here.

## FIRST GAP after this theorem

There is no remaining front-end research hypothesis before the reviewed H6/R7/U1 same-pair equivalence except the quoted GGV preparation and starting-corner existence at the exact reviewed scope. The next task is the arrow ledger and terminal logic: state H9 and H10 exactly as the only research hypotheses, derive contradiction for the B-minimal witness, and turn absence of counterexamples into all four polynomial inverse identities without adding a hidden `mu=1` or finite-etale hypothesis.

## PERSISTENCE DECISION

FOLLOW THROUGH. Reason: the front end is now separated into elementary well-ordering/common-power arguments and a narrow, independently audited GGV import; optional corner numerics have been removed from the load-bearing chain. Next executable step: prove the two-open-arrow composition and four-identity suffix, then record the minimal dependency ledger.
