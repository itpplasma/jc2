# Independent proof audit: T04 unequal-r marked topology

VERDICT: PASS

REVIEWED SCOPE: The frozen topology claim for
`C={y^3=x^4}` and `E_λ={y^4=λ(x-1)^5}`: for
`λ≠0`, `λ^3≠16^16/15^15`, the labelled inclusion/deletion map
`π1(C²\(C∪E_λ)) → π1(C²\C)×π1(C²\E_λ)` is an isomorphism, with factors
`T(3,4)` and `T(4,5)`. I also checked the stated projective infinity markings
and the lcm-12 cover/filling description as subsidiary claims. This audit
makes no claim about admission of this arrangement as a Keller source.

FIRST BAD BRIDGE: none in the reviewed topology claim.

EVIDENCE:

1. **Finite intersections.** Substituting `(x,y)=(t³,t⁴)` gives
   `P(t)=t^16−λ(t³−1)^5`. A common zero of `P,P'` has `t≠0`,
   `t³≠1`; division of the equations gives `16(t³−1)=15t³`, hence
   `t³=16`, and substitution gives exactly
   `λ³=16^16/15^15`. Thus outside the excluded locus there are 16 simple
   roots. Two roots with the same `x=t³` differ by a cube root of unity;
   the equation then forces that root of unity to be 1 (the alternative
   `t=0` is impossible for `λ≠0`). The two tangent slopes agree only at
   `x=16`, also excluded. The distinct apices are not cross intersections.

2. **Infinity.** In the chart `u=X/Y,v=Z/Y`, the branches are
   `C:v=u^4`, `E:v=λu^5+O(u^9)`, and `L∞:v=0`. Their orders are
   respectively 4 and 5 against infinity and 4 against each other. For the
   lcm-12 base curves, `A:v^15=u^16`, `B:v^14=λ³(u−v)^15`; on
   `u=t^15,v=t^16`, the latter intersection has order 224. Together with
   the 16 finite intersections this gives `16+224=240=16·15`.
   The seven lifted `A_j,B_k` branches have the displayed leading orders;
   `H` is at a separate infinity point. These checks preserve, rather than
   discard, the infinity marking.

3. **Small-parameter braid and cross relations.** The stated homotopy
   `B_s(x)=ε((1−s)(x−1)^5−s)` is nonzero on `|x|≤1/20` by the supplied
   bounds. On the boundary, `|B_s|³<δ^16`; Rouché gives all 16 solutions
   of `x^16=B_s(x)^3` inside. The lower bound on `|x|` and the given
   derivative bounds imply the roots stay simple and the two branches stay
   transverse, uniformly in `s`; the fixed cusp of `C` is the only other
   singular fiber there. Each node has one `y` value since the exponents 3
   and 4 are coprime. The branches meet the cylinder boundary transversely
   (their `x` projections are unramified there). The family of pairs on this
   compact cylinder is therefore a proper stratified family with fixed
   strata and no boundary event; isotopy extension transports the labelled
   local pair to the four horizontal sheets at `s=1`. This supplies the
   relative braid isotopy used in the text, not merely the numerical Sage
   check.

   For `s=1`, the auxiliary pair is the degree-4 cusp and the union of four
   distinct horizontal lines. Each line meets the cusp in four distinct
   transverse points, all 16 points are affine, and the two factors have no
   common point at infinity. These are exactly the Oka–Sakamoto hypotheses;
   its natural factor inclusions give the product and the cross commutators.
   This theorem is applied only to that auxiliary pair, not to `C∪E_λ`.
   The source copy of Oka–Sakamoto states the distinct `d1*d2` affine
   intersection criterion and product conclusion.

4. **Remaining finite braid event and labelled maps.** The affine projection
   has the fixed `(3,4)` cusp at `x=0`, the 16 cross nodes, and the `(4,5)`
   cusp at `x=1`; there are no other finite critical fibers. Along a corridor
   avoiding these values the `C` and `E_ε` sheets can be kept in disjoint
   `y`-disks, so transport preserves the four `E` labels and does not act on
   the `C` block. Around `x=1`, the four-sheet braid is the positive Coxeter
   braid `(σ1σ2σ3)^5`; its Artin van-Kampen quotient is the `(4,5)` torus
   knot group. The fixed cusp at zero gives the `(3,4)` torus knot group.
   Together with the 12 cross commutators, these component presentations
   give their direct product. Equivalently, each natural deletion map is the
   corresponding product projection: the factor generators are precisely
   the component meridians and normally generate their torus-knot factors.
   The GAP/Sage material is consistent reconstruction/checking of these
   presentations, not evidence for the geometric isotopy; it is not needed
   for this deduction.

5. **Generic parameter continuation.** The excluded discriminant is exactly
   the finite-node collision/tangency locus. Along any path in
   `C*\{λ:λ³=16^16/15^15}`, the finite nodes remain simple and transverse;
   the apices remain distinct and the infinity branches retain the same
   orders and contacts. The projective family with the line at infinity
   marked is consequently locally topologically trivial (stratify by the
   two curve branches, their intersection points, apices, and infinity
   branches). The parameter base is connected, so the labelled affine
   complement and deletion maps transport from small `ε` throughout the
   stated generic class. This continuation is only for this exact pair.

The lcm-12 map is unramified over `U` because its only branch divisor is
`D`; the meridians of `A,B` map to zero and a `D` meridian maps to 1. Its
preimage divisors are exactly `H`, four `A_j`, and three `B_k`. Filling the
six unwanted labelled factors kills precisely their normal meridians in
`π1(V)=ker φ`, leaving the chosen equations `A_0,B_0`. This is the usual
complement-of-divisors quotient and matches the stated filling map. The
cover kernel itself is not evaluated and is not used to prove the product.

The Sage braid output has 18 critical braids and the recorded cross
commutators; its simplification is not itself a proof that the original
arrangement has this group. The geometric isotopy and van-Kampen argument
above carry that load. Oka–Sakamoto, torus-knot braid presentations, and
isotopy extension are the only external topological inputs needed here.

CONDITIONAL SUFFIX THAT SURVIVES: If a Keller source admits precisely this
labelled pair and satisfies the full cited C126/C168–C170 retained-source
interfaces, the source-side consumer may use the commuting component-normal
images. This audit establishes no such source admission and does not
independently re-review those source-interface results.

UNNECESSARY DEPENDENCIES: The GAP reconstruction, Sage group simplification,
`H_1` output, and the `H_2` cross-check are unnecessary for the topology
claim. The lcm-12 cover is an accurate labelled description but unnecessary
to its proof. S09/S10 cover-kernel inputs are not used here.

NON-CLAIMS: No actual Keller source admission, no other unequal-r pair,
no arbitrary-contact or shared-slope extension, and no unrestricted JC2
conclusion.

REOPENING CONDITION: A concrete defect in the displayed node isotopy,
projection critical-fiber list, or labelled transport; or a changed source
interface if the conditional Keller consumer is pursued.

## Freeze and source provenance

- Frozen base commit: `de4c2a107186eeec260021c83740fa3a409a2290`.
- Frozen candidate SHA-256: `62f3090ad12367877af1b2fc7df7538f19081e86432d2d3083f32e371cfe4953`.
- Frozen worktree patch digest: `6e467c501b23c69283febb77575ed18b5a09af5194ec72336af9dc39995581f1`.
- All 14 author-packet file hashes in `review-freeze.json` matched at review.
- Source manifest SHA-256:
  `4dc0481659243b42be24e014fc32730c12d6a975ca9cfa3d75deab9df1c371f8`.
- Oka–Sakamoto PDF SHA-256:
  `81335cd5ef3fca5bebec41c5ec16ecb5ed945d8fbb601d4eed3530f12ba521f3`.
- The reviewed result and audit scripts/logs relied on have the hashes recorded
  in `review-freeze.json`; the independently checked Oka source hash matches
  the source manifest. No later addendum was read.
