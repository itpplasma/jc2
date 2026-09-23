# Per-pair degree filters from standard-pair corner tables

23 September 2026. AUTHOR-PROOF, awaiting fresh independent review.
Owner: gghv_table_scope_astra_low. Reader: the independent mathematical reviewer.
No authority, promotion, or route-ledger changes are made here.

The corner tables classify standard pairs. Applying them to degrees in an
arbitrary polynomial coordinate system needs a normalization argument. This
packet reconstructs that argument, proves the ratio-2:3 floor used by the
common row-8c chart, and excludes its broader d=8 branch.

## 1. Primary sources and scope

The exact PDFs are retained under `sources/`; hashes are in `freeze.json`.

- GGV, *On the shape of possible counterexamples to the Jacobian Conjecture*,
  [arXiv:1401.1784v3](https://arxiv.org/pdf/1401.1784v3), 30 May 2016:
  Definition 4.3, printed p.15; Proposition 4.7 and proof, pp.16–18;
  Proposition 5.20 and Corollary 5.21, p.29. The published 2017 PDF could not
  be retrieved; this packet pins its argument to this primary preprint version.
- GGHV, *Some algorithms related to the Jacobian Conjecture*,
  [arXiv:1708.07936v1](https://arxiv.org/pdf/1708.07936v1), 26 August 2017:
  Theorem 2.20, pp.12–14; Remarks 2.22–2.24 and Definition 2.25, pp.14–17;
  section 5, pp.24–26; section 6, pp.27–29.
- GGHV, *Increasing the degree of a possible counterexample to the Jacobian
  Conjecture from 100 to 108*,
  [arXiv:2204.14178v1](https://arxiv.org/pdf/2204.14178v1), 29 April 2022:
  Theorem 2.1, p.2, and its table, p.3.

Theorem 2.20 applies to every standard (m,n)-pair. Its hypotheses contain no
global-minimum condition. Its admissibility machinery and section 3 family
restrictions therefore apply at that scope. The preceding discussion of the
minimum B supplies an application, not a restriction of Theorem 2.20.
Sections 5–6 enumerate those admissible chains and their allowed ratios.
The standard-pair convention, including m,n>1, must still be supplied.

GGV Proposition 4.7 is stated for a globally minimal pair, and guarantees
degree preservation there. Its proof contains the weaker normalization for
nonminimal pairs reconstructed below. Calling the full stated proposition
universal would be an incorrect citation.

GGHV22 Theorem 2.1 is stated for every counterexample: the maximum ordinary
degree is at least 125 unless the degrees are (72,108), up to exchange.
This is a primary-checked quoted theorem. The present packet checks the
normalization and table-scope issue, not every elimination or enumeration
behind that theorem. Its eliminations are retained as external dependencies.

## 2. Nonminimal normalization lemma

Let (P,Q) be a noninvertible plane Keller pair over C whose ordinary degrees
have reduced ratio m:n, with coprime m,n>1. There is a standard pair
(P0,Q0), obtained by a polynomial source automorphism, with rectangle
corners m(a,b), n(a,b), where a,b are positive integers and a<b. If G is
the gcd of the original degrees, then

    G0 = a+b <= G,    deg P0=mG0,    deg Q0=nG0,
    G = Ma+Nb,

where M,N are the positive degrees of the two coordinates of the inverse
source automorphism. Thus both degrees do not increase, and their reduced
ratio is unchanged. If G=G0 then M=N=1. If the inverse is nonlinear, then

    G >= G0 + min(a,b).

Proof. The beginning of the proof of Proposition 4.7 uses only that the pair
is a counterexample. Its cited rectangle theorem produces an automorphism
and a corner (A,B) with support of the transformed P contained in
[0,A] x [0,B], containing (A,B), and 0<A<B. The same proof, through
(4.9) and (4.12), gives a common rational ratio and the analogous rectangle
for Q. Write the corners m0(a,b), n0(a,b) with coprime positive m0,n0.

Let psi be the inverse source automorphism and let M=deg psi(x),
N=deg psi(y). Both are positive. Every support monomial other than the
rectangle corner has strictly smaller M,N-weight: each exponent is bounded
by its corner exponent and at least one inequality is strict. The substituted
corner has degree equal to its weight, with nonzero leading coefficient in
the integral domain C[x,y]. Therefore it cannot cancel against another term.
Consequently the original degrees are

    m0(Ma+Nb), n0(Ma+Nb).

This identifies m0,n0 with the original m,n, in their original order; in
particular they exceed one. The transformed pair is thus an (m,n)-pair under
Definition 4.3. No minimality has been used. The end of Proposition 4.7
uses minimality precisely to force equality of the original and transformed
gcds; we do not make that step.

Proposition 5.20 now makes the pair standard by a translation y -> y+lambda,
preserving degrees and en10. This translation preserves the support
rectangles and their nonzero corner terms as well. Applying the same
positive-weight argument to the inverse of the complete normalization gives
the displayed formula. Since a,b>0 and M,N>=1, its inequalities and equality
case follow. All maps are polynomial source automorphisms, so they preserve
Keller status and noninvertibility. QED.

This proof uses the rectangle theorem quoted inside Proposition 4.7 as an
external geometric dependency. It reconstructs its application, not an
independent proof of that theorem.

## 3. The G=16 exclusion at every ratio (2,s)

No noninvertible plane Keller pair has ordinary degree ratio 2:s and gcd 16,
for any odd integer s>1.

Indeed the lemma produces a standard pair with the same ratio and G0<=16.
The per-pair Heitmann bound, already imported in the repository, gives
G0>=16. Thus G0=16. Section 5 of GGHV17 lists exactly one family with
a+b=16: F1, with corner (4,12) and allowed ordered ratios

    (m,n)=(2j+3,3j+4), j>=0,

or their exchange. Neither entry equals 2. This contradicts the preserved
reduced ratio (2,s). This exclusion uses the full unbounded family, not the
section 6 cutoff. In particular G=16 at ratio 2:3 is excluded.

For the exact Theorem T chart with d=8, the existing reviewed bookkeeping
gives g=4, r=2, odd positive s, and G in {16,17}. The case G=16,s>1 is
excluded above for every s. The case s=1 is already excluded by the reviewed
fixed-output degree bound, because the second output then has degree 16.
The G=17 cases are excluded by the existing separately reviewed prime-gcd
adapter (including its s=1 treatment). Consequently d=8 is excluded in the
Theorem T chart even without the additional TD ratio-2:3 hypothesis.
The former s>=9 floor was a weaker consequence; (32,144) is also excluded
by this argument. No arbitrary row-8c chart-production claim is made.

## 4. Ratio 2:3 and the inverse-automorphism gap

For any noninvertible plane Keller pair with ordinary degrees (2G,3G),
either G=36 or G>=42.

Suppose G<=41. The lemma produces a standard pair with ratio 2:3 and
G0<=41. Its maximum degree is below125. The GGHV17 tables, followed by
the GGHV22 eliminations at standard-pair scope, leave only G0=36.
Section 6 lists the two possible initial corners of sum36 as (8,28) and
(9,27), allowing exchange of the output ordering. Retaining both corners
is conservative; one is further eliminated in GGHV22.

If the inverse source automorphism is affine, G=36. Otherwise the lemma gives

    G >= 36+min(a,b) >= 44,

contradicting G<=41. This excludes G=37,38,39,40,41, as well as all G<36.
It does not require an arbitrary original pair to have its original degrees
in the standard-pair table.

On the common exact chart of Theorem T and TD(iv), their reviewed inputs
give d=2g, u-degrees (2g,3g), total degrees (2G,3G), and

    16 <= G <= 4g+1 = 2d+1.

Thus the first numerical possibility has d=18, g=9, G=36, and degrees
(72,108). For the alternative G>=42, even d must be at least22.
The existing prime-gcd adapter can additionally restrict G>=42 to composite
values. It is a separate dependency. The exceptional degree pair is retained
as a possibility, not realized or excluded.

## 5. H108 and the first bad bridge

The first invalid general transfer would be: a nonminimal counterexample
normalizes to a standard pair with the same degrees because Proposition 4.7
says so. It does not say so without minimality. The inequality lemma repairs
that transfer, and the corner gap supplies the equality information needed
for the near-exception values 37–41.

H108, the per-pair maximum-degree lower bound 108, is explicitly a consequence
of the universally stated GGHV22 Theorem 2.1. This audit finds no reason to
replace that quoted theorem by a B-minimal statement. Independently, for
nondividing degree ratios, normalization does not increase either degree,
so the lower bound on standard pairs passes directly to the original pair.
For arbitrary pairs with dividing degrees, the usual repeated triangular
target degree reduction is an additional producer before applying our lemma;
its complete proof is not reconstructed here. Therefore this packet does not
claim an independent all-pair proof of H108 from the tables alone.

Likewise this packet does not independently reprove the entire universally
stated 125-or-exception theorem. Its narrower per-pair conclusions above have
their source-normalization steps supplied explicitly.

Closest controls are the retained (72,108) numerical exception and a
nonlinear inverse applied to a rectangle: the latter increases G and exposes
why degree preservation needs proof. These are not asserted counterexamples.
The argument is plane-specific through the rectangle theorem, standard-pair
corner theory, and the cited plane degree eliminations; it supplies no
dimension-free inversion claim. No exact computation is decisive.

Local consumers read: Theorem T in
`research/coord-20260922/bb7-c3-faber-prime-degree/proof.md`; the combination
review in `research/autonomous-20260923/row8c-d18-combination-review-luna/review.md`;
and the source-pinned GGHV adapter in
`research/autonomous-20260923/d8-g16-gghv-bound-low/proof.md`.
Their common-chart production assumptions and quoted literature dependencies
remain explicit. Freeze data identifies the exact versions used.
