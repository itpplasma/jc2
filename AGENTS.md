# JC2 research instructions

## Authority and reading order

Resolve the unrestricted target in `docs/target.md`: prove all four polynomial inverse identities for every plane Keller pair over `C`, or give an exact characteristic-zero polynomial counterexample with a rigorous noninvertibility certificate. The target is immutable; one universal argument may bypass old open nodes.

Read only this hierarchy at startup:

1. `docs/frontier-index.md`, the compact live entrypoint (with `docs/repo-atlas.md` for past programmes; check it before starting new work, and grep docs/results-registry.md for the task's objects and mechanisms), then the first screen of `PLAN.md` and only the assigned task's section; the full plan is not a startup read;
2. `python3 scripts/proof_context.py --frontier --tree`, or `--node NODE_ID --tree N` for the assigned dependency slice;
3. the exact proof, scoped review, and closest hostile control for the task.

Cache this source-pinned dossier and refresh only changed dependencies, including after compaction. Tools must be fast and emit compact output by default; full listings and transcripts require an explicit verbose option. Keep detailed logs on disk, retain failure exit codes and actionable summaries, and use incremental checks without weakening their scope. Filter large reads before returning them to the controller. Do not repeatedly dump the graph, plan, or agent roster. The context script is an index, not a completeness certificate; use `--frontier --tree --all-deps` only when complete closure is needed. Read `docs/agent/mathematical-contract.md` only when its transfer, computation, literature, or formalization trigger applies. The current dated strategy named by PLAN explains route choice; older strategies and prompts are history. `docs/proof-graph.yaml` records evidence, `docs/route-ledger.md` controls and retirements, and `docs/idea-triage.md` admission. A current exact theorem and its scoped review outrank stale summaries.

Before a bounded computation or new literature import, check whether an
existing theorem already settles the literal carrier. Use `docs/literature.md`,
`docs/literature-statements.yaml`, and the canonical PDFs in `literature/`;
check that directory before downloading a paper or citing a research copy.
Keep research-local PDF copies when they freeze a packet's provenance.

## Research policy

The active user goal permits autonomous work on every lane and new mechanisms. The controller chooses pivots, strategy, and assignments by their prospect of proving or refuting the unrestricted target; no lane has an exclusive reservation or mandatory predecessor. Preserve sustained work on a surviving theorem, and expand parallelism only for genuinely distinct useful tasks. The live PLAN gives the exact frontier and ownership. Earlier Lane-A-only prompts no longer restrict allocation.

Work backward from the four inverse identities or the exact counterexample certificate. Every proposed universal proof identifies the decisive property specific to dimension two and is tested against the three-dimensional control in `docs/control-normalization.md`; a dimension-free argument that also proves that control invertible has a missing hypothesis or invalid step.

Work in theorem-sized chunks: a universal implication, serious counterexample search, or actual-source adapter. Before a long proof, subtract classes already excluded at their full reviewed hypotheses, including the smooth one-prime residue-one coprime R1 rank-zero exclusion inside its reviewed marked-cap contract, and try the cheapest decisive falsifier. An extension names the removed hypothesis; an audit reopens a result only for a concrete defect or changed dependency. Every proposal states its exact implication, original carrier, information beyond the closest control, consumer, first meaningful checkpoint, and owner. An unproved idea is not refuted. A proof that a route CANNOT work is a first-class deliverable: when an attack fails, return where possible a counter-model, a control realising every hypothesis, or an equivalence with JC2 itself, stating exactly which implication it retires, and record it in `docs/route-ledger.md`. Such no-go proofs save later work and count as progress.

The controller routes work, tracks the queue, and integrates reviewed results;
it does not substitute its own verdict for a fresh proof review. Use Luna Max
as the default model for mathematical execution, proof attempts, exact
experiments, and routine task planning. Assign each top-level Luna worker one
theorem-sized package, or a hard lemma-sized package when that lemma needs
several materially different ideas or tests. Each package names one exact
claim, source and dependency slice, closest control, first gap, falsifier,
checkpoint, and output path; avoid trivial fragments. The worker owns that
package's synthesis and may delegate genuinely independent lemma proofs,
literature checks, CAS probes, or adversarial tests to Luna subagents. Luna
subagents may delegate further when that creates real independent work; each
handoff names its claim, inputs, output, and parent. Keep every level within
the shared concurrency cap, do not spawn to fill slots, and do not turn one
derivation into busywork. Descendants return evidence to their parent; they do
not promote results or edit authoritative status.

There is one model escalation: Astra Max is available only at the root or
first-level task-lead layer, never to nested subagents. A nested worker reports
the exact blocker upward; its parent may ask the root to escalate. The root may
dispatch Astra Max after Luna Max has failed twice on the same substantive
task, including one targeted repair, or when evidence requires a real route
pivot and substantial strategy/plan/idea-ledger rewriting. Use Astra Max very
sparingly; it is not a routine retry rung. Do not escalate merely because time
passed, a bounded computation was negative, or another model is available.
There is no Sol xhigh rung.

Use a fresh Luna agent, separate from the author, for every independent
mathematical review; use Luna Max for substantive proof reconstruction. A
requested independent strategy round may use its explicitly named models
directly. Freeze inputs and keep author and reviewer distinct. Preserve prior
valid reviews; model routing does not alter evidence.

The controller owns steering, route pivots, reprioritization, the idea ledger,
authoritative status, integration, and promotion. After a substantive batch,
it compares all lanes against the unrestricted target and failure ledger;
when the admitted queue runs thin, it refills `docs/idea-triage.md` with
falsifiable theorem-sized packages and assigns distinct packages to Luna
leads. It may commission an independent big-picture pass when a real pivot or
substantial rewrite is due, subject to the Astra rule above. Do not maintain a
standing strategy job or refresh it after every batch. Scale parallel work
across genuinely different blockers, counterexample searches, exact
experiments, literature/source checks, and Lean dependencies. A parent worker
should delegate only subclaims that can proceed independently and return
reviewable evidence; the parent remains responsible for the complete package
and its handoff. Give descendants only the compact source-pinned context they
need; do not make them reread the full graph, history, or each other's
transcripts. Have workers return short evidence summaries with detailed logs
on disk. Replay promising computations exactly; finite searches are not
proofs. Keep formalization and fresh review alongside research only when they
shorten a real dependency. Never spawn status jobs or artificial work; leave
completed agents idle until a concrete task exists.

## Package lifecycle and queue control

A Luna lead walks **inside one assigned package**; the controller walks
**between packages**. A lead must not silently choose a new research direction
after its package finishes. Every frozen package returns exactly one
disposition:

1. **PROVED** — the stated checkpoint is established at its exact scope.
2. **REFUTED / NO-GO** — the exact proposed implication or consumer is
   retired; preserve every valid conditional suffix and record the reopening
   condition.
3. **NARROWED** — the package is still live, but the first unsupported bridge
   has become strictly more precise. Rewrite the same package around that
   residual instead of spawning a near-duplicate.
4. **BLOCKED** — no theorem/no-go was obtained. Return the materially
   different approaches tried, the targeted repair if one was attempted, the
   closest controls, and the exact information still missing.

After independent review, the controller performs the queue transition.
PROVED results are consumed by every affected live package and close a
package when its checkpoint is discharged. REFUTED results retire only their
exact inference. NARROWED results replace the old checkpoint in place.
BLOCKED results get one targeted repair and, after two materially different
failed attempts including that repair, become eligible for frontier-model
escalation.

Keep **3--5 genuinely runnable root packages** when the mathematics supports
them. Promote a reserve package only when its printed prerequisite exists.
A queue refill is due when any of the following holds:

- fewer than 3 root packages are genuinely runnable;
- fewer than 2 reserve packages have satisfied prerequisites;
- at least 2 live packages have reached the frontier-escalation condition;
- a full substantive batch (at least one reviewed outcome from every live
  package) leaves the root blocker set mathematically unchanged; or
- the user or root controller explicitly says **"replenish the queue"**.

The explicit command overrides the thresholds and requires no clarification.
It invokes the canonical protocol in
`docs/agent/queue-replenishment.md`. A frontier strategy model receiving that
command must execute the protocol immediately, update the queue artifacts, and
commit/push its owned replenishment changes.

During a replenishment round the frontier model may use **as many parallel
Luna subagents as are genuinely useful, up to the shared concurrency cap**,
and may refill freed slots as subtasks finish. Appropriate parallel tasks
include repo-history archaeology, primary-literature searches, adjacent-field
surveys, independent idea generation, CAS probes, exact counterexample
checks, hostile-control construction, and feasibility/adversarial reviews.
The frontier model owns synthesis, deduplication, ranking, and the final queue;
subagents return evidence and proposals and never promote status or edit the
authoritative queue independently. Do not spawn agents merely to fill slots.

Routine Luna theorem leads do not run a broad refill on their own; they report
the trigger condition upward.

## Evidence and control

Keep `AUTHOR-PROOF`, `INDEPENDENT-PASS-WITH-SCOPE`, `CONDITIONAL`, `EXACT-COMPUTATION-SCOPED`, `QUOTED-CHECKED`, `REFUTED`, and `OPEN` distinct. Intake priority is not evidence. Repository presence, model agreement, and a passing checker do not promote a theorem. Review proof validity, actual-source applicability, dependency closure, computation, and novelty separately.

Freeze one coherent proof or decisive refutation for review. A fresh
independent Luna reviewer reconstructs the decisive theorem and reports its
exact scope or first bad bridge. Escalate a disputed or failed review by the
specific defect rule above. Reuse an unchanged scoped review; obtain a new
review for a changed decisive map, new lemma, or new source application.
Conditional work may continue visibly, but cannot support unconditional
promotion. Only the controller changes authoritative status or integrates
results.

A proof records a stable source revision and enough provenance to reproduce its decisive calculation. Freeze review inputs by exact base commit and worktree patch digest when uncommitted; a hashed patch is reproducible without a prior commit. Extra manifests or receipts are optional unless they add information. Controls delimit only the precise implication tested. Preserve a valid conditional suffix when an adapter fails.

## Ownership and repository safety

Codex and Fable/Claude share this checkout on `main`; do not create another worktree. Preserve the `CLAUDE.md` symlink. Separate-checkout contributions arrive through Git. PLAN and explicit handoffs override historical ownership; an active author owns only the files and exact theorem being written. Connector silence does not imply idleness.

Never reset, clean, force-push, switch branches, or stash another process's work. Preserve unrelated edits. Use the local checkout and ordinary Git as the primary interface; inspect status and fetch origin before substantial attacks, important writes, commits, and final synthesis. Stage explicit owned paths only, never `git add .` or `git add -A`, and inspect the staged diff immediately before committing because HEAD and the shared index may change. Reconcile shared-checkout edits and incoming commits separately.

Never run, schedule, install, or resume work on any `faepop*` or `faepcr*` host unless the user explicitly names that host. `faepmac1` and `faepmac2` are exempt.

## Integration

Publish theorem-sized chunks: the proof or refutation, decisive checker when needed, and coordinator-owned PLAN/graph update after review. The route ledger changes only when a mechanism is established or retired. Avoid proof fragments, formatting commits, and status artifacts. During the coordinator's integration window, other writers do not push. Reconcile an advanced main without overwriting concurrent work.

Run checks proportional to the claim; keep each computation under two minutes (`timeout 120`, specialize parameters, shrink cases). Exact computation needs an independent behavioral oracle, not a second script copying the same characterization. Never invent a run or review. Forecasts guide allocation but are not evidence. Unrestricted JC2, not completion of every lane, is the stopping condition.

Keep reviewed results and useful explicit conditional consumers current in `../jc2-formal`, following its local instructions and trust policy. Formal workers must shorten a real proof dependency, preserve source provenance, and leave missing producers explicit. Submission readiness requires the actual unconditional proof and its verified assembly, not scaffolding or a clean build.
