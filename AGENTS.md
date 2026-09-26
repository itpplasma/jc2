# JC2 research instructions

`docs/target.md` is immutable. `docs/proof-graph.yaml` owns mathematical
status and AND/OR logic; `docs/lane-queue.yaml` owns work capsules and the one
manual scheduling input, `leverage_prior`; `PLAN.md` owns only fixed 7x7
capacity. The historical route ledger is in the immutable archive named by
`docs/proof-graph.yaml` `metadata.archive`; read it with
`git show <archive-commit>:docs/route-ledger.md`.

Workers use only:

- `python3 scripts/proof_context.py status`
- `python3 scripts/proof_context.py dispatch [--runtime PATH]`
- `python3 scripts/proof_context.py job JOB_ID`

There is no primary lane, lane order, per-lane quota, hand probability, rank or
job score. At strategy review or replenishment the controller may update the
single 0-5 leverage prior for each proof consumer. Between those reviews,
allocation is automatic.

Each Luna lead owns exactly one proof consumer and manages seven workers. The
scheduler anchors them in one package when possible and may fill from another
package only when it has the same consumer and universal target. A lead never
mixes consumers or W16 targets.

W16 dispatch is gated by `docs/agent/rules.md#w16-globality-gate`.
`status` exposes U1/U2/U3 from the live queue, not a second proof-status registry.
Uncontracted profile jobs remain a readable lemma library, not fresh assignments.
Preserve frozen running packets; do not refill them with more profile cases.

Before assigning work and integrating results, leads must read
`docs/agent/rules.md#lead-synthesis` and apply its guidance within their
dispatched consumer. Pass only the relevant hint to each worker.

Return one exact proof, scoped no-go, genuine narrowing, or precise block.
Decisive mathematics requires fresh independent Luna review before controller
promotion. Repeating a completed mechanism is not progress. Detailed rules are
in `docs/agent/rules.md`; source-transfer safeguards are in
`docs/agent/mathematical-contract.md`.

Children/reviewers never push. Leads may fast-forward push only their assigned
`research/jobs/LANE/PACKAGE/**` subtree. The controller alone edits shared
state/rules/scripts. Refresh `main` before every push; never force, reset,
clean, stash others' work or overwrite stale history. See
`docs/agent/repo-safety.md`.
