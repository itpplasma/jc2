# JC2 research instructions

`docs/target.md` is immutable: unrestricted JC2, by four polynomial inverse
identities or an exact verified counterexample. Finishing historical lanes is
not the target.

## Read only the needed context

`docs/proof-graph.yaml` owns mathematical claims, evidence and candidate route
logic. `docs/lane-queue.yaml` owns executable research capsules, not another proof
graph. `PLAN.md` front matter alone owns lane order and capacity. Never duplicate
these records. Use `python3 scripts/proof_context.py --summary`; dispatch with
`--dispatch`, inspect a capsule with `--job ID`, and obtain mathematical context
with `--node ID --deps 1 --list-files`. `--map` is candidate AND/OR logic;
`--tree` is evidence context; `--impact ID` is relevance, not sufficiency.

The graph pins its Git archive. Use `--history --search WORDS`, `--history-log
REGEX`, and `--read PATH --ref FULL_SHA` for old evidence. Do not restore history
snapshots, generated views, transcripts or duplicate registries into HEAD.

## Lane-concentrated Luna execution

Always strive to keep **7 Luna leads, each with 7 Luna subagents**, doing useful,
nonduplicative work: 49 child jobs, plus the leads, subject to the actual shared
harness limits. All theorem work, local invention, repairs and reviews use Luna;
leads own synthesis. Never invent running agents or capacity. At every handoff,
refill vacant slots from the primary lane before borrowing from the next lane.
Preserve running frozen packets; move only idle slots. Execution details and
soft/hard transitions are in `docs/agent/queue-lifecycle.md`.

Each registered lane carries at least 7 lead packages with 7 concrete child
jobs each. Leads may sharpen/split a surviving capsule locally without a broad
strategy restart. A child is a source-specific theorem/probe, not a generic role
label. No duplicate attacks unless explicitly independent verification.
Astra performs broad replenishment only on explicit request or portfolio-wide
exhaustion; an individual failure is not an Astra trigger. Follow
`docs/agent/queue-replenishment.md` for that pass.

## Mathematical and review discipline

Current exact proofs/reviews outrank summaries. Preserve the same source, both
outputs, every prime and marking. Candidate route/evidence edges, a passed test,
model agreement or a scoped lemma never close an unrestricted parent. Keep
unknown scope explicit. L0-L5 measures formulation specificity, not difficulty,
progress, equivalence or a reason by itself to pivot; use
`docs/agent/blocker-sharpness.md` at every narrowing or exhaustion decision.

Every capsule inherits exact evidence, controls and source boundaries, and names
its claim, consumer, first gap, falsifier, output and return condition. Recheck
current coverage before dispatch; never repeat a completed checkpoint. Decisive
mathematics needs a fresh independent Luna review outside the authoring lineage.
Use `docs/agent/review-and-evidence.md` and `mathematical-contract.md` as triggered.
Check `literature/` before external lookup; use primary sources and exact scopes.

## Git ownership and writes

Children and independent reviewers never commit or push; they return artifacts
to their lead. Each Luna lead may make small coherent commits and fast-forward
push directly to `main`, including proved, narrowed, blocked and scoped no-go
checkpoints, but only under its owned
`research/lane-depth/LANE/PACKAGE/**` subtree (or a grandfathered owned legacy
package). Refresh `main` immediately before commit/push. If it advanced,
reconcile onto the new head and retry; never force or merge stale shared history.

The controller alone edits shared authority: `PLAN.md`,
`docs/lane-queue.yaml`, `docs/queue/*.yaml`, `docs/proof-graph.yaml`,
`docs/agent/*`, AGENTS files, scripts/tests and other shared coordination
files. Leads report dispositions upward; a lead commit never promotes a parent
or changes lane allocation. The controller continuously consumes lead commits
and publishes reviewed state transitions.

Follow `docs/agent/repo-safety.md`. Preserve concurrent work and `CLAUDE.md`.
Never reset, clean, force-push, switch shared branches, stash others' work or
replace a stale subtree. Do not touch `faepop*`/`faepcr*` unless named by the
user; `faepmac1/2` are exempt.
