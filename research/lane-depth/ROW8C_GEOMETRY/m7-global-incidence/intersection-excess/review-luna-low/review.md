# Independent proof audit: m=7 intersection excess

**VERDICT: PASS WITH SCOPE.** Equations (1)–(7) are valid under the frozen
actual-source carrier and cited reviewed premises. The complete line-divisor
partition and the (2n\delta_B) degree are justified. The formulas give an
exact intersection expression for the correction, but no numerical excess,
pointwise branch adapter, or stronger source estimate.

## Reviewed scope and freeze

The audit concerns the exact m=7 actual Keller carrier, its actual finite
normalizer, each actual (B\to\Gamma_3), the common smooth resolution, and
the stated source-frame cubic identities. The candidate bytes match
SHA-256 `b0322f178c10a946094c0c39175b10a9768e196839c59115f2609d0fe4d0fa4e`.
Reconstructing the one-file addition against `/dev/null` gives the frozen
patch SHA-256 `a6bc4b6ac16633cfaabbe93467a040d8c30e64e2180b873cdaa0b964c1928b6f`.
The checkout is at the frozen base commit
`174a539913dec584bfda74d25249a4ac957855c8`.

All six cited source and review files match their frozen hashes:

| Input | Verified SHA-256 |
|---|---|
| `m7-global-incidence/result.md` | `5e084978554cf5c8f5224bf266df8248b68eaadec4ec52965aa7be8f66dfdf82` |
| `m7-global-incidence/review-luna-low/review.md` | `19124ddbd12720b89496d845d73bd1ae06d6acd6029935f309623c7a8f0e09d5` |
| `m7-line-cubic-source-incidence/result.md` | `ac239d75d62931a13a5415f6f39247cb1420dfe18d57e1dfb1acdd9a71b4625a` |
| `m7-line-cubic-source-incidence/review-luna-max/review.md` | `4e1008030b6d8d9809c52655eb7f641fef62b57c87a8993487e6be29102a6e6d` |
| `m7-source-bound/result.md` | `e1584a71b116edeabd78c442ea251848586264b6ec9a25d0de954122ecd67eaa` |
| `m7-source-bound/review-luna/review.md` | `fad4da5c070e662b27a6bbbbea53c3434e69b2eff7878af7a0e0f51ec32a1373` |

## Audit of equations (1)–(7)

1. **Line-divisor exhaustiveness and pointwise identity.** On the common
   resolution, every component in the support of the total transform of
   (P-x_*) belongs to exactly one of the stated classes: strict transform
   of an affine-fibre component, nonexceptional missing component, or
   resolution-exceptional component. The cited fibre ledger explicitly
   accounts for these classes. The strict affine-fibre coefficient is one
   since (P=x_*) is smooth on the affine plane ((dP\ne0)). Restricting
   this effective divisor to the normalized strict transform of (B) gives
   (1); local intersection multiplicities add when components meet at the
   same point. As (B\to\Gamma_3) is not contained in (P=x_*), this
   restriction computes the order of the nonzero line function. Thus (2)
   follows and its correction is nonnegative.
2. **Degree (2n\delta_B).** The actual normalization has
   \(\deg p=2n\), so (p-x_*) is a nonzero polynomial of degree (2n).
   Pullback along the actual finite map of degree \(\delta_B\) multiplies
   the zero-divisor degree by \(\delta_B\). This gives (3), with all the
   component intersections retained. No claim that the fibre contribution
   exhausts the line divisor follows.
3. **Cubic ledgers.** The frozen source-normalizer result gives coefficient
   three on the named marked prime and the complete pullback degree
   \(\delta_Bd_i\). Restriction of the effective total transform gives (4);
   every other component, including exceptional contact with the marked
   component, remains in \(\tau_{i,B,b}\). Summing gives (5). The bound
   uses the cited \(d_i\le6n-1\); it is degree-dependent and does not
   bound (T_{iB}\) independently.
4. **Line ideal and signed ledger.** The frozen actual-prime identities give
   (6) in the coordinate ring of each actual (B); local rings on its
   normalization are DVRs, so ideal equality yields the stated minimum
   orders, with root multiplicities retained. This does not equate the
   separate orders or identify the line divisor with either cubic divisor.
   Equation (7) is precisely the reviewed positive-(a_B) CAP sector;
   primes with (a_B\le0) correctly remain in the divisor ledgers and
   outside that CAP sum.

## First bad bridge and surviving suffix

**FIRST BAD BRIDGE: none within the candidate's claims.** The candidate
correctly stops before inferring numerical values for (K_B) or (T_{iB}),
a branch-labelled adapter, or an improved estimate from fibre étaleness or
the line ideal identity. Those require additional actual-source incidence
data. No replacement argument is needed for the scoped formulas.

**CONDITIONAL SUFFIX THAT SURVIVES:** the exact pointwise and summed
total-transform identities (1)–(5), nonnegativity of the displayed
corrections, the common line-scheme identity (6), and the positive-sector
CAP statement (7). The stated no-go is limited to the current intersection
excess route with the cited information.

**NON-CLAIMS:** no actual correction number or zero-excess result; no
pointwise branch adapter; no bound on the full cubic residual beyond (5);
no source-level obstruction, m=9 conclusion, arbitrary row-8c conclusion,
or unrestricted JC2 conclusion.

**REOPENING CONDITION:** provide the actual common-resolution incidence
table for every (B), line point, affine-fibre component, missing component,
and exceptional component, with coefficients and local intersections; for
the cubic ledgers, separately control every summand of
\(\tau_{i,B,b}\), on and off the line, retaining all signed (a_B\).
