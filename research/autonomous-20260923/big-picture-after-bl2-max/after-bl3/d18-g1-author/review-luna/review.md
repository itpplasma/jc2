# Independent Luna review: D18 G1' full-corner adapter

**VERDICT: PASS**

## Frozen inputs

Reviewed the frozen `proof.md` at SHA-256
`536aef7757d13c678a8e5142a1681e7e5d5daa7233a6a1151116cf912c266c4d`,
`candidate.patch` at SHA-256
`13b8b5dbb2a44befe59d188514305d50d9706d84ff5f2abd2db1d69f849ab219`,
and `source-inputs.patch` at SHA-256
`0002d83bc5c7c1ad49d724d28747184651524dcbd84435ebd56531b34298ddfc`.
All three hashes match `freeze.json`; the stated base commit
`98bc6dc2197fc0f0b75e731c8288b781e6f709aa` exists in the checkout.
The primary PDFs match the pinned hashes: GGV17 v3
`8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60`,
GGHV17 v1
`e04e3bfd88c62346c467ec7c32f5bb236cdcb2ee4796525408c0c8d68632fcdb`,
and GGHV22 v1
`ac18e80cc2391f204f73b908a6a6557eb1141d9fbb5ebdb9f6e0a22121db80bd`.
I read the cited statements and proofs in those versions, as well as the
frozen G3 pass and the scoped source-line-injectivity review.

## Reviewed scope

For a noninvertible polynomial Keller pair already satisfying the exact
original-plane D18 chart contract, including the common chart expansion,
u-degrees `(18,27)`, ordinary degrees `(72,108)`, and the repaired G3
equalities, the proof establishes in its original polynomial frame the
full polygons

`N(P)=2 conv{(0,0),(1,0),(9,24),(9,27),(0,9)}` and
`N(Q)=3 conv{(0,0),(1,0),(9,24),(9,27),(0,9)}`,

with the upper and lower edge powers required to run GGHV22 Proposition
4.1. Its transformations yield the exact polynomial polygon pair ruled
out by GGHV22 Corollary 5.7. This excludes the carrier under the stated
chart hypotheses. It does not establish that an arbitrary plane Keller
counterexample enters this chart or prove unrestricted JC2.

## Evidence

**GGHV17 chain row and original frame.** Theorem 2.20 is stated for each
standard `(m,n)`-pair. Its section 6 census through maximum degree 150
contains the unique matching length-two row
`A0=(9,27), A1=(9,24), A2=(11/3,8), (m,n)=(2,3), maxdeg=108`.
The length-one 108 row has `A0=(8,28)` and the length-three row has
maximum degree 144. The census is the enumeration of admissible complete
chains under the necessary corner conditions; the use here is at the
actual standard pair and its degree bound. It does not invoke the separate
case-75 exclusion or assume this pair is a globally minimal pair.

For the selected row, equal valuations give directions `(1,0)` and
`(3,-1)`. The first transition gives `l0=l1=1`; at the next transition,
`A2` is nonintegral, so Theorem 2.20(7) is impossible and clause (8)
gives `l2=lcm(3,1)=3`. Clause (13) then identifies the first two
corners as the regular corners of the original pair, with the first
type II.a and the second type II.b; it also gives
`(P0,Q0)=(P1,Q1)=(P,Q)`. Thus the table is used to determine corners in
the same polynomial frame, not a pair produced by the later Laurent
automorphisms. The lower endpoint calculation is sound: `A1'=(9-t,24-3t)`
is integral and nonnegative, and its required positive `(1,-1)` value
forces `t=8`, hence `A1'=(1,0)`.

**Polynomial auxiliary element and upper edge.** In the swapped polynomial
frame `(X,Y)=(f,u)`, the ratios required by GGV17 Corollary 7.4 are both
`2:3`, and `(0,1)` lies in `Dir(P)` with positive valuation 18. Its scaled
start is `(27,9)`. Theorem 2.6(1) applies to the actual polynomial Keller
pair and supplies a polynomial homogeneous `F`; since its `(0,1)` weight
is one, `F=Y r(X)`. The bracket equation is
`18 A r' - A' r = A`, where `A(X)=[U^18]P`. The orders and degrees of `A`
are 48 and 54, so it has two distinct roots (zero and a nonzero root).
The equation forces each root of `A` to be a root of `r`. Its leading
coefficient in degree `54+deg(r)-1` then forces `deg(r)=3`. Hence
`st(F)=(3,1)=(1/9)(27,9)`, with coprime exponent parameters `p=1,q=9`.
The same calculation applies to Q with its reversed output ratio.

The actual coordinate line `Y=0` is a source line. If `P(X,0)` were
constant, the constant Jacobian identity would make both `P_Y(X,0)` and
`Q_X(X,0)` nonzero constants, so `Q(X,0)` is affine with nonzero slope.
The map would be injective on that full line and therefore a polynomial
automorphism by Gwoździewicz, Theorem 1.1 (algebraically closed
characteristic-zero field and nonzero constant Jacobian). This contradicts
the carrier's noninvertibility. Thus `deg P(X,0)>0`; likewise for Q.

G3 gives `Y<=18` and makes equality in `X-Y<=36` unique at `(54,18)`.
Consequently there is no intervening edge before or at `(1,-1)`. The
positive-degree axis monomial eventually beats `(54,18)` as the normal
approaches `(0,-1)`, producing a first subsequent edge `theta` with
`rho>0` and slope below `-1`. For every intermediate direction with
positive first coordinate, the axis monomial gives positive valuation;
the starting direction has valuation 18. This verifies the positivity
interval in Proposition 7.3 and places `theta` at or beyond its lower
endpoint. All hypotheses of Corollary 7.4 are therefore met at `theta`.
It gives `ell_theta(P)=R^18`. Since this face is polynomial, a Laurent
root R cannot have a negative minimum X-exponent, so R is polynomial.
Its endpoint at `(54,18)` and the direction range force
`R=aX^3Y+bX`; the edge is therefore a scalar multiple of
`[X(X^2Y-alpha_1)]^18`, with `alpha_1 != 0`. The Q face has exponent 27;
its leading bracket must vanish because the face weights are positive,
which forces the same root `alpha_1`.

**Lower edge and polygon.** Theorem 2.20(8), at the type-II.b transition,
identifies a nonzero root of the edge polynomial with multiplicity 16:
the second coordinate of `A2` is 8, so `m_lambda=16`. In the original
polynomial frame the P face is `U^2 p(UV^3)` with `deg p=16`. The root
is nonzero, so `z -> z^3` is unramified there; the degree and multiplicity
force `p` to be a scalar multiple of `(UV^3-alpha_2)^16`, with
`alpha_2 != 0`. The paired Q edge follows from the vanishing face bracket
and the coprime ratio 2:3, with the same root. The u-degree bound, the two
proved sloping-face inequalities, and the nonzero face endpoints then cut
out exactly the two claimed five-vertex polygons. A target translation
can supply the origin without changing these faces or the Jacobian.

**GGHV22 consumer.** The original polygons and the proved edge forms are
the polynomial inputs used at the start of Proposition 4.1. Its explicit
Laurent automorphisms preserve the pair while reducing it to the polygons
in Corollary 5.7; the final inversion has Jacobian a nonzero scalar times
`x`, which can be normalized to `x`. The resulting pair is polynomial
because the final polygon has nonnegative vertices. Theorem 5.1's four
extreme-point conditions are exactly the output required in Corollary
5.7. Thus the proposition-to-theorem-to-corollary composition excludes
this chart carrier. Even if “case (9,27)” is read historically as the
minimal-pair entry in GGHV22's list, no such admission is needed here:
the proof has independently supplied the proposition's full polygon and
edge input, and its displayed transformations apply directly to that
input.

## Audit card

**FIRST BAD BRIDGE:** none in the frozen adapter at its stated chart scope.

**CONDITIONAL SUFFIX THAT SURVIVES:** the full polygon/edge adapter and
the GGHV22 contradiction compose for every actual Keller pair satisfying
the D18 chart contract and G3. Upstream admission of an arbitrary source
to that chart remains separate.

**NON-CLAIMS:** no universal row-8c chart admission, no exclusion of all
degree-`(72,108)` pairs outside this chart contract, and no unrestricted
JC2 proof.

**REOPENING CONDITION:** a concrete defect in the frozen chain-row
applicability, Corollary 7.4 interval, or Laurent-to-polynomial
GGHV22 transformation would justify reopening this review.
