# Sole-active trigonal [4,3]: two cusp quotients on one prime

24 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Base `9833100cfd91b0b2f50887dc1ccfa1c29bc9bd06`. This is a proposed
composition of the reviewed multi-prime cusp budget and the reviewed
LC-k/ADM actual-source application. It does not alter authoritative status.

## Claim and carrier

No noninvertible plane Keller map has a sole-active target branch curve
`W` with an original polynomial target projection of degree three and
generic meridian type `[4,3]`, under the reviewed ADM/BGV source-chart
contract for each actual missing prime. In particular the frozen
`mu=14` item-2 `[4,3]` equality cell is excluded without using the
finite Hurwitz census. The BGV chart and one-singular-point imports are
exact dependencies, not new conclusions of this packet.

Let `Y` be the full finite normalizer containing the original dense
`X=A^2`. The reviewed multi-prime cusp budget forces

    mu=14, u=0, H=2, f_4=f_3=1,
    U_+=U_-=10, k_+=k_-=2, Delta_+=Delta_-=3.

The two ramified missing primes `M_4,M_3` have normal indices 4 and 3,
are disjoint by Theorem A, and each maps with residue degree one to
`W^nu=A^1`. Their normalization maps to `W^nu` are therefore
isomorphisms. The two reviewed cubic-projection critical points are
distinct unibranch cusps of types `T(2,n_+)`, `T(2,n_-)`, with odd
`n_+,n_- >= 3`. Each prime has exactly one normalization point over
each cusp parameter. The source-normalizer points are distinct.

At a cusp, the local pair `<a,b>` has precisely two nontrivial orbits,
one on each prime; all other local orbits are singleton. Let `N_4,N_3`
be their full local degrees, including any retained labels. The support
union of `a,b` is their disjoint union, so the saturated equality gives

    N_4+N_3=U=10.                                      (1)

No common geometric frame across the two cusps is assumed. The same
actual `M_3` and `M_4` are followed through their degree-one maps.

## Actual-source local signature

The independently reviewed LC-k source application applies to a
one-Puiseux-pair branch at the selected point of an actual missing
prime. Its ADM/BGV uniformizing chart has quotient order `g=1` at a
smooth source point; otherwise `2<=g<e` and `gcd(g,e)=1`. Since each
residue map has global degree one, its local degree is `k=1` at both
cusps. For a `T(2,n)` branch the necessary local degree is

    N_e = 2*n*e*g / ((n+2)*g-1).                         (2)

The chart is used for the individual selected source summand. Other
target components through the cusp have only retained branches in
that summand and do not alter (2), exactly as the reviewed application
states. All additional LC-k arithmetic restrictions remain in force;
using integrality of (2) alone can only enlarge the candidate list.

For `e=3`, the allowed quotient orders are `g=1,2`.

- If `g=1`, then `N_3=6n/(n+1)=6-6/(n+1)`. Since `n` is odd and at
  least three, integrality forces `n+1=6`, hence `(n,N_3)=(5,5)`.
- If `g=2`, then `N_3=12n/(2n+3)=6-18/(2n+3)`. The odd denominator
  is at least nine and must divide 18. Thus `(n,N_3)=(3,4)`.

If `n=5`, the index-four prime permits only `g=1,3`. Formula (2) gives
`N_4=20/3` for `g=1`, which is impossible, or `N_4=6` for `g=3`.
Then `N_4+N_3=11`, contradicting (1). Therefore **each cusp has
`n=3`**. At `n=3`, formula (2) gives `N_4=6` only for `g=1`;
`g=3` yields `36/7`. On `M_3`, `g=2` and `N_3=4` at both cusps.

The quotient chart at each index-three cusp point is
`1/2(1,-3)=1/2(1,1)`, a singular surface point. The two cusp
parameters are distinct and `M_3^nu -> W^nu` is an isomorphism, so
these are **two distinct singular points on the same actual prime**
`M_3`. The reviewed componentwise ADM/BGV source contract gives at
most one singular point of the full normalizer on any one missing
prime. This is the contradiction.

As a separate check, the reviewed componentwise MLAT would also
obstruct two `1/2(1,1)` points on `M_3`: their discriminant groups
`(Z/2)⊕(Z/2)` cannot inject into `Q/Z`. The proof above uses the
one-singular-point contract as its endpoint and does not need this
second route.

## Scope, controls, and first possible failure

The homogeneous local pair `a=(0123)(789)`, `b=(3456)(789)` satisfies
`T(2,7)` with local orbit sizes seven and three. It is an abstract
permutation control, not an actual source. Its index-three local orbit
does not meet the ADM/LC-k degree-one signature, so it does not refute
this source-qualified argument.

The exact external hypothesis is the ADM/BGV source chart and its
componentwise one-singular-point bound, as reviewed at the stated
actual-plane carrier. If that import fails for a full normalizer with
two disjoint missing primes, the composition is conditional and the
first unsupported bridge is applying (2) or the singular-point cap to
`M_3`. No inverse or general R7 claim is made for other meridian types,
higher projection degree, or multi-active supports. JC2 remains open.

Source pins at the base above:

- `research/coord-20260922/bp1-r7-multiprime-cusp-budget/{proof.md,review-luna-max/review.md}`.
- `research/connector-20260923/torus-cusp-residue/{proof.md,source-applications.md,review-luna/review.md}`.
- `research/unblock-round-20260920/torsion/workers-20260921/ADM-singular-residue/review-luna-20260922/review.md`.
- `research/autonomous-20260923/lat-multiple-missing-low/{proof.md,review-luna/review.md}`.
- `literature/borisov-gabber-vasiu-2026-endomorphisms.pdf`, Theorem 11.2(6), read with the reviewed componentwise adapter.
