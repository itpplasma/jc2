# JC2 research instructions

## Mission and authority

Resolve unrestricted JC2 over C: for every polynomial Keller pair construct A,B with A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V; alternatively give exact characteristic-zero polynomial P,Q with constant nonzero Jacobian and a rigorous noninvertibility certificate. `docs/target.md` is immutable. A reduction, a special family, a formal inverse, or a collection of reviewed lemmas is not completion.

`PLAN.md` is the sole live strategy/task queue. `docs/proof-graph.yaml` records mathematical evidence and dependencies; `docs/route-ledger.md` records controls and retired implications. `docs/unorthodox-ideas.md` is a proposal pool, not a second schedule. Literature, applicability and novelty live in `docs/literature.md`, `docs/literature-statements.yaml` and `docs/state-of-art-and-novelty.md`. Preserve the weaker claim when records disagree and reconcile the exact scope. This file governs roles; historical model assignments are not live instructions.

## Task routing

Git-only operations stay focused; research reads the current PLAN and workflow, then queries `scripts/proof_context.py` for the selected frontier and dependencies.

## Start from the actual frontier

For research, resolve current main, read PLAN and `docs/agent/research-workflow.md`, then the selected source notes, relevant controls and dependency reviews. Check the existing owner and frozen artifact before assigning work. Cache a source-pinned dossier; on refresh inspect changed dependencies rather than rereading the entire repository. Git-only and focused edits stay focused.

Use `scripts/proof_context.py --node <id> --deps 1` or the appropriate frontier query as an aid, not a completeness certificate. Check that the intended nodes and dependencies were actually returned. An omitted/unknown dependency is unresolved, not automatically green. Follow PLAN's explicit file pointers when graph indexing lags. Never treat directory presence, a title, a PASS label, or a historical chat as a proof.

## Research objective and freedom

Prefer a new source-forcing implication, a larger rigorously covered class, an exact new control of a live mechanism, or a genuine candidate. An equivalent criterion can be valuable, but do not repeatedly repackage a red theorem instead of attacking its missing implication. State what changed and where it is consumed.

Keep unrestricted mathematical invention and exact counterexample construction alive alongside the current routes. Unexpected mechanisms and different fields are welcome. A failed ansatz is not evidence that counterexamples are impossible; a short dependency path is not a difficulty estimate. Do not raise success forecasts automatically with commit count, reviews, or excluded families.

Each task names the literal source and revision, quantified conclusion, established versus conditional inputs, first open implication, decisive controls, output and consumer. After initial falsification, give a promising mechanism sustained depth. Reopen a retired method only with a materially changed hypothesis, a repaired source adapter, or a new independent invariant—not new terminology.

## Shared-checkout ownership

Effective 21 September 2026, by the user's explicit instruction. Codex and
Fable/Claude work directly in this same `jc2` checkout on `main`. Do not
create or use another Git worktree for this task. `CLAUDE.md` is a symlink
to this file; preserve it. These live assignments supersede older model-role
and machine-role instructions in historical workflow notes.

The independent T1/T2/T3 agent uses a different checkout of the same remote
repository. Its writes arrive through Git, unlike Fable's immediately visible
shared-checkout edits. Fetch and inspect both sources of change at integration.

The objective is ONE complete, correct proof of unrestricted JC2, with
independent review. Completing every backup route is not required. The
current primary route is source-labelled Euler/support exclusion; end
topology is a fallback. A' and P are complementary conjectural hypotheses
of one proposed geometric reduction, not two alternative complete proofs.

| Owner | Mathematical responsibility | Primary files |
| --- | --- | --- |
| Codex coordinator | Compose and review source-to-contradiction proofs; ordinary graph-dual exclusion; direct reducible Euler theorem; mixed-braid/product adapters; first graph-dual degeneration repair | `research/frontier-global-20260920/C/` |
| Fable/Claude | Discover and sharpen the remaining geometry: maximal-cusp `X_b` spaces, a correctly scoped replacement for A', nonprimitive infinity, singular strata; produce exact examples and marked presentations that test or feed the product adapters | `research/unblock-round-20260920/torsion/` and its `sage/` directory |
| Independent T1/T2/T3 lane | Develop source-faithful end-topology obstructions without assigning unknown filling slopes; keep author results conditional until fresh review | `research/frontier-parallel-20260921/T123/` |
| Fresh Luna Max reviewers, coordinated by Codex | Independently reconstruct frozen candidates and their source applicability; return evidence and exact repairs | Scratch reports until coordinator integration |
| Codex coordinator | Own authoritative PLAN/graph status, dependency reconciliation and promotion after review | `PLAN.md`, `docs/proof-graph.yaml`, route/provenance registries |

Current division within the primary route:

- The squarefree ordinary graph-dual family is closed at reviewed scope by
  C/84--85; do not spend new work re-proving its marked B_n or peripheral
  adapters. Codex now owns the reducible mixed-braid/source-factorization
  problem exposed by C/98--99. The conditional product-Euler theorem C/87--95
  remains available only when an actual source factorization supplies its
  hypotheses; the marked vertical-product assertion itself is refuted.
- Codex owns the first E6 graph-dual degeneration's remaining geometric
  adapter. C/97 already reviews the punctured-support/Euler consumer and
  C/100--101 review the degree-five exported B5 presentation. The live gaps
  are source/ZVK/root-map applicability, peripheral transport/centralizer
  extraction, and propagation beyond the seed. Fable owns the broader
  singular-stratum geometry and the `X_b` mechanism through torsion/26.
- The independent T1/T2/T3 fallback may develop source-end obstructions in
  `research/frontier-parallel-20260921/T123/`. T123/01--02 are author
  packets pending fresh Luna review; they strengthen T3 and compute lifted
  Seifert invariants but do not replace the primary Euler/support route or
  certify JC2.
- Do not promote a conjecture from a finite table or a group fingerprint.
  Degenerate graph duals need not have group B_n, and arbitrary retained
  fillings/source conditions do not automatically descend to block actions.

Both controllers may commit and push coherent evidence in their owned files.
Codex may also commit meaningful Fable edits, as the user authorized, after
checking that the exact files form a complete checkpoint and are not being
written by a live computation. Preserve authorship/provenance; this permission
does not make an author packet independently reviewed. Fable supplies proposed
status changes with evidence; Codex performs authoritative promotion.

Before assigning work, inspect current HEAD, `git status`, recent commits and
the relevant other owner's notes. Fetch before integration. Use fast-forward
updates when possible; never reset, clean, switch branches, force-push, or
stash another process's work. Shared HEAD and the index can change between
commands: stage explicit owned paths and inspect the staged diff immediately
before committing. If another process has staged unrelated work, coordinate
instead of committing it accidentally. Do not use `git add .` or `git add -A`.

Before every push, reconcile `docs/proof-graph.yaml` and `PLAN.md` with the
exact mathematical changes being pushed and the latest fetched contributions.
Keep scopes and open dependencies explicit; do not push theorem changes first
and defer their proof-map correction to a later checkpoint.

Use parallel Sol-low workers for bounded proof development and escalate hard
mathematical gaps to Astra Max when useful. Astra is an author, not its own
referee. Every substantive proof or repair receives fresh Luna Max review of
the exact source revision or patch digest. Workers return scratch evidence;
they do not self-promote or edit authoritative state. Do not launch duplicate
workers merely to fill slots. Each response/tool output is limited to about
300 lines / 8k tokens; write long packets incrementally.

The local/free-model discovery fanout remains disabled. Do not restart its
queue, services or remote jobs as a side effect of these assignments.

## Low-trust breadth and computational trust

Keep `/usr/bin/opencode` and configured local/cloud routes parked in this
review phase; credentials remain owner-only and non-hosted routes use isolated
context. Cheap/local/free models are not scheduled here and cannot certify
frontier proofs or code. Preserve originating route, subsequent developer and
reviewer separately.

Assign distinct mechanisms rather than identical broad prompts. Luna triages every raw packet; only promising survivors consume frontier development or Machine 2 closure work. Deduplicate known failures. A refuted proposal is useful only when it adds a reusable exact control or resolves an actual uncertainty. When generation outruns review, pause redundant slots or redirect them to already-specified tests; do not fill a queue merely to keep endpoints busy.

A deterministic run is not automatic certification. Freeze the mathematical specification separately; independently inspect the specification-to-code map, every exceptional branch and the exact certificate. Prefer a second independently written verifier; otherwise a fresh Luna deeply audits or rewrites the draft. Positive, negative and deliberate mutation controls are required. Repeating the same script, comparing it only to its own expected output, or relying on model agreement is not independent verification.

## Mathematical scope and review

Retain the original source ring, maps and lawful coordinate transports; all strata, zeros, axes, collisions, branch labels, residue degrees and infinity data. Distinguish polynomial from rational/formal/localized sources, generic from special fibres, a curve from its normalization, source field degree from polynomial degree, and the different monodromy actions.

Check the direction and quantifier of the missing theorem. Existence of one invariant vector is not preservation of a whole space; a finite test is not a universal vanishing theorem; a nonzero class in a restricted complex can vanish after enlarging the complex. A rational slice is not a polynomial mate, and a bound in a chosen family is not a source-to-family adapter. Controls refute only assertions whose premises they actually satisfy.

Review, execution, applicability, dependency closure and novelty are separate. A leaf PASS does not certify an unreviewed base. Use author proofs conditionally while review/formalization continues; propagate a retraction to dependent applications without calling valid conditional algebra false. Reuse an unchanged exact review when neither proof, hypotheses nor necessary dependencies changed.

Standard `review:` remains required. The owner's separate `cross_model_review:` covers the final live dependency closure, not every historical experiment, and gates publication. Cheap-model agreement never substitutes for it. Formalization may proceed with explicit hypotheses; no open theorem enters Lean as an axiom or hidden target premise.

## Evidence and synchronization

Before casework, check existing all-degree exclusions, legal slices and whether the candidate class is relevant. The q=3 `(2,3;2)` calibration is not the minimal-counterexample sector. No-real-root output, an empty selected slice, a modular experiment, a timeout, or arbitrary finite jets is a characteristic-zero universal proof. Record exact rings, denominators, versions, commands and transitive code/data hashes; prefer independently replayable polynomial/Bezout certificates.

Read primary literature at the exact theorem/hypothesis level before importing it; keep novelty unresolved when priority is unverified. Do not invent a consultation, local run, review, receipt, hash, gate pass or measured benefit.

Commit meaningful mathematical/instruction checkpoints regularly. Refresh main before assignments, writes and final reporting; compare changed dependencies, use fresh file SHAs/latest parents, preserve concurrent changes, and never reset or force-push. Run targeted checks and `scripts/gate.py` when available; report coverage and limitations. Tool-limited documentation/author packets may be committed with explicit unrun checks, but receive no execution or proof promotion.

At a checkpoint replace stale PLAN tasks rather than appending endless result inventories. Report the strongest exact result, remaining implication, actual commits and actual validation. Keep the programme doing mathematics, not repeatedly auditing or rebuilding its orchestration.
