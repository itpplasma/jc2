# JC2 research instructions

> **MOVING-COVER TRANSPORT 2026-10-04.** The height/action pivot has been executed; read `docs/height-action-ideas-20261004.md` and the `moving-cover-transport/` packet. All polynomial drift repairs in a specified monic frame are classified, not assumed to exist. The auxiliary polar curve is not the original Keller boundary. Preserve prior results and pending reviews; no new degree census or undefined sign job.

> **BOUNDARY-HEIGHT / RESIDUE PIVOT 2026-10-04.** Read `docs/boundary-heights-residue-20261004.md` before further discovery. The requested pivot was executed through a corrected height calculation and an explicit residue countercontrol, including the actual P dQ action distinction. Do not start fresh deformation/inverse-degree or residue-only discovery jobs from the older favorite. Preserve running/frozen work. These are author results, not accepted terminal gates; the canonical graph and existing review acceptances are unchanged.

> **CURRENT RESET 2026-10-04.** Read `docs/research-reset-20261004.md` and the primary-source `docs/breakthrough-methods-20261004.md`. No finite check or author packet accepts a theorem gate.

Current synthesis: read `research/jobs/B0/failure-synthesis-20261003/result.md`
before reopening boundary-sign, surface-only, generic-connection or affine-selector work.
Its scope audit and comparison gates do not prove the missing global theorem.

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

The current root/controller in this session owns strategy review, autonomous
queue replenishment, and escalated mathematical tasks. Leads send exhausted
mechanisms, strategic blocks, and underfill directly to this controller; the
controller investigates the first gap and admits the next concrete obligations.
Do not appoint an Astra strategist or route escalations to Astra. See
`docs/agent/rules.md#controller-strategy-and-escalation`.

When the same terminal bridge survives two substantive mechanisms, including one
real repair, the controller MUST run
`docs/agent/rules.md#paradigm-shift-protocol` before admitting another
same-family theorem job. Controls should isolate the minimal whole-source
property absent from the surviving control model; a representation change is
admitted only when it proposes a concrete edge to `GLOBAL_CLOSING_LEMMA`.

Each Sol lead owns exactly one proof consumer and manages seven workers. The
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
Decisive mathematics requires fresh independent Sol review before controller
promotion. Repeating a completed mechanism is not progress. Detailed rules are
in `docs/agent/rules.md`; source-transfer safeguards are in
`docs/agent/mathematical-contract.md`.

Children/reviewers never push. Leads may fast-forward push only their assigned
`research/jobs/LANE/PACKAGE/**` subtree. The controller alone edits shared
state/rules/scripts. Refresh `main` before every push; never force, reset,
clean, stash others' work or overwrite stale history. See
`docs/agent/repo-safety.md`.

## Cluster resources and stopped campaigns

Never submit memory-heavy single-CPU jobs on acluster or scluster. Every
Slurm job, array task, merge and child solver must have explicit positive
memory and CPU reservations before submission. Reserve at least one CPU
per 8 GiB; a job expected to use about 50 GiB needs at least 8 CPUs and
64 GiB, including headroom. Bound concurrency by the total reserved memory
and CPUs, not the number of tasks alone.

These clusters use CR_CORE and do not reliably enforce memory reservations.
An explicit --mem request is insufficient: enforce a hard per-process memory
limit and an aggregate process-tree memory watchdog, with a working budget
at most 90% of the reservation. Use the existing hpc-algebra resource guard;
fail closed if the limits are missing or cannot be enforced. An OOM or
resource stop is an incomplete computation, never an emptiness verdict.
See research/coord-20260922/hpc-algebra/RESOURCE_INCIDENT_20261001.md.

The existing A/B/C campaigns on acluster and scluster are stopped. Collect
and preserve their existing results and checkpoints only. Do not restart,
resume, requeue, resubmit or create dependent jobs unless Chris explicitly
changes this instruction. Collection must not launch solvers or merge/resume
scripts. Read metadata and logs with bounded memory; do not deserialize huge
checkpoints on login nodes or copy them into Git.
