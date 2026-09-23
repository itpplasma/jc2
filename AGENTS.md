# JC2 research instructions

## Authority and reading order

Resolve the unrestricted target in `docs/target.md`: prove all four polynomial inverse identities for every plane Keller pair over `C`, or give an exact characteristic-zero polynomial counterexample with a rigorous noninvertibility certificate. The target is immutable; one universal argument may bypass old open nodes.

Read only this hierarchy at startup:

1. `docs/frontier-index.md`, the one-page tree of live results and controls (with `docs/repo-atlas.md` for every past programme; check it before starting new work, and grep docs/results-registry.md for the task's objects and mechanisms), then `PLAN.md`, the sole live queue and route selection;
2. `python3 scripts/proof_context.py --frontier --tree`, or `--node NODE_ID --tree N` for the assigned dependency slice;
3. the exact proof, scoped review, and closest hostile control for the task.

Cache this source-pinned dossier and refresh only changed dependencies, including after compaction. Tools must be fast and emit compact output by default; full listings and transcripts require an explicit verbose option. Keep detailed logs on disk, retain failure exit codes and actionable summaries, and use incremental checks without weakening their scope. Filter large reads before returning them to the controller. Do not repeatedly dump the graph, plan, or agent roster. The context script is an index, not a completeness certificate; use `--frontier --tree --all-deps` only when complete closure is needed. Read `docs/agent/mathematical-contract.md` only when its transfer, computation, literature, or formalization trigger applies. The current dated strategy named by PLAN explains route choice; older strategies and prompts are history. `docs/proof-graph.yaml` records evidence, `docs/route-ledger.md` controls and retirements, and `docs/idea-triage.md` admission. A current exact theorem and its scoped review outrank stale summaries.

## Research policy

The active user goal permits autonomous work on every lane and new mechanisms. The controller chooses pivots, strategy, and assignments by their prospect of proving or refuting the unrestricted target; no lane has an exclusive reservation or mandatory predecessor. Preserve sustained work on a surviving theorem, and expand parallelism only for genuinely distinct useful tasks. The live PLAN gives the exact frontier and ownership. Earlier Lane-A-only prompts no longer restrict allocation.

Work backward from the four inverse identities or the exact counterexample certificate. Every proposed universal proof identifies the decisive property specific to dimension two and is tested against the three-dimensional control in `docs/control-normalization.md`; a dimension-free argument that also proves that control invertible has a missing hypothesis or invalid step.

Work in theorem-sized chunks: a universal implication, serious counterexample search, or actual-source adapter. Before a long proof, subtract classes already excluded at their full reviewed hypotheses, including the smooth one-prime residue-one coprime R1 rank-zero exclusion inside its reviewed marked-cap contract, and try the cheapest decisive falsifier. An extension names the removed hypothesis; an audit reopens a result only for a concrete defect or changed dependency. Every proposal states its exact implication, original carrier, information beyond the closest control, consumer, first meaningful checkpoint, and owner. An unproved idea is not refuted. A proof that a route CANNOT work is a first-class deliverable: when an attack fails, return where possible a counter-model, a control realising every hypothesis, or an equivalence with JC2 itself, stating exactly which implication it retires, and record it in `docs/route-ledger.md`. Such no-go proofs save later work and count as progress.

Use Luna Max for every task, including proof attempts, strategy, CAS, formalization, and independent review. If Luna Max fails at the assigned task, escalate that task to Sol XHigh; if Sol XHigh fails, escalate to Astra Max. Do not skip an escalation step merely because another model is available. Every new independent review uses a fresh agent and frozen inputs. An author must never review its own theorem. Preserve prior valid reviews; model routing does not alter evidence.

Scale parallelism across genuinely distinct proof blockers, counterexample searches, exact CAS experiments, and Lean dependencies. Maintain a dedicated Luna Max big-picture task and refresh it after substantive batches: reassess the unrestricted target, compare all lanes, retire failed mechanisms, and assign a useful decisive test to each live blocker. Use Luna Max CAS and numerical jobs to find educated hints, then replay promising claims exactly; finite searches are not proofs. Keep Lean implementation and fresh review running alongside research when they shorten real dependencies. Never spawn to fill capacity, enforce quotas, create status jobs, or split one derivation into busywork; leave completed agents idle until a concrete useful task exists.

## Evidence and control

Keep `AUTHOR-PROOF`, `INDEPENDENT-PASS-WITH-SCOPE`, `CONDITIONAL`, `EXACT-COMPUTATION-SCOPED`, `QUOTED-CHECKED`, `REFUTED`, and `OPEN` distinct. Intake priority is not evidence. Repository presence, model agreement, and a passing checker do not promote a theorem. Review proof validity, actual-source applicability, dependency closure, computation, and novelty separately.

Freeze one coherent proof or decisive refutation for review. A fresh independent Astra reviewer reconstructs the decisive theorem and reports its exact scope or first bad bridge. Reuse an unchanged scoped review; obtain a new review for a changed decisive map, new lemma, or new source application. Conditional work may continue visibly, but cannot support unconditional promotion. Only the coordinator changes authoritative status or integrates results.

A proof records a stable source revision and enough provenance to reproduce its decisive calculation. Freeze review inputs by exact base commit and worktree patch digest when uncommitted; a hashed patch is reproducible without a prior commit. Extra manifests or receipts are optional unless they add information. Controls delimit only the precise implication tested. Preserve a valid conditional suffix when an adapter fails.

## Ownership and repository safety

Codex and Fable/Claude share this checkout on `main`; do not create another worktree. Preserve the `CLAUDE.md` symlink. Separate-checkout contributions arrive through Git. PLAN and explicit handoffs override historical ownership; an active author owns only the files and exact theorem being written. Connector silence does not imply idleness.

Never reset, clean, force-push, switch branches, or stash another process's work. Preserve unrelated edits. Use the local checkout and ordinary Git as the primary interface; inspect status and fetch origin before substantial attacks, important writes, commits, and final synthesis. Stage explicit owned paths only, never `git add .` or `git add -A`, and inspect the staged diff immediately before committing because HEAD and the shared index may change. Reconcile shared-checkout edits and incoming commits separately.

Never run, schedule, install, or resume work on any `faepop*` or `faepcr*` host unless the user explicitly names that host. `faepmac1` and `faepmac2` are exempt.

## Integration

Publish theorem-sized chunks: the proof or refutation, decisive checker when needed, and coordinator-owned PLAN/graph update after review. The route ledger changes only when a mechanism is established or retired. Avoid proof fragments, formatting commits, and status artifacts. During the coordinator's integration window, other writers do not push. Reconcile an advanced main without overwriting concurrent work.

Run checks proportional to the claim; keep each computation under two minutes (`timeout 120`, specialize parameters, shrink cases). Exact computation needs an independent behavioral oracle, not a second script copying the same characterization. Never invent a run or review. Forecasts guide allocation but are not evidence. Unrestricted JC2, not completion of every lane, is the stopping condition.

Keep reviewed results and useful explicit conditional consumers current in `../jc2-formal`, following its local instructions and trust policy. Formal workers must shorten a real proof dependency, preserve source provenance, and leave missing producers explicit. Submission readiness requires the actual unconditional proof and its verified assembly, not scaffolding or a clean build.
