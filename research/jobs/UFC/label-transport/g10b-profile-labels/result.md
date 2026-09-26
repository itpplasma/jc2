# G10b profile labels: boundary branches do not acquire affine carriers

**Disposition: PRECISE PROFILE-SCOPED BLOCK.** The affine-fibre certificate is source-valid on each actual affine component, but the reviewed G10b profile supplies no branch transfer from its boundary divisors to those components. This does not advance T1 or exclude/realize the survivor. T2 remains separate.

## Keep the two G10b divisors distinct

For an actual polynomial Keller pair, retain the reviewed G10b survivor with distinct divisors:

- `E` is a one-component, noncritical `P`-dicritical with `P|_E` nonconstant and `Q` having pole order `q_E > 0`. The positive-gradient case has `q_E > M_E`, with `δ = q_E - M_E > 0`.
- `D` and `E` are distinct: `D != E`. The required strongly non-equisingular common dicritical is `D`; both `P|_D` and `Q|_D` are nonconstant, with restriction degrees at least two.

Both are divisors in the source boundary of a compactification. `D`'s finite target image does not make its source points affine. `E`'s generic point maps to target `Q = ∞`, so its generic branch cannot map to any finite affine target point (`(p,q)`). Do not merge `D` and `E`, reuse one branch label across them, or infer an affine-fibre component label from equality of target values.

## What has a source-certified affine carrier

For every finite `p`, the actual affine fibre `P=p` is smooth and reduced, and its irreducible components `A` are pairwise disjoint. On each such `A`, `Q|_A` is nonconstant and unramified; every affine point of `P=p, Q=q`, when present, has local intersection multiplicity one. These are source-certified affine carriers and constraints.

The labels `D` and `E` have no source-certified affine carrier in the reviewed evidence. The compactified horizontal branch identities retain their own boundary-divisor labels; the finite-ramification adapter assigns their generic-fibre points to boundary incidences and records their canonical orders. It does not turn those points into affine points. An affine component closure may meet a boundary divisor in the compactification, but such an intersection is boundary incidence, not an identification of the boundary branch with an affine point.

Consequently, the affine multiplicity-one / unramified certificate rules out a proposed transfer only if that transfer explicitly asserts higher contact or finite ramification at an affine point. It cannot be applied to `E`, its positive gap `δ`, or a finite-valued branch on `D` without a source-valid transfer theorem that identifies the branch with an actual affine point and preserves all labels and incidences. No such theorem is supplied by fixed-selector branchwise contact, scalar RH, or two-fibre subtraction. Components on different critical fibres cannot silently inherit a shared label.

## Profile status and limits

This work records the precise missing bridge: construct a source-carried transport from the separately labeled boundary branches on `D` and `E` to affine components and finite `Q`-values, preserving component splits, vertical-only branches, and all boundary incidences. Until then, no affine certificate tests the G10b boundary profile. This is a profile-scoped block, not a proof that every formal assignment is realizable.

The `y`-chart example with ρ=1 refutes only an unconditional ρ≥2 claim on the broad equal-pole class. Its zero positive gap does not realize or refute the positive-gap G10b/T1 route. Nothing here changes T1, and the conditional T2 implication from a sign result to μ=1 remains independent.

**Nonclaims:** no affine carrier for `D` or `E`; no transfer/exhaustion theorem; no T1 sign or exclusion; no source realization; no T2 or JC2 conclusion. No graph, queue, plan, or other capsule was changed.

## Provenance

Checkout base: `8f80d6be36f361b5f86190bea776a5c936a6eca6`. The exact uncommitted result patch and pinned input hashes are recorded in `freeze.json`. No tests were run because this is a scoped mathematical synthesis with no independent behavioral oracle.
