# Independent Astra review: total toric-root budget

23 September 2026. Fresh independent review by `astra_review_r4_root_count`.

**VERDICT: PASS-WITH-SCOPE.**
**FIRST BAD BRIDGE: none in the stated corollary.**

## Frozen inputs and dependency checks

- Base: `d23f3842787691667a51614eedc15eee6fb96887`.
- Candidate patch SHA-256: `2e89348c0a969827f6cbe5607e900467090f4976ce0847228403064f48982271`.
- Candidate proof SHA-256: `832708eb7e53b864f8abff13428b18952c250687ecc054225218c4a3731d05a3`.

I independently recomputed the candidate patch and proof digests and all five dependency digests in `freeze.json`; every digest matches. The four load-bearing dependencies—the positive root-to-prime proof and its Luna review, and the R4 high-r proof and its Luna review—also match their blobs at the frozen base. The five-horizontal adapter is absent from that base, but its current bytes match its pinned digest. It is not needed for this corollary. The candidate patch contains only the new corollary proof.

I read the exact Theorem R statement, its proof and scoped review, the R4 carrier and scoped review, the five-horizontal adapter for the claimed boundary, and the closest GI1/GI2 control. Existing scoped reviews are preserved; this review checks the new composition and cross-chart counting step.

## Reconstructed implication

Theorem R applies separately for every integer `m>=1`, to either output with positive pole, on the unchanged original polynomial source and its same-field finite normalization `Y`. The first-free marking and visible-face hypotheses belong to the separate GI corollary, not to Theorem R itself. Swapping the outputs preserves the Keller hypothesis and the target polynomial ring defining the normalization.

For any produced missing prime, write `a=v(xy)>0`. Its center at `(t=0,B_m=d)` with `d!=0` gives `v(B_m)=0`. Solving

```
v(x)+v(y)=a,
(m+1)v(x)+m v(y)=0
```

gives

```
v(x)=-m a,   v(y)=(m+1)a.
```

The ratio `v(x)/v(y)=-m/(m+1)` determines `m` uniquely. Once `m` is fixed, a valuation has only one center on the toric model; equivalently the residue of `B_m` determines the nonzero constant `d`. Therefore a missing prime cannot serve two distinct pairs `(m,d)`, irrespective of which output produced it. Any `n+1` distinct pairs would yield `n+1` distinct missing primes, contradicting the complete count `n`. This finite argument avoids any infinite-choice requirement. Taking the union over outputs avoids double-counting a shared root.

The reviewed exact R4 contract contains precisely `E(3,2)` and `E'(2,1)`. Thus `n=2`. If two pairs occur, their primes exhaust this list and have actual ramification indices three and two, in some order. These indices cannot be reassigned from an abstract cover.

## Scope and controls

The three poles of the mate on the rational generic `u`-fibre are not asserted to be three nonzero roots of a toric leading coefficient. The rational fibre parameter `B/W` is not the original source monomial `B_m`; the field identity `C(u,B/W)=C(x,y)` does not establish a polynomial coordinate system. The candidate correctly identifies the absent source-coordinate Newton-face producer. The five-horizontal adapter is unnecessary to the budget proof and is not independently promoted by this review.

The closest GI1/GI2 control retains leading-root and marked-source data but has nonconstant Jacobian; it lacks the full Keller unit two-form used by Theorem R. It therefore does not invalidate this application. The surface-specific part is inherited from Theorem R: an exceptional curve with nonconstant image inside the target infinity line dominates that line. The corresponding step is unavailable for an exceptional divisor mapping to a lower-dimensional subset of infinity in dimension three.

**Reviewed scope:** for one fixed original polynomial coordinate system, the total number of distinct pairs `(m,d)`, over all `m>=1` and both polar outputs, is at most the complete number of actual missing primes. On the stipulated R4 carrier it is at most two.

**Non-claims:** no third-root producer, R4 exclusion or realization, addition of budgets across coordinate systems, no-go theorem for the cross-lane route, or unrestricted JC2 proof. Three distinct pairs in one lawful source coordinate system would be a valid conditional exclusion consumer; none is produced here. No replacement argument is necessary.

No authority file or Git index was changed by this review. Hash verification is provenance checking, not a behavioral test; the new all-degree counting implication was checked by the valuation argument above.
