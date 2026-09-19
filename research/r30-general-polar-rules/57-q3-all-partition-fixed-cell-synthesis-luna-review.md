# Luna Max review — q=3 all-partition fixed-cell synthesis

19 September 2026. **PASS WITH SCOPE.** This is an independent integration
review of candidate note 56. It does not promote `PLAN.md` or
`docs/proof-graph.yaml`; JC2 and the unrestricted q=3 theorem remain open.

## Frozen candidate and manifest

The reviewed candidate is
`research/r30-general-polar-rules/56-q3-all-partition-fixed-cell-synthesis.md`.
Its current SHA-256 is

```text
689c90dd7f1c74263e5010165b6c9bcd08aa816664754750f6163b04bf705d84
```

The declared and actual base are the same current main commit:

```text
43082bff0a7d05f585fa1d8cf1875620fcec8b10
```

Because note 56 is untracked, its exact `/dev/null` binary-patch digest is

```text
afc6a22387384ff4d9d9a17fffbf6634d452c7cb8322e2d4d3b7fab15ae7cb7c
```

The candidate is excluded from its 37-path input manifest. I independently
recomputed the ordered manifest digest as

```text
6279cb9d09506ad2dc1d343e13f19c926762bca2b3b4831ffa19e22376a4f058
```

All 37 paths exist, are tracked, and are byte-identical to the frozen base;
there are no named-input modifications. The exact ordered list is:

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

The current graph hash is

```text
b1f434a5a42183cfa3c12de7eddc59901d74e232fb8cd439be014d9bf600174a
```

It was read only. The graph confirms `R27_Q3_SOURCE_TO_CHART_BRIDGE` is
`OPEN`, `R27_Q3_SUBMERSION_COUPLED` is `OPEN`, and the diagonal normalization
node is an `INDEPENDENT-PASS` conditional coordinate lemma.

## Eleven-partition status and hash audit

The table below is the exact graph status at the frozen base. Full hashes are
shown for both the representative candidate note and its Luna review. A
triple-root row is repeated three times because it represents three distinct
degree-six partitions, not one partition counted three ways.

| partition | graph node and status | note SHA-256 | review SHA-256 |
|---|---|---|---|
| `[1^6]` | `R27_Q3_SMALLEST_POLAR_BUDGET` — **CONDITIONAL** | `1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4` | `457a9960daec57538fd73defe606d627d9efbb96cba81d727b300688448877f9` |
| `[6]` | `R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION` — **INDEPENDENT-PASS** | `404be980c7bb3def5fe0ccb464d048c25e2fb134e84281c2e4272df5c8f1b8f5` | `c022e5cfecba0c97c64d33b9f87a442b7efd505fa26738eb134155fa1566da10` |
| `[5,1]` | `R27_Q3_FULL_FIVE_ONE_EXCLUSION` — **INDEPENDENT-PASS** | `246d55363c28c01685b9d1fce307628da5417922c8b3abf9b2217d5fd7a39b99` | `c022e5cfecba0c97c64d33b9f87a442b7efd505fa26738eb134155fa1566da10` |
| `[4,2]` | `R30_Q3_FOUR_TWO_COMPLETENESS_SYNTHESIS` — **INDEPENDENT-PASS** | `dfa8657df1dfc2d49dc7c9d9b9735124ad93e2a8d1de2b92e687e7ad7e649636` | `0dc30ba8de0ab8862b58b697e92bc1b9c7e1fbd4cf93637a7485c1be3aec69f5` |
| `[4,1,1]` | `R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS` — **INDEPENDENT-PASS** | `a802df7f03a90d1420e9dfb890283f7e6f04be703c39c91370b48bfa98589d9a` | `fcd6e58d34bd0e30100ebd096067d4c51e96a25779f4523fcdcd50fd997cc267` |
| `[3,3]` | `R29_Q3_TRIPLE_PARTITION_SYNTHESIS` — **INDEPENDENT-PASS** | `be64092ecf900f64f6d597ae74fd0f839dd590fbe5a23feec1afe8034f27f2da` | `0237d8c7b48c84d7e2a50624a58ac599fde3491e625865a346dc2255f62037c8` |
| `[3,2,1]` | `R29_Q3_TRIPLE_PARTITION_SYNTHESIS` — **INDEPENDENT-PASS** | `be64092ecf900f64f6d597ae74fd0f839dd590fbe5a23feec1afe8034f27f2da` | `0237d8c7b48c84d7e2a50624a58ac599fde3491e625865a346dc2255f62037c8` |
| `[3,1,1,1]` | `R29_Q3_TRIPLE_PARTITION_SYNTHESIS` — **INDEPENDENT-PASS** | `be64092ecf900f64f6d597ae74fd0f839dd590fbe5a23feec1afe8034f27f2da` | `0237d8c7b48c84d7e2a50624a58ac599fde3491e625865a346dc2255f62037c8` |
| `[2,2,2]` | `R30_Q3_TWO_TWO_TWO_COMPLETENESS_SYNTHESIS` — **INDEPENDENT-PASS** | `77760b3a45443f318e7cb87d42f6a44bf69f290be610994dddcebc0dbcb07900` | `e2eaeb2f8c96c0d0e2bbd5bc23c7a58af1c23b33574c463b77bb777ba2ae04a6` |
| `[2,2,1,1]` | `R30_Q3_TWO_TWO_ONE_ONE_COMPLETENESS_SYNTHESIS` — **INDEPENDENT-PASS** | `b5a6effc3c0a301c62dfd7549413044412de5473670849a5d11308736da7a9d0` | `6338a5b6122a3b3882d9cc0ab58bbe08603bbe7f2c2e64922d8293f6897e405e` |
| `[2,1,1,1,1]` | `R30_Q3_TWO_ONE_ONE_ONE_ONE_DELTA_FILTER` — **CONDITIONAL** | `960ff90f1d8a1ce5cd5ae7ccccbf781fcd1a56be7a0be037fb0f727684a02f5a` | `e2c3288e686fa7f9a04b51557a08fe169d088b972e5b5999e94c415a3b137079` |

The distinction is substantive: seven named synthesis/exclusion nodes are
`INDEPENDENT-PASS` at their literal scopes, while the squarefree budget row
and the `[2,1,1,1,1]` fiber/delta row remain `CONDITIONAL`. A bounded review
does not relabel either conditional graph node.

## Replay and cited-receipt audit

Five representative characteristic-zero controls were rerun from the frozen
worktree; each exited zero:

```text
python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
  PASS R27 smallest-q3 polar budget; affine critical length 24
python3 research/r24-common-prefix/check_q3_sixfold_opposite_face.py
  PASS q=3 sixfold opposite-face exclusion
python3 research/r24-common-prefix/check_q3_full_five_one_hensel.py
  PASS; E2..E6 imply (B*D*(A-1))^3=0 on the legal branch
python3 research/r30-general-polar-rules/check_four_two_linear_b_degree_drop.py
  PASS; H=0, H!=0, and direct g5..g9 systems return [-1]
python3 research/r30-general-polar-rules/check_q3_two-one-one-one-one_fiber_delta.py
  PASS; fixed budget gives delta 12 > away capacity 10
```

The remaining fixed-cell receipts were inspected in the frozen cited review
notes rather than represented as new runs here: note 39 records all 15
triple-partition replays plus the inherited budget; note 47 records seven
`[2,2,2]` replays; note 49 records eleven `[2,2,1,1]` replays, including the
intentional g5-only `OPEN` probe; note 51 records its seven allocation
replays; and note 55 records all eleven `[4,2]` allocation replays, including
the admitted `(0,2)` repair and the lowercase linear-`B`, `b2=0` chart. Those
receipts are consistent with the full hashes and graph statuses above.

The `[4,2]` status therefore does not silently omit either named boundary:
the reviewed R29 `(0,2)` stratum is admitted only through notes 10/11, and
the projective degree-drop stratum is the independently reviewed lowercase
`B0=p*t`, `b2=0` note 52/53. No uppercase independent projective candidate is
in the manifest or used in the table.

The retracted implication

```text
C0 != b^2/(4e)  =>  I=6
```

is not used as a global closure. The cited note 55 explicitly separates the
`C0=0` witnesses and branch-complete controls; note 51 likewise records the
`C0=0` split for `[4,1,1]`. The integration note imports those reviewed
statuses and adds no stale inference.

## Verdict and scope

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact manifest/status/hash reconciliation and bounded
  partition integration for the literal normalized packet-13 cell
  q=3, ell=0, r=2, with degree-six opposite face, lambda!=0,
  pairwise-separated finite roots, affine submersion/reduced fibers,
  finite smooth contacts, no common polar component, and inherited
  opposite-infinity budget 24.
FIRST UNSUPPORTED IMPLICATION: transporting an arbitrary q=3 RNS
  passport/source into this literal packet-13 chart with its maximal face,
  direct nonzero residual row, removable prefix, separated roots, and the
  inherited budget. This is exactly the graph's OPEN
  R27_Q3_SOURCE_TO_CHART_BRIDGE; diagonal normalization is only conditional.
SCOPED REPAIR: none. The candidate's current bytes, 37-path manifest,
  eleven statuses, and cited replay receipts reconcile; no substantive
  mathematical repair was made.
CONDITIONAL SUFFIX: subject to the displayed packet hypotheses, the table
  preserves the reviewed fixed-cell conclusions at the statuses shown.
NON-CLAIMS: no source-to-chart theorem, no arbitrary-passport or collision/
  leakage-zero closure, no r>2 or ell=1 result, no immersed-endpoint result,
  no end-to-end q=3 theorem, and no unrestricted JC2 conclusion.
```

No `PLAN.md` or `docs/proof-graph.yaml` edit was made by this review.
