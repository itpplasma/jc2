# Frontier-model queue replenishment protocol

This file defines the exact meaning of the command:

> **replenish the queue**

A root/frontier strategy model that receives that command acts immediately.
Do not ask what to read, which lane to inspect, whether to brainstorm, or
whether the current queue is "thin enough". The explicit command itself
authorizes one complete replenishment round and the owned commit/push.

The goal is **not** to manufacture more tasks. It is to refresh the research
portfolio from the full state of knowledge, search much more broadly than the
incumbent tactic, invent representation-changing ideas, and retain only
theorem-sized attacks that add information beyond the closest reviewed
controls. Use `docs/agent/blocker-sharpness.md` to detect L4/L5 roots and
representation/equivalence walls; prefer mechanisms that genuinely reduce or
merge those roots over further task decomposition.

## 1. Reconstruct the live residual first

Fetch `origin/main` and record its SHA. Read compactly, in this order:

1. `docs/frontier-index.md`;
2. the first screen and active-package table of `PLAN.md`;
3. the current strategy file named by PLAN;
4. `docs/idea-triage.md`;
5. `python3 scripts/proof_context.py --frontier --tree`;
6. the exact proof/review/control slice for every live root package;
7. targeted entries in `docs/results-registry.md` and
   `docs/route-ledger.md`;
8. `docs/repo-atlas.md` plus targeted Git history for the live mechanisms;
9. `docs/literature.md`, `docs/literature-statements.yaml`, and the
   canonical files under `literature/`.

Do not dump the full proof graph, old long PLAN, or whole repository into
every subtask. Build one compact **residual dossier**. For each root package,
record:

- the exact source class, target implication, and consumer;
- the strongest reviewed positive inputs;
- the first unsupported bridge;
- the closest hostile/full-premise control;
- retired approaches and their exact reopening conditions;
- what new information would actually close, merge, or bypass this root.

Also list reserve packages and state which prerequisites are satisfied now.

## 2. Fan out aggressively with Luna subagents

A frontier replenishment round is explicitly allowed to use **as many parallel
Luna subagents as are useful, up to the shared concurrency cap**. Keep useful
slots occupied and refill them as subtasks finish; do not wait serially when
independent checks can run in parallel. The frontier model remains the sole
synthesis/queue owner.

Good parallel lanes include:

- one history archaeologist per major live blocker;
- one primary-literature scout per relevant mathematical area;
- one adjacent/exotic-field scout looking outside standard JC techniques;
- independent original-idea generators given the same residual but different
  constraints;
- CAS/exact-computation probes for named candidate identities or falsifiers;
- hostile-control and counterexample designers;
- theorem-applicability auditors for promising literature statements;
- one cross-blocker synthesizer explicitly seeking a single mechanism that
  attacks two or more roots;
- one Stafford-style unblock analyst looking for representation changes,
  preservation invariants, or source-changing analogues rather than theorem
  transfer.

Each subagent gets a compact, source-pinned task and must return a short
evidence packet: claim/idea, inputs, computation or citation if any, closest
control, cheap falsifier, first gap, and why the idea is genuinely different.
Subagents may themselves delegate genuinely independent work within the shared
cap. They do **not** edit PLAN/triage/status or declare an idea admitted.

## 3. Search the repository history deeply

Do not search only the latest lane. Search commits, archived plans and
strategies, old proof-graph nodes, research packets, failed reviews, controls,
parked lanes, and adjacent project histories.

Specifically look for:

- mechanisms that almost worked before a missing hypothesis was understood;
- old lemmas whose missing hypothesis is now supplied by a newer theorem;
- controls that reveal the right invariant by showing why the old one failed;
- retired routes whose recorded reopening condition is now satisfied;
- previously separate lanes that can now be coupled on one source;
- successful **unblock patterns** in Stafford38, Global Stafford,
  Symplectic Stafford, and other relevant repositories when they suggest a
  transferable method or representation change.

Never revive a retired route merely because it sounds attractive. Name the
new information that satisfies its reopening condition.

## 4. Search the literature broadly and outside the obvious niche

Start with the canonical local PDFs and imported theorem statements, then
search primary literature broadly when tools permit it. Do not limit the
search to papers explicitly about the Jacobian conjecture.

Depending on the residual, inspect neighboring areas such as:

- polynomial and nonproper maps;
- dicritical divisors and compactifications of pencils;
- divisorial valuations and valuation trees;
- polar and derivative curves;
- surface/curve singularities and equisingularity;
- logarithmic and open-surface geometry;
- intersection theory and adjunction;
- braid groups, mapping class groups, link/complement groups and monodromy;
- foliations and first integrals;
- Newton, toric and tropical geometry;
- étale topology and covering-space rigidity;
- deformation, specialization and rigidity theorems;
- commutative/algebraic techniques that encode several components at once.

For every imported idea, record the exact theorem, hypotheses, primary source,
and the missing adapter to the actual Keller source. A citation without an
applicability map is not a queue item. Check `literature/` before downloading
duplicates.

## 5. Invent new mechanisms; do not only retrieve old ones

The frontier model is expected to innovate. Generate a broad raw pool
(normally 20+ ideas before filtering when the problem warrants it), with
genuinely different representations and failure modes. Include unconventional
and exotic ideas when mathematically coherent.

Deliberately try representation changes such as:

- change the object being transported, normalized, or patched rather than
  repairing the incumbent object;
- replace a large/global generator family by a smaller protected family plus
  a preservation invariant;
- couple both outputs, all missing primes, or several target components on one
  common source rather than treating them independently;
- replace scalar budgets by intersection, divisor, valuation, monodromy,
  deformation, or rigidity data;
- reverse an implication, dualize, pass to an adjoint object, or classify the
  equality/failure case;
- turn a failed bridge into a theorem characterizing the only possible
  failure geometry, then attack that geometry directly;
- search for source-changing or representation-changing analogues of the
  successful Stafford unblocks;
- use degeneration/specialization only with an exact preservation theorem;
- seek a finite obstruction/certificate to an otherwise infinite family;
- look for a single theorem that consumes two or more current root blockers.

Original ideas are welcome even when no literature precedent is known, but
they must still be stated precisely enough to falsify.

## 6. Adversarially filter the raw pool

Before admitting an idea, test it against:

- the exact source hypotheses;
- the closest hostile control;
- the three-dimensional normalization control where relevant;
- every retired implication with similar shape;
- known pseudo-plane/open-surface controls for topology/surface proposals;
- simple automorphism/rational controls for valuation or degree claims;
- the source-admission screen and full component/prime bookkeeping.

Reject or park an idea if it merely:

- renames an existing blocker;
- assumes the adapter it is supposed to produce;
- attacks a source class already excluded;
- reproduces a retired route without its reopening condition;
- uses finite agreement as global polynomiality;
- proves a broad theorem with no named live consumer.

A decisive no-go is a useful replenishment result if it prevents a tempting
future waste of work.

## 7. Rank for root compression, not novelty theater

Rank surviving ideas primarily by:

1. ability to close or merge a live root blocker;
2. information gain beyond existing controls;
3. source preservation and applicability;
4. chance of yielding a decisive falsifier quickly;
5. dependency depth and implementation cost;
6. ability to attack multiple blockers at once;
7. originality / representation change.

Do not treat unsupported numerical success percentages as evidence. If used
internally for scheduling, label them explicitly as heuristic.

Prefer a smaller portfolio of orthogonal, falsifiable attacks over many
near-duplicates.

## 8. Convert winners into theorem packages

For every admitted package, write an admission card containing:

- exact implication and original source carrier;
- precise inputs and dependency slice;
- closest control and why the package adds new information;
- consumer and what root it would close/merge;
- first unsupported bridge;
- cheap decisive falsifier;
- first meaningful checkpoint;
- suggested Luna lead/subagent split;
- output path, reviewer boundary, and reopening condition.

Keep **3--5 runnable root packages** when mathematically justified. Keep a
reserve of roughly **5--10 orthogonal candidates** when useful, but never
manufacture filler. Merge overlapping packages. Pause or retire stale
packages only with an exact reason.

A replenishment may reprioritize the current queue; it is not limited to
appending new items.

## 9. Update the authoritative artifacts correctly

Create a dated replenishment record under a path such as

`research/coord-YYYYMMDD/queue-replenishment-<slug>/result.md`

containing the residual dossier, search coverage, raw idea pool, rejected
ideas with reasons, shortlisted packages, and final priority rationale.

Then update only what the evidence requires:

- `docs/idea-triage.md`: shortlist, reserve queue, admission cards;
- `PLAN.md`: only if the live active allocation changes;
- current strategy file: only for a genuine architecture/pivot change;
- `docs/frontier-index.md`: only if the live residual summary changes;
- `docs/route-ledger.md`: only for an established retirement/reopening;
- `docs/proof-graph.yaml`: only for actual proof/refutation evidence, **not**
  merely for ideas or priorities.

Strategy-model agreement is not theorem status.

## 10. Commit and push the replenishment

Before substantive writes and again before finalizing, fetch `origin/main`
and reconcile concurrent changes without reset, stash, clean, force-push, or
overwriting other work. Stage/commit only owned replenishment paths.

Use a concise commit message such as:

`Replenish JC2 theorem queue from frontier audit`

Push the fast-forward commit to `main`. If main advanced, refresh changed
dependencies and rebase the *content* of the replenishment onto the new state
without discarding concurrent work.

The final handoff should state:

- base and pushed SHA;
- active package count and reserve count before/after;
- which roots were reprioritized/merged/retired;
- the top new mechanisms and why they survived controls;
- which ideas were rejected as duplicates or invalid;
- what Luna leads should execute next.

## 11. Replenishment can conclude "do not change the queue"

The command requires a full search and synthesis, not artificial churn. If,
after broad history/literature/original-idea search and adversarial filtering,
the current queue is still better than every candidate, preserve it. Commit
the dated audit explaining why, refresh the reserve backlog if justified, and
say explicitly that no superior package passed admission.

That outcome is preferable to filling the queue with weak work.
