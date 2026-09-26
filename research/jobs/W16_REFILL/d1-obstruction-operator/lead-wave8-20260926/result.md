# Wave 8 lead synthesis: W16_INTEGRALITY

**Disposition:** two exact fixed-profile exclusions, four scoped narrowings/blocks, and one reused no-go packet. No uniform W16_INTEGRALITY conclusion or status promotion follows. Both fixed-profile exclusions have fresh independent Luna review with scoped pass verdicts. The aligned-profile review retained an initial incorrect draft and records the reviewer’s corrected arithmetic; neither result implies controller promotion.

## Capsule outcomes

- **membership-end-row-rank:** on the aligned `(d,h,k)=(3,2,3)`, `r=s^6` profile, the exact all-pivot membership converse plus the vector-field argument excludes every full array with `kappa!=0`, including vanishing-pivot strata. This is profile-specific, not a uniform variable-profile exclusion. The fresh worker audit is in `../membership-end-row-rank/aligned-quartic-euler-20260926/worker-audit-20260926.md`; independent review returned `passes for the claimed exact aligned profile`; see `../membership-end-row-rank/aligned-quartic-euler-20260926/review-independent-luna-wave8-20260926/review.md` and its retained correction history.
- **second-layer-quotient:** no new artifact was needed. Existing complete-array evidence retains the `(2,3), d>=3` `A2` residue, all power/Jacobian and membership rows, both endpoints, and `kappa!=0`; feasibility of that coupled finite ideal remains unresolved. The cited worker freeze predates this wave (base `cad573c12911ab688aa21afc9cea734e9539237a`), and is committed input in the dispatched base.
- **rootwise-to-global-image:** for fixed `d=1,p=2,q=3,deg(r)=3`, `R0--R2` force `r|A1^2`; a simple root (or the triple root) makes both `A1` and `Y` vanish, contradicting the retained low endpoint `X'Y-A1 B3'=kappa`. This is a same-array exclusion; fresh independent review returned `PASS WITH SCOPE`; see `../rootwise-to-global-image/worker-root-multiplicity-endpoint-20260926/review-independent-luna-wave8-20260926/review.md`.
- **rank-drop-stratification:** the actual shifted coefficient `G2=S15`, scalar-free compatibility, every power/Jacobian/membership row, both endpoints, and the sixfold root are retained. No unit certificate for the full saturated ideal or admissible nonzero-`kappa` point was found.
- **prefix-lift-boundary:** the fixed variable-`P` control reaches the `t^11` recurrence only over `C(s)` and fails actual power support at `t^16`; it is not a class-wide exclusion or Keller source.
- **collision-full-support-control:** the endpoint determinant is 7 (7/4 for divided differences), so moving endpoints are uniquely determined and add no constraints to the bounded lower-jet family. The all-parameter order-six compatibility locus remains unclassified.
- **row-return-semigroup:** the `d=2,r=1` same-array result retains the corrected top membership row and eleven endpoint membership rows. No joint elimination or admissible nonzero-`kappa` array was obtained; SymPy was unavailable, so no new computational verification of the Jacobian expansion is claimed.

## Worker ID to capsule

- `/root/wave8_lead2_integrality/w16_membership_minor` → `W16_REFILL/d1-obstruction-operator/membership-end-row-rank`
- `/root/wave8_lead2_integrality/w16_second_layer` → `W16_REFILL/d1-obstruction-operator/second-layer-quotient`
- `/root/wave8_lead2_integrality/w16_rootwise_global` → `W16_REFILL/d1-obstruction-operator/rootwise-to-global-image`
- `/root/wave8_lead2_integrality/w16_rank_strata` → `W16_REFILL/d1-obstruction-operator/rank-drop-stratification`
- `/root/wave8_lead2_integrality/w16_prefix_lift` → `W16_REFILL/d1-obstruction-operator/prefix-lift-boundary`
- `/root/wave8_lead2_integrality/w16_collision_control` → `W16_REFILL/resonant-line-thickenings/collision-full-support-control`
- `/root/wave8_lead2_integrality/w16_row_return` → `W16_REFILL/delayed-cohomology-return/row-return-semigroup`

## Unresolved discriminator

The two exclusions cannot be combined into a source-global theorem: they concern distinct fixed coefficient profiles. The main missing implication is a uniform same-array obstruction across the surviving profiles, retaining full polynomial termination, all literal membership rows, both endpoints, and nonzero Jacobian. Immediate finite targets remain the `(2,3), d>=3` saturated ideal and the variable lower-jet/order-six collision ideal, without generic-pivot localization or finite-prefix universalization.

No queue, proof graph, shared rule, or prior was edited. No result is promoted.
