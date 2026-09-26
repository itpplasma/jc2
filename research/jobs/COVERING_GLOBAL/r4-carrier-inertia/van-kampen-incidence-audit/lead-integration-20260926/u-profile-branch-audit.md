# Same-source audit of the `(1,1)` u-profile

**Disposition:** scoped no-go for excluding `(g_u,k_u)=(1,1)` from the currently imported scalar and divisor ledgers. The branch is compatible with their full degree-eleven ramification accounting. The three-polar adapter excludes it only when separately admitted as an actual-source premise.

## Exact accounting

Keep the same field extension of degree `mu=11`, both target coordinates, and the full eleven sheets. On a generic `u`-fibre the map given by `v` has degree 11. The same-source R4 divisor data give total finite ramification

`R_u = (3-1)*2*deg_u(D) + (2-1)*1*deg_u(D') = 8+4=12`,

using `deg_u(D)=2`, `deg_u(D')=4`. At each of the two generic intersections with `D`, inertia is `3^2 1^5`; this retains the five index-one sheets at each value. At each of the four generic intersections with `D'`, inertia is `2 1^9`; this retains nine index-one sheets at each value. Summing the ramification contributions over these distinct values gives 8 and 4 respectively, hence 12.

Riemann–Hurwitz on the completed generic fibre says

`12 = 11 + 2g_u + k_u - 2`,

so `2g_u+k_u=3`. Since `k_u>=1`, the complete integer list is `(0,3)` and `(1,1)`. In the second branch, the degree-11 polar divisor with one support point has order 11. Its infinity ramification contribution is 10. Thus total ramification is `12+10=22`, exactly `2g_u-2+2*11` for genus one. No scalar or branch-cycle contradiction occurs; all eleven sheets are accounted for.

## Premise boundary

The existing two-output result explicitly *takes* `(g_u,k_u)=(0,3)` as the reviewed three-polar input; its directional equation does not derive that value. The conditional composition likewise lists the profile among its admitted same-source hypotheses. The exterior-cover argument can extend three already admitted polar sections and prove completeness of their polar record, but it cannot be used to infer that there are three sections when the competing profile has one pole. The actual-source `D union D'` support list and its finite degree-two/four projections do not, in the reviewed results, supply the missing count of distinct poles over `v=infinity`.

Therefore `(1,1)` remains a real admission gate. Closing it requires a source theorem that rules out a genus-one generic `u`-fibre with one `v`-pole (or directly supplies the three-polar family) under the exact Keller hypotheses, or an independent exclusion using its one-pole infinity germ and all finite marks. None of the cited source-geometry imports provides that implication. The present calculation is not a source realization of this profile, and does not show it is realizable.

**Falsifier for this audit:** a same-source theorem deriving `k_u=3` or otherwise contradicting the complete genus-one/one-pole ramification ledger without assuming the three-polar adapter. This note makes no R4/R6/R7, Row8c, or JC2 promotion.

## Provenance

Same-source inputs: `research/jobs/COVERING_GLOBAL/source-geometry-imports/two-output-geometry/result.md` (reviewed directional ledger) and `research/jobs/COVERING_GLOBAL/r4-carrier-inertia/van-kampen-incidence-audit/astra-xhigh-20260926T013522Z/fresh-astra-composition-review.md` (conditional composition and explicit admitted profile). This note only sharpens the unresolved `(1,1)` premise gate in the assigned capsule.
