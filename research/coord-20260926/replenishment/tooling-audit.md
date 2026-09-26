# Final tooling audit — 26 September 2026

Read-only scope: commit `6c78d41f` relative to `ae342cd1`, plus the current seven modified queue/graph files. No Git mutation, shared-file edit, child, mathematical computation, or checker fleet was run. Root owns final validation and push.

## Working interfaces and persistent settings

- No diff in `AGENTS.md`, `CLAUDE.md`, `PLAN.md`, `docs/agent/`, `scripts/`, `tests/`, `opencode.json`, or `model-pool.tsv` relative to `ae342cd1`. The one-off Astra workflow has not rewritten these persistent instructions, scheduler code, checks, or project model defaults.
- Public `proof_context.py status` and `dispatch` both exit successfully. Their snapshots are `final-status.txt` and `final-dispatch.txt` beside this report.
- Every one of the nine newly added job IDs resolves through public `proof_context.py job`, exit 0. Captured contexts are in `final-new-job-contexts/`.
- The new one- and two-job packages have declared proof consumers. They need not each have seven jobs: the scheduler may fill across packages sharing a consumer.
- No identical runnable task text was found. This is a duplicate-text screen, not proof that all mathematical scopes are disjoint.

## Capacity

Current dispatch supplies **7 leads × 7 jobs**, with **zero unfilled workers** and one consumer per lead. Allocation is W16_INTEGRALITY 21, COVERING_R4_RESIDUAL 7, W16_SCOPE_ASSEMBLY 14, ROW8C_GEOM_CONSUMPTION 7.

Ready counts include W16_INTEGRALITY 47, W16_SCOPE_ASSEMBLY 21, COVERING_R4_RESIDUAL 11, and ROW8C_GEOM_CONSUMPTION 17. The new blocked UFC cluster/support and dynamics separation-budget capsules therefore do not impair 7×7 capacity. Their missing source adapters are named; no capacity-driven release is warranted. `runtime_observed=false`, `agents_launched=0`: these are proposals, not a claim that 49 workers are currently running.

## Exact issues for controller disposition

1. **Six review/freeze placeholder strings remain in covering YAML at the audit snapshot.** In `docs/queue/covering-global.yaml`, jobs `r4-residue/{e3-f2-source,missing-prime-split,r4-terminal}` use `review` and `freeze` values beginning `pending for the imported continuation...` (observed lines 119–120, 147–148, 189–190). Those are prose, not artifact paths. Root already announced this repair. Preserve actual historical receipts in explicit historical fields and put pending-review status in prose/status metadata; use existing current candidate freezes and scoped review paths where applicable. No change was made by this audit.

2. **Two concrete covering continuation handoffs overlap.** `central-gate/one-orbit` says to review and then prove actual R7 retained-set invariance; `global-source-action/source-polynomial-marking` owns that producer through affine pole cancellation. Likewise `central-gate/central-divisibility` says to review and then prove the framed valuation condition; `global-source-action/framed-finite-defect-law` owns its new finite-place producer. These are not duplicate theorem statements, but both pairs can claim the same next discovery. Make the older capsules review/consumer owners and the new capsules producer owners, with an explicit handoff. Do not allocate two leads to independently solve the same implication.

3. **Pre-existing W16 locator defect, adjacent work.** `docs/queue/w16.yaml` field `strict-membership.one_bottom_zero_review_freeze` points to
`research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/one-bottom-zero-full-array-20260925/review-independent-luna-low/freeze.json`.
That file is absent, and the same reference already existed in `ae342cd1`. Its directory contains `provenance.json` and `review.md`; verify that receipt's intended role before correcting the field. This was not introduced by the recent integration.

The two `review: pending` values in the graph are existing explicit pending-review metadata, not new missing review artifacts from this change. The two graph file references absent from the live checkout both resolve at the canonical archive `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`: B0's `52-luna-review-adjunction-sign-strata.md` and the historical `12-coverage-refresh-20260923e.md`. Do not restore or relabel them merely because they are archived.

## Source scope and promotion

`JC2_RESOLUTION`, `INVERSE_THEOREM`, `EXACT_COUNTEREXAMPLE`, `W16_INTEGRALITY`, and `W16_SCOPE_ASSEMBLY` remain OPEN. Relative to the incoming commit, the newly certified nodes are the three Poisson exclusions: boundary-linear, bottom-nonresonant, and affine-positive-profile. Their independent Luna receipts are named, and their graph boundaries explicitly limit them to the stated native/decoded families; they do not claim arbitrary plane-mate or JC2 closure.

The new source-action, framed-defect, joint-graph, and literature tasks explicitly retain the unchanged polynomial source and state their missing adapters or hostile controls. I found no new metadata promotion from a rational control, formal prefix, or numerical result to a whole-source theorem. This is a scope/receipt audit, not a fresh correctness audit of those mathematical proofs.

**Disposition:** tooling and capacity remain operational. Resolve the announced covering path placeholders and clarify the two ownership handoffs; treat the old W16 receipt locator as a separately identified adjacent fix. No need to loosen the source gates or change the persistent 7×7 policy.

## Controller disposition after audit

All three findings were repaired in c0bfd8eb: imported R4 receipts use exact existing paths, the two new producers have separate ownership from their review/consumer packets, and the pre-existing W16 review locator names provenance.json. The final Euler capsules also resolve through the public reader. Persistent instructions, scripts, tests and model defaults remain unchanged.
