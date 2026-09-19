# R30 candidate — bounded all-partition q=3 fixed-cell synthesis

19 September 2026. **CANDIDATE SYNTHESIS — NO STATUS PROMOTION.** JC2
remains **OPEN**. This note reconciles the reviewed partition nodes at one
literal packet-13 cell; it does not edit `PLAN.md` or `docs/proof-graph.yaml`,
and it adds no new elimination.

## Terminal claim, established packet, and first gap

**TERMINAL CLAIM.** At the literal normalized packet-13 cell

```text
q=3, ell=0, r=2,
A0 a degree-six opposite-face polynomial,
lambda != 0,
(P_x,P_y)=C[x,y],
pairwise-separated finite face roots,
finite smooth critical contacts,
reduced compactified fibers/no common polar component,
fixed opposite-infinity budget = 24,
```

the eleven degree-six root partitions are all represented by a named
fixed-cell evidence node. The squarefree `[1^6]` branch is removed by the
reviewed 24-unit polar budget. The repeated-root partitions are removed, or
their required budget-surviving allocations are excluded, by the named
position-honest local, algebraic, and fiber/delta controls. The qualifiers in
the graph are retained: this is a bounded all-partition synthesis, not an
end-to-end q=3 theorem.

Here `lambda != 0` is the retained residual/leakage hypothesis, and the
24-unit statement is inherited from `R27_Q3_SMALLEST_POLAR_BUDGET`. For a
repeated partition, `I_rho` denotes the local opposite-infinity
strict-transform polar contact at the marked root `rho`; the relevant
budget-surviving equation is the corresponding sum of the `I_rho`.
No source translation or rational recentering is added to the packet.

**SOURCE.** The selected graph nodes and their recorded notes, reviews, and
checkers at main `43082bff0a7d05f585fa1d8cf1875620fcec8b10` (the complete
ordered manifest is below). Existing review verdicts are evidence at their
stated scopes; they are not silently promoted to a global theorem.

**FIRST UNSUPPORTED IMPLICATION.** Starting with an arbitrary q=3 RNS
passport source, infer that allowed source/target operations put it in this
literal packet-13 normalized cell with the required maximal face, direct
nonzero residual row, removable common prefix, `lambda != 0`, separated roots,
submersion/reduced fibers, and fixed 24-unit budget. The graph records
`R27_Q3_SOURCE_TO_CHART_BRIDGE` as **OPEN**. The reviewed
`R27_Q3_DIAGONAL_NORMALIZATION_BRIDGE` is only a conditional legal coordinate
lemma once its source hypotheses are already supplied; it is not the missing
source-reduction theorem.

**FALSIFIER FOR THIS BOUNDED CLAIM.** Within the retained packet, a legal
source satisfying all displayed hypotheses and one of the tabled partition
allocations while remaining critical-point-free, or a replay/hash mismatch in
one of the load-bearing reviewed inputs, would falsify this synthesis. A
collision, leakage-zero source, failed submersion, or source outside the
packet is outside the claim rather than a counterexample to it.

**FORBIDDEN INFERENCES.** A reviewed local cap is not a source-to-chart
bridge; a finite characteristic-zero system is not a uniform all-degree
theorem; an inherited 24-unit budget is not proved for arbitrary passports;
and a review `PASS` does not change a graph node whose status is
`CONDITIONAL`.

## Frozen base, graph audit, and input manifest

The frozen base is

```text
43082bff0a7d05f585fa1d8cf1875620fcec8b10
```

The candidate note itself is excluded from the input manifest. The selected
node query was run with

```text
python3 scripts/proof_context.py \
  --node R27_Q3_SMALLEST_POLAR_BUDGET \
  --node R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION \
  --node R27_Q3_FULL_FIVE_ONE_EXCLUSION \
  --node R30_Q3_FOUR_TWO_COMPLETENESS_SYNTHESIS \
  --node R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS \
  --node R29_Q3_TRIPLE_PARTITION_SYNTHESIS \
  --node R30_Q3_TWO_TWO_TWO_COMPLETENESS_SYNTHESIS \
  --node R30_Q3_TWO_TWO_ONE_ONE_COMPLETENESS_SYNTHESIS \
  --node R30_Q3_TWO_ONE_ONE_ONE_ONE_DELTA_FILTER \
  --list-files
```

The manifest is the 37-path ordered unique list obtained from those node
records (the CLI's display order is not used as an implicit ordering):

```text
research/r24-common-prefix/13-q3-smallest-source-polar-budget.md
research/r24-common-prefix/check_q3_smallest_polar_budget.py
research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md
research/r24-common-prefix/audit-20260919-sonnet-polar-budget.md
research/r24-common-prefix/audit_20260919_sonnet_polar_budget.py
research/r24-common-prefix/14-q3-sixfold-opposite-face-exclusion.md
research/r24-common-prefix/check_q3_sixfold_opposite_face.py
research/r24-common-prefix/16-q3-sixfold-all-positions.md
research/r24-common-prefix/check_q3_sixfold_all_positions.py
research/r24-common-prefix/audit-20260919-sonnet-sixfold.md
research/r24-common-prefix/audit_20260919_sonnet_sixfold.py
research/r24-common-prefix/audit_20260919_sonnet_sixfold_groebner.sage
research/r24-common-prefix/23-q3-base-luna-review.md
research/r29-local-repeated-root-polar/01-fivefold-translated-newton-reduction.md
research/r29-local-repeated-root-polar/check_fivefold_translated_newton_reduction.py
research/r29-local-repeated-root-polar/02-fivefold-translated-high-contact-exclusion.md
research/r29-local-repeated-root-polar/check_fivefold_translated_high_contact_exclusion.py
research/r24-common-prefix/17-q3-five-one-Bzero-exclusion.md
research/r24-common-prefix/check_q3_five_one_Bzero.py
research/r24-common-prefix/18-q3-full-five-one-exclusion.md
research/r24-common-prefix/check_q3_full_five_one_hensel.py
research/r24-common-prefix/audit-20260919-sonnet-five-one.md
research/r24-common-prefix/audit_20260919_sonnet_five_one.py
research/r24-common-prefix/audit_20260919_sonnet_five_one_groebner.sage
research/r30-general-polar-rules/54-q3-four-two-completeness-synthesis.md
research/r30-general-polar-rules/55-q3-four-two-completeness-synthesis-luna-review.md
research/r30-general-polar-rules/50-q3-fourfold-allocation-synthesis.md
research/r30-general-polar-rules/51-q3-fourfold-allocation-synthesis-luna-review.md
research/r29-local-repeated-root-polar/38-q3-triple-partition-synthesis.md
research/r29-local-repeated-root-polar/39-q3-triple-partition-synthesis-luna-review.md
research/r30-general-polar-rules/46-q3-two-two-two-completeness-synthesis.md
research/r30-general-polar-rules/47-q3-two-two-two-completeness-luna-review.md
research/r30-general-polar-rules/48-q3-two-two-one-one-completeness-synthesis.md
research/r30-general-polar-rules/49-q3-two-two-one-one-completeness-luna-review.md
research/r30-general-polar-rules/42-q3-two-one-one-one-one-fiber-delta-closure.md
research/r30-general-polar-rules/43-q3-two-one-one-one-one-fiber-delta-luna-review.md
research/r30-general-polar-rules/check_q3_two-one-one-one-one_fiber_delta.py
```

The ordered `sha256sum` output for these paths has digest

```text
6279cb9d09506ad2dc1d343e13f19c926762bca2b3b4831ffa19e22376a4f058
```

The current `docs/proof-graph.yaml` hash used for the status audit is

```text
b1f434a5a42183cfa3c12de7eddc59901d74e232fb8cd439be014d9bf600174a
```

`PLAN.md` and `docs/proof-graph.yaml` were read but not changed. No prior
checker is replayed here: the listed synthesis/review files carry their
bounded replay receipts, and this integration freezes their bytes and graph
statuses rather than presenting a new computation as a theorem.

## Status and hash reconciliation

The status column is the exact graph status at the frozen base. The note and
review hashes are included to prevent a prose summary from drifting away from
the reviewed inputs. `INDEPENDENT-PASS` means independently reviewed at the
node's literal scope; it does **not** remove the inherited packet hypotheses.

| `A0` partition | graph node (status) | representative note SHA-256 | review SHA-256 | fixed-cell evidence |
|---|---|---|---|---|
| `[1^6]` | `R27_Q3_SMALLEST_POLAR_BUDGET` (**CONDITIONAL**) | `13-q3-smallest-source-polar-budget.md`: `1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4` | `19-q3-smallest-polar-budget-luna-review.md`: `457a9960daec57538fd73defe606d627d9efbb96cba81d727b300688448877f9` | Squarefree opposite face leaves affine critical length `81-27-30=24`; hence a critical-point-free source must leave the squarefree branch. This is conditional on the normalized packet and inherited budget. |
| `[6]` | `R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION` (**INDEPENDENT-PASS**) | `14-q3-sixfold-opposite-face-exclusion.md`: `404be980c7bb3def5fe0ccb464d048c25e2fb134e84281c2e4272df5c8f1b8f5` | `23-q3-base-luna-review.md`: `c022e5cfecba0c97c64d33b9f87a442b7efd505fa26738eb134155fa1566da10` | The actual-root-position branches force insufficient polar contact or the unit ideal; the full sixfold partition is excluded for nonzero `lambda` in the fixed cell. |
| `[5,1]` | `R27_Q3_FULL_FIVE_ONE_EXCLUSION` (**INDEPENDENT-PASS**) | `18-q3-full-five-one-exclusion.md`: `246d55363c28c01685b9d1fce307628da5417922c8b3abf9b2217d5fd7a39b99` | `23-q3-base-luna-review.md`: `c022e5cfecba0c97c64d33b9f87a442b7efd505fa26738eb134155fa1566da10` | The `B0=0` branch has local contribution at most 12; the remaining legal Hensel branch is empty. The translated `[5,1]` partition is excluded at this fixed scope. |
| `[4,2]` | `R30_Q3_FOUR_TWO_COMPLETENESS_SYNTHESIS` (**INDEPENDENT-PASS**) | `54-q3-four-two-completeness-synthesis.md`: `dfa8657df1dfc2d49dc7c9d9b9735124ad93e2a8d1de2b92e687e7ad7e649636` | `55-q3-four-two-completeness-synthesis-luna-review.md`: `0dc30ba8de0ab8862b58b697e92bc1b9c7e1fbd4cf93637a7485c1be3aec69f5` | The reviewed `B0=0`, `(0,0)`, `(1,0)`, `(2,0)`, `(1,1)`, finite `(0,1)`, `(0,2)`, and projective linear-`B` degree-drop `(0,1)` strata are below 24 or have their required high-contact systems excluded. |
| `[4,1,1]` | `R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS` (**INDEPENDENT-PASS**) | `50-q3-fourfold-allocation-synthesis.md`: `a802df7f03a90d1420e9dfb890283f7e6f04be703c39c91370b48bfa98589d9a` | `51-q3-fourfold-allocation-synthesis-luna-review.md`: `fcd6e58d34bd0e30100ebd096067d4c51e96a25779f4523fcdcd50fd997cc267` | The two simple roots carry no opposite-infinity units; every retained fourfold-root allocation is at most 14 (or is excluded by the reviewed characteristic-zero system), so the required 24 cannot occur. |
| `[3,3]`, `[3,2,1]`, `[3,1,1,1]` | `R29_Q3_TRIPLE_PARTITION_SYNTHESIS` (**INDEPENDENT-PASS**) | `38-q3-triple-partition-synthesis.md`: `be64092ecf900f64f6d597ae74fd0f839dd590fbe5a23feec1afe8034f27f2da` | `39-q3-triple-partition-synthesis-luna-review.md`: `0237d8c7b48c84d7e2a50624a58ac599fde3491e625865a346dc2255f62037c8` | The reviewed maxima are respectively 22, 17, and 14; the remaining `[3,2,1]` simple-zero allocations are covered by the reviewed fiber/delta bridge. |
| `[2,2,2]` | `R30_Q3_TWO_TWO_TWO_COMPLETENESS_SYNTHESIS` (**INDEPENDENT-PASS**) | `46-q3-two-two-two-completeness-synthesis.md`: `77760b3a45443f318e7cb87d42f6a44bf69f290be610994dddcebc0dbcb07900` | `47-q3-two-two-two-completeness-luna-review.md`: `e2eaeb2f8c96c0d0e2bbd5bc23c7a58af1c23b33574c463b77bb777ba2ae04a6` | The exhaustive `B0` split (zero, none, one simple/double, two simple) is covered; the generic and midpoint two-zero strata are separately excluded. This remains conditional on packet, root separation, submersion/reduced fibers, and budget. |
| `[2,2,1,1]` | `R30_Q3_TWO_TWO_ONE_ONE_COMPLETENESS_SYNTHESIS` (**INDEPENDENT-PASS**) | `48-q3-two-two-one-one-completeness-synthesis.md`: `b5a6effc3c0a301c62dfd7549413044412de5473670849a5d11308736da7a9d0` | `49-q3-two-two-one-one-completeness-luna-review.md`: `6338a5b6122a3b3882d9cc0ab58bbe08603bbe7f2c2e64922d8293f6897e405e` | The one-/zero-root allocations reduce to the two-double-zero case; same-critical-value delta, generic distinct-value g5/g6/g7, and rank-drop delta controls exhaust that case under the retained hypotheses. |
| `[2,1,1,1,1]` | `R30_Q3_TWO_ONE_ONE_ONE_ONE_DELTA_FILTER` (**CONDITIONAL**) | `42-q3-two-one-one-one-one-fiber-delta-closure.md`: `960ff90f1d8a1ce5cd5ae7ccccbf781fcd1a56be7a0be037fb0f727684a02f5a` | `43-q3-two-one-one-one-one-fiber-delta-luna-review.md`: `e2c3288e686fa7f9a04b51557a08fe169d088b972e5b5999e94c415a3b137079` | Only the double root carries origin-side contact; the budget forces `I_a=24`, while the reduced `(4,6)` fiber has away-corner capacity 10 and contact delta 12. The review is a bounded PASS, but the graph status remains CONDITIONAL. |

Thus the requested inventory is complete: `[1^6]`, `[6]`, `[5,1]`, `[4,2]`,
`[4,1,1]`, the three triple-root partitions, `[2,2,2]`, `[2,2,1,1]`, and
`[2,1,1,1,1]` occur exactly once in the table. The class distinction is
material: the two `CONDITIONAL` nodes cannot be relabeled
`INDEPENDENT-PASS` merely because their bounded reviews passed.

## Fixed-cell completion criterion

Call the all-partition packet **complete at the fixed-cell level** only if all
of the following are visible in the evidence, with no hidden source change:

1. The eleven degree-six partitions above are enumerated, including the
   squarefree branch and every repeated-root passport.
2. For `[1^6]`, the two projective infinity orders and the degree-nine Bezout
   calculation give affine length 24, so submersion cannot coexist with the
   squarefree opposite face.
3. For each repeated-root node, its own reviewed allocation split is
   exhaustive at the literal source-coordinate image: identically zero and
   nonzero first bands, root-order allocations, rank-drop/degree-drop charts,
   and the named separated-position strata are not silently identified.
4. Every allocation that could supply the required 24 units is either below
   the budget, has an exact characteristic-zero legal system with no
   solution, or contradicts the reviewed reduced-fiber delta capacity. A
   local bound on one branch alone does not satisfy this criterion.
5. The same inherited hypotheses are displayed for every row:
   `lambda != 0`, pairwise root separation, affine submersion and reduced
   fibers/no common polar component, finite contacts, and the fixed 24-unit
   budget.

Under this criterion, the table is an all-partition **candidate
reconciliation** for the literal packet. Its logical strength is the graph
status in the table: seven partition syntheses are `INDEPENDENT-PASS` at
their stated fixed-cell scopes, while the squarefree budget node and the
`[2,1,1,1,1]` node remain `CONDITIONAL`. The criterion does not manufacture
a common source bridge or promote the conditional rows.

## Inherited premise boundaries

These are separate premises, not one undifferentiated “q=3” assumption.

* **Source-to-chart and normalization.** `R27_Q3_SOURCE_TO_CHART_BRIDGE` is
  **OPEN**. `R27_Q3_DIAGONAL_NORMALIZATION_BRIDGE` is an
  `INDEPENDENT-PASS` conditional coordinate lemma, but its own boundary says
  diagonal scaling preserves a nonconstant common prefix. No source
  translation or rational recentering is allowed here.
* **Nonzero leakage.** Every row retains `lambda != 0` (and its local legal
  divisors). The `lambda=0` boundary, and any source where the residual row
  vanishes, are not covered. `B0=0` in an allocation table is not permission
  to set `lambda=0`.
* **Submersion and reduced fibers.** The calculations retain
  `(P_x,P_y)=C[x,y]`, no common polar component, finite smooth critical
  graphs, and the reduced compactified fibers used by the delta arguments.
  The aggregate graph target `R27_Q3_SUBMERSION_COUPLED` is still **OPEN**;
  these are hypotheses of the fixed-cell rows, not a proof for arbitrary
  sources.
* **Root separation.** Each repeated partition is position-honest but
  assumes distinct locations for its distinct roots. Collision divisors and
  the associated merged passports are outside this table; no collision is
  removed by an unrecorded translation.
* **Fixed budget.** The 24 units are imported from the reviewed R27
  squarefree/normalized calculation and reused as the repeated-root budget.
  This note does not derive that budget from an arbitrary passport, mate
  degree, or source cell.
* **Immersed and other passports.** `r>2`, `ell=1`, the immersed `g=1`
  endpoint, other source cells/passports, later native-band regimes not
  represented by the packet, and all collision/leakage-zero strata remain
  open. In particular, the table is not an unrestricted q=3 result and does
  not address the full JC2 mission.

## Integration record

**MODE / RESULT:** `INTEGRATE / candidate fixed-cell all-partition
reconciliation`.

**ESTABLISHED:** The graph-status audit and the frozen manifest reconcile the
requested eleven partitions without inventing a new mathematical step. The
reviewed fixed-cell conclusions are preserved with their exact evidence
classes and boundaries.

**FIRST GAP:** the open source-to-chart/passport and normalization implication
that would place an arbitrary q=3 source in this packet; the aggregate
submersion-coupled theorem is also open.

**SURVIVING CONDITIONAL SUFFIX:** If the packet, leakage, separation,
submersion/reduced-fiber, and 24-unit premises are supplied for a source, the
table supplies the reviewed partition-level fixed-cell exclusions at the
statuses shown above.

**NON-CLAIMS:** no end-to-end q=3 theorem, no all-passport result, no
immersed-endpoint result, no collision or leakage-zero closure, no arbitrary
source normalization, and no unrestricted JC2 conclusion.

No `PLAN.md` or `docs/proof-graph.yaml` edit is part of this candidate.
