# T05 — Common-r quartic source application

**Mode / result:** SOURCE-APPLICATION; exact profile gap. The reviewed
composition works on the intersection of S10's r=4 class with a reviewed
quartic carrier, but S10 does not put every possible survivor in that
intersection. This does not exclude every complete common-r quartic union.

## Conditional composition

Assume S10's reviewed one-active reduction applies to a complete original
Keller divisor with common r=4 and distinct odd component degrees
`s_i>4`. If its unique active component has the quartic profile in a chosen
consumer, the consumer applies to the **same original action**: S10 retains
the original normalizer, all missing-prime/peripheral marks, and the
nonabelian image when inactive components are filled. The quartic source
consumer permits the corresponding inactive decorations and counts their
index-one omissions in the same saturation budget.

For the broad consumer below, the unchanged action therefore satisfies
`mu <= w + sum(delta_i)`, while the original saturated-source identity is
`mu - w - sum(delta_i) = 1 + u > 0`. This is a contradiction. Thus the
composition excludes every such union whose S10 survivor lies in that
carrier. The action, labels, and source budget compose without a mismatch.

## Profile comparison

| Class | Degree and intrinsic profile | Result of comparison |
|---|---|---|
| S10 at `r=4` | Each component is finite birational of degree `(4,s_i)`, with distinct `s_i>4` and `gcd(4,s_i)=1`, hence odd `s_i`. The component theorem imposes no condition on simple critical points, cusp types, or other intrinsic singularities; arbitrary finite mutual contacts are allowed under the source interfaces. | A surviving degree may be `5`, `7`, `9`, etc.; no quartic carrier follows from S10. |
| Broad reviewed quartic consumer | Three simple roots of `p'` map to distinct isolated cusps `A_(2a_1), A_(2a_2), A_(2a_3)`, with all other finite singularities contacts of exactly two smooth branches; odd `s >= 2(a_1+a_2+a_3)+9` (minimum `15`). It allows repeated critical values of `p` and the reviewed inactive decorations. | Conditional composition is valid when the unique survivor meets this full contract. |
| Reviewed all-odd special-profile consumer | Three simple `p`-critical points give distinct isolated cusps `A_(2a), A_2, A_2`, `a>=3`; all other finite singularities have exactly two smooth branches; odd `s>=2a+3`. | Extends degree coverage for this one profile, down to `s=9` for `A_6+2A_2`; it still does not cover arbitrary S10 profiles. |

The broad theorem's degree bound alone misses S10's allowed low odd degrees;
the specialized theorem lowers the bound only for its stated cusp pattern.
More decisively, S10's r=4 statement supplies none of the three-cusp,
simple-critical, or two-smooth-branch hypotheses. It also permits intrinsic
singularity patterns outside both consumers. The existing r>=5 fold theorem
cannot fill this gap and is not used here.

As a component-profile witness to the missing implication, `(p,q) =
(t^4-2t^2,t^5)` is finite birational of degree `(4,5)` (`gcd(4,5)=1`).
Here `p'` has three simple roots, but `q'(±1) != 0`, so those critical
branches are immersed rather than cuspidal; at `t=0`, the branch has type
`A_4`. This lies outside
the listed three-cusp consumers while satisfying S10's component-level
degree and birationality conditions. It is **not** asserted to occur in an
actual Keller source, so it is not a counterexample to JC2 or a realized
S10 source. It exhibits the exact absent hypothesis implication.

## Sources and review scope

- S10: `research/coord-20260924/mixed-common-r/proof.md`,
  `review-luna-low.md`, and `freeze.json`. The proof SHA-256 is
  `37012be8aac1e9a784cc537e80b6a4306224def139c3f4884866d355876e1b56`;
  the frozen base is `22ab5f66124dcb48d133a94acf256a33e9284522` and the
  recorded candidate-patch digest is
  `e5beb11ff439be57d1d8fcfae94a1e897ab1a852b3a593c466fa7ab49e9350a5`.
  The independent review passes the product and arbitrary-contact one-active
  reduction at `r>=4`; it explicitly supplies no quartic consumer at `r=4`.
  All 26 hashes listed for the proof and its dependencies match.
- Broad consumer: `research/coord-20260924/quartic-arbitrary-cusp-profile/proof.md`
  and `review-luna-low/review.md`, registry node
  `C_20260924_R7_QUARTIC_ARBITRARY_EVEN_CUSP_TRIPLE_EXCLUSION`. Its review
  passes with scope and confirms the exact profile, degree bound, same-action
  quotient, and source-budget comparison. The frozen base is
  `35d8834cee42a01a10e16f4c198dce18e12fa219`, candidate-patch digest
  `d933dc1afd67aecad1ba0db2dfe30af6cc7daa1ae8bbc5ea48e2052dc2184cf2`,
  and proof SHA-256 `af8ed03720348af4e548d2b843382986cdf0196a4b9f142ffcdb0b495629f77e`;
  all six frozen proof/dependency hashes match.
- Specialized profile comparison: `research/coord-20260924/quartic-high-cusp-strips/proof.md`
  and `review-luna-low/review.md`, registry node
  `C_20260924_R7_QUARTIC_HIGH_CUSP_ALL_ODD_EXCLUSION`. Its review passes with
  scope at frozen base `0df867a136eb4ff95f2f330bd777eaf9b320e15d` for
  `A_(2a)+2A_2`, `a>=3`, odd `s>=2a+3`; all four proof/dependency hashes
  match.
- The source-transfer contract requires keeping the original support,
  branches, infinity points, retained/missing prime marks, and connector frame
  fixed: `docs/agent/mathematical-contract.md`, §Source or carrier transfer.

**First gap:** no reviewed source-admission result shows that the unknown
S10 survivor has any one of these quartic profiles, or otherwise excludes
the remaining component profiles and degrees.

**Non-claims:** no actual Keller source outside the carriers is exhibited;
no complete S10 union class is excluded here; no braid census, CAS result,
r>=5 fold application, or unrestricted JC2 conclusion.

**Next action:** obtain an actual-source restriction forcing every possible
S10 survivor into a reviewed quartic carrier, or develop and review a
consumer for the surviving quartic profiles outside these carriers.
