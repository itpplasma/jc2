# R4: exact triad valuations and the missing RM entrance

23 September 2026. AUTHOR-PROOF, not independently reviewed.
Base: 4da77022870789282966614411f775bd970e53a6.
Owner: r4_root_budget_crosslane. No R4 exclusion is claimed.

## Same-source implication

Assume the exact reviewed five-horizontal R4 mu=11, r=4 source adapter
in `../astra-triad-all-noncoordinate/r4-five-horizontal/proof.md` and its
Luna review. Retain all vertical omissions. Write k=C(u), t=B/W,
W=B-A, and κ=Jac(u,v)≠0. Let R,S be its two monic irreducible quartics
and α,β,γ its positive mate-pole orders, whose sum is eleven.

Then, for some c∈k*, the ORIGINAL polynomials satisfy in the same field

    W=c t^α(t−1)^β/(R²S),   A=(t−1)W,   B=tW.                 (1)

Their valuations on the complete generic source P1_k are exactly:

| prime | W | A | B | original source volume form |
|---|---:|---:|---:|---:|
| t=0 | α | α | α+1 | −α−1 |
| t=1 | β | β+1 | β | −β−1 |
| t=∞ | γ+1 | γ | γ | −γ−1 |
| R=0 (H_E) | −2 | −2 | −2 | 2 |
| S=0 (H_E') | −1 | −1 | −1 | 1 |

The form column is the divisorial order on the ruled SURFACE, computed
at each generic horizontal point, rather than a restriction of a two-form
to a curve. Each of A,B,W has degree twelve as a rational function on
P1_k: its complete pole divisor is 2[p_E]+[p_E'], of degree twelve.

Consequently none of the five generic horizontal divisors is a direct
entrance to Theorem RM in `../row8c-index-placement-max/proof.md`:
the three mate-polar sections have negative volume order; the remaining
two have both Keller outputs finite. This conclusion does not assume RM
validity. Any use of RM as a theorem remains CONDITIONAL on its review.

## Proof

The source adapter gives Jac(u,t)=AB/W=t(t−1)W. Applying the chain rule
in C(u,t) to the SAME original mate gives

    κ=v_t Jac(u,t)=v_t t(t−1)W.

Its reviewed differential dictionary is

    v_t=λ R²S/[t^(α+1)(t−1)^(β+1)],  λ∈k*.

Taking c=κ/λ proves (1). The first four polynomial columns now follow by
ordinary valuations; at infinity α+β−12=−γ−1 is the degree of W, so its
valuation there is γ+1. Since R and S are quartics, distinct, and avoid
0,1,∞, the pole divisor of every one of A,B,W is exactly the asserted
degree-twelve divisor. This uses the actual same-source mate, not an
arbitrary rational degree-eleven function.

If a,b are the original source coordinates, the Keller identity says

    da∧db=κ^−1 du∧dv=κ^−1 v_t du∧dt.

At a generic finite horizontal point, u is a separating parameter on
the curve, so du∧dt has order zero. At infinity, with z=1/t, dt=−z^−2 dz.
Thus the pole orders of the form at the three sections are respectively
−α−1, −β−1, −γ−1. At H_E,H_E', v_t has orders two and one and the form
has those orders. Both u,v are regular at their generic points because
these are the original finite-normalizer missing primes. These observations
prove the table and the no-direct-entrance conclusion.

## Precise remaining producer and cheapest test

RM requires a positive output pole on a boundary with NONNEGATIVE volume
order, and a leading root at a smooth point away from other boundary
components. The horizontal adapter supplies no such generic boundary.
Original-polynomial A,B have poles on H_E,H_E', but replacing a Keller
output by A or B is unlicensed: no constant Jacobian mate for them is
given, and the identity above does not give one.

A positive cross-lane proof must therefore analyze SPECIAL boundary
points or vertical valuations, or construct a different lawful source
boundary model. On a resolution of this ruled model its first checkpoint
is to exhibit a specific valuation with nonnegative volume order, a genuine
u- or v-pole, and a leading root, retaining the original two missing-prime
markings. Poles of coefficients c,λ,R,S at special u-values and crossings
of horizontal curves cannot be silently discarded. Blowing up a generic
polar-section point is not automatically an entrance: its first exceptional
volume order is −α, −β, or −γ, still negative.

The cheapest hostile check for any proposed entrance is the original
volume-order calculation above, before invoking RM or counting roots.
The fact that all three polynomials vanish at all three polar ends, while
having poles only at the two finite missing primes, specifically blocks
reading their three zero locations as three output-polar RM roots.

This is a new same-source valuation dictionary and an exact diagnosis of
the direct-horizontal proposal, not a no-go theorem for all cross-lane
arguments. It supplies no full non-Keller control realizing the R4 carrier.
The complete prime budget remains two; no third prime, forbidden index,
or source-coordinate Newton-face producer has been established. The
dimension-two calculation uses a surface two-form and the complete generic
curve; it makes no assertion about the three-dimensional control.

No CAS or finite search is used. The degree-twelve calculation is a
consequence, not an independent behavioral test. Only the controller may
promote this result after a fresh independent review.
