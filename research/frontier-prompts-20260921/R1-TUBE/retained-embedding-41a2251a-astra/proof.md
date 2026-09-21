# Source-coordinate compatibility at the retained boundary

21 September 2026. Codex research worker `/root/r1_retained_embedding`.
**AUTHOR-CANDIDATE; independent review required.**

## Contract and source pin

Mode: DISCOVER, followed by exact falsification controls. Initial assignment:
`daf0cf20`; source files rechecked at
`6987fe52250e64ffaf4a8e9336d24d13b1dc98cb`.

The literal source is the reviewed equality sector: a polynomial Keller map
`F: X=A2_(x,y) -> A2_(U,V)`, its finite normalization `pi:Y->A2`, and the
given open immersion `X subset Y`. The surface `Y` is smooth affine and
`Y\X=M` is one smooth irreducible affine line. Its complete target divisor
has `N>=1` nodes and one cusp `(2,2e-1)`, with `mu=2e`, one missing prime of
residue degree one and normal index `e`. The reduced retained closure is the
irreducible curve `E subset Y`; `R=E intersect X`.

The actual node/cusp germs and their reviewed retained-cover consequences
are inputs, with the parent applicability hypotheses retained. No cap,
filling slope, independent change of connectors, or replacement surface is
used. The new result is a necessary compatibility condition on the actual
embedding, stricter than the abstract curve census. It does not exclude all
embeddings or close H_A.

Read dependencies:

- `../source-equality-04b870fa-astra/boundary-retained-f08caaf8/retained-cover.md`,
  SHA-256 `26b1530ee4702df36d6b5280886db41a1ff04e829d14018d556b22fab0a33011`.
- Its `review-luna-79b4c117/review.md`, SHA-256
  `37bf5de00bb8e4ca31a00c6df373e487965e01e945417039bf9c08f69a1de004`.
- `../source-equality-04b870fa-astra/global-control.md`, SHA-256
  `d5e446916d148946b4ba63d59304f8b06c939623443e12210bc58c40bbac5acc`.

`proof_context.py --node C_20260921_R1_RETAINED_PULLBACK_COVER --deps 1`
returned the intended retained-cover, global missing-line, and actual-source
interface nodes. The source-coordinate argument below is proved here; it is
not a consequence of a PASS label or an imported surface classification.

## 1. Affine lines cannot acquire a finite boundary point

**Lemma 1.** Let an affine variety `Y` contain an open copy `X=A2`. Every
closed curve `L subset X` isomorphic to `A1` remains closed in `Y`.

**Proof.** Its reduced closure `Lbar` in `Y` is an integral affine curve.
Normalization is finite, and is an isomorphism over the normal open curve
`L=A1`. The smooth completion of that normalization is `P1`; the open
`A1` already contains every point except its single point at infinity.
The normalization is therefore either `A1` or `P1`. It is affine, so it
cannot be `P1`. Hence it has no additional point, and neither does its
finite image `Lbar`. Thus `Lbar=L`. QED.

The assertion concerns the closure in the SAME affine `Y`. It is false if
affineness is dropped: `A1` fibres in `A1 times A1` acquire their point at
infinity in `A1 times P1`.

## 2. Each source coordinate has one value on the whole missing prime

Here a *source coordinate* is a polynomial `ell in C[x,y]` belonging to a
polynomial coordinate system on the original plane. In particular each
`L_c={ell=c}` is an embedded affine line. It is not an arbitrary function
on the retained normalization.

**Theorem 2.** Suppose `Y` is normal affine, `X=A2 subset Y`, and
`Y\X=M` is one irreducible divisor. Every source coordinate extends to a
morphism

    ell_bar:Y -> P1

whose restriction to `M` is a single constant `c_ell in P1`. There are a
positive integer `d_ell` and a rational function `z_ell` defined by

    z_ell=ell-c_ell  if c_ell is finite,
    z_ell=1/ell      if c_ell=infinity,

such that near every smooth point of `M`

    z_ell = u^(d_ell) times a regular unit,              (2.1)

where `u` is a local equation of `M`.

**Proof.** Regard `ell` as a rational function on `Y`. All its possible
poles are on `M`. If `v_M(ell)<0`, the divisor of `ell` is

    div_Y(ell) = L_0 - d_ell M,

since its zero in the open plane is the reduced coordinate line. Lemma 1
makes `L_0` closed in `Y` and disjoint from `M`. Normality then makes
`1/ell` regular near `M`, with exactly divisor `d_ell M` there. This gives
the extension with value infinity and (2.1).

If `v_M(ell)>=0`, normality makes `ell` regular on all of `Y`: it has no
pole at any prime divisor. If its restriction to `M` were nonconstant,
choose a value `c` attained on `M`. The zero divisor of `ell-c` would not
contain `M`, so it would have only the prime `L_c`. Every zero belongs to
the support of that principal divisor. Lemma 1 makes that support disjoint
from `M`, a contradiction. Thus `ell|_M=c_ell` is constant. The divisor is

    div_Y(ell-c_ell) = L_(c_ell) + d_ell M,

with `d_ell>0`. Again Lemma 1 removes any extra zero from a neighborhood
of `M`, giving (2.1). The constructions agree with `ell` on `X` and
therefore give the stated global morphism to `P1`. QED.

At least one of the original coordinates has a pole on `M`. Otherwise both
belong to `O(Y) subset O(X)=C[x,y]`, giving `O(Y)=C[x,y]` and `Y=X`.
Consequently a generic linear coordinate has a pole of one fixed order
`m>0` along `M`; only a possible leading-coefficient cancellation direction
must be omitted.

## 3. Exact constraint on the reviewed retained curve

For `P in E^nu` lying over `E intersect M`, write

    i_P = ord_P(nu^*u) = I_P(E,M),

the intersection length on that normalized branch. Pulling (2.1) back
gives the source-coordinate condition

    ord_P(z_ell|_(E^nu)) = d_ell i_P.                  (3.1)

If `c_ell=infinity`, this says `ord_P(ell)=-d_ell i_P`.
If `c_ell` is finite, it is the order of `ell-c_ell`, not necessarily the
order of `ell`. The sign and the intersection length must not be conflated.
The same `c_ell` and `d_ell` work at EVERY finite point of `E intersect M`.

In the reviewed equality sector there are `2N` node ends with `i_P=1` and
`e-1` missing cusp ends with `i_P=2`. Therefore every source coordinate
must obey one common value and the exact order pattern

    node ends: d_ell;      missing cusp ends: 2 d_ell.   (3.2)

For a generic linear coordinate, interpreted as poles, the total
contribution from these ends is `m(2N+2e-2)`. If `d_R` is the degree of the
plane polynomial defining `R`, generic projection and the complete
normalization give

    d_R = m(2N+2e-2)
          + sum_(Q over t=infinity) pole_order_Q(ell)
        >= m(2N+2e-2)+b.                               (3.3)

The `b` points over target infinity have not been discarded. A generic
linear coordinate has a pole at every end of an affine plane curve, so
each term in that sum is positive. Equation (3.3) is not an upper bound
and does not alone give a contradiction.

This supplies a direct rejection test for a proposed embedding: two
different finite coordinate limits on `M`, a mixture of finite and infinite
limits, or a violation of (3.2), rules it out. It tests the actual source
coordinate functions and the literal missing prime; moving the punctures
on an abstract cover does not establish the condition.

## 4. What the first adjunction test actually gives

It is useful to record why the most immediate alternative does not add an
obstruction. On the actual surface, `K_Y=(e-1)M` and `E=-eM` in `Pic(Y)`.
Let `T` be the sum of the `2N` node points on `E^nu`, `Z` the sum of its
`e-1` missing cusp points, and `P_0` the retained cusp point. Then

    nu^*M = T+2Z,
    conductor_E = 2(e-2)Z + 2(e-1)P_0,
    Ram(phi) = (e-1)T.

The conductor coefficients use pairwise contact two at the missing cusp
and the `(2,2e-1)` retained cusp. Adjunction plus the normalization formula
would require `Ram(phi)+nu^*M+conductor_E` to be principal on `E^nu`.
But this divisor is exactly

    e T + 2(e-1)(Z+P_0)
    = div(phi^*( product_j(t-a_j)(t-b_j) (t-c)^(2e-2) )).

Here `a_j,b_j` are the node parameters and `c` is the cusp parameter.
Thus this whole affine line-bundle test is already saturated by the
reviewed cover census. It supplies no degree calculation on a proper
curve and no missing infinity contribution. The coordinate condition
(3.1) is a different, actual-embedding condition.

## 5. Consumer, limitations, and review target

The consumer is H_A's retained-embedding producer. Before an abstract
retained cover or a plane model is offered as a possible original source,
apply (3.1) to its actual coordinate functions and the marked node/cusp ends.
`controls.md` gives explicit all-odd-index plane models passing the stated
cover/RH/cusp tests and rejected by this criterion. Its second embedding
even passes the required order pattern for one coordinate, while failing
the common-value condition for the other.

The theorem applies to even `e` as well; the control family is odd-index
only. For general actual embeddings, the first remaining implication is
to force failure of (3.1), or to use the original finite pair and its
remaining infinity points to exclude an embedding which satisfies it for
every source coordinate. Neither implication is proved. No full source
action is assigned to the controls, and no counterexample to JC2 is claimed.

The coordinate-closure lemma is elementary and may be classical; novelty
is unresolved. A literature search located the related affine-ruling
programme, but no classification statement is imported into this proof.
Independent review should audit Lemma 1, the no-isolated-zero step in
Theorem 2, the same-surface application of (3.1), and every stated control
premise. The finite checker is only an algebraic falsification oracle.
