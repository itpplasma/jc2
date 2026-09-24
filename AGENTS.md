# JC2 research instructions

## Target and authority

Resolve the unrestricted target in `docs/target.md`: prove all four polynomial
inverse identities for every plane Keller pair over `C`, or give an exact
characteristic-zero polynomial counterexample with a rigorous
noninvertibility certificate. The target is immutable; one universal argument
may bypass old open nodes.

`PLAN.md` owns the live queue. `docs/proof-graph.yaml` records evidence,
`docs/results-registry.md` indexes established results,
`docs/route-ledger.md` records controls/retirements, and
`docs/idea-triage.md` owns admitted/reserve ideas. Current exact proofs and
scoped reviews outrank stale summaries or historical plans.

## Minimal startup read

Read only:

1. `docs/frontier-index.md`, then the first screen of `PLAN.md` and only the
   assigned package;
2. `python3 scripts/proof_context.py --node NODE_ID --tree N` (or
   `--frontier --tree` for a root/controller task);
3. the exact proof, scoped review, and closest hostile control.

Use `docs/repo-atlas.md` and targeted registry/history searches before opening
a new mechanism. Cache the source-pinned dossier and refresh changed
dependencies only. Do not repeatedly dump the full graph, PLAN, history, or
agent roster.

Read these detailed protocols only when triggered:

- source/carrier transfer, computation, literature, formalization:
  `docs/agent/mathematical-contract.md`;
- package completion, queue transitions, refill thresholds:
  `docs/agent/queue-lifecycle.md`;
- repeated narrowing / "is this actually progress?":
  `docs/agent/blocker-sharpness.md`;
- independent review, status vocabulary, freezing/promoting evidence:
  `docs/agent/review-and-evidence.md`;
- writes, shared checkout, commits/pushes, protected hosts:
  `docs/agent/repo-safety.md`;
- explicit command **"replenish the queue"**:
  `docs/agent/queue-replenishment.md`.

The command **"replenish the queue"** is complete and requires no
clarification.

## Research policy

Work backward from the four inverse identities or exact counterexample
certificate. Every universal proof must identify the genuinely
two-dimensional input and be tested against
`docs/control-normalization.md`; a dimension-free argument that also makes
that control invertible is missing a hypothesis.

Work in theorem-sized packages: a universal implication, serious
counterexample search, actual-source adapter, or hard lemma with several
materially different approaches. Before sustained work, subtract already
reviewed source classes and try the cheapest decisive falsifier. A no-go,
countercontrol, or exact first bad bridge is first-class progress when it
retires a real implication.

A proposal/package states its exact claim, source carrier, dependency slice,
closest control, first gap, falsifier, consumer, first meaningful checkpoint,
owner, and output path. An unproved idea is not refuted. Preserve valid
conditional suffixes when a producer or adapter fails.

## Model routing and delegation

Use **Luna Max** as the default model for mathematical execution, proof
attempts, exact experiments, and routine package planning. One top-level Luna
lead owns one coherent theorem package and may delegate genuinely independent
lemmas, literature checks, CAS probes, hostile controls, or adversarial tests
to Luna subagents. Subagents may further delegate useful independent work
within the shared concurrency cap. Do not spawn to fill slots. Descendants
return evidence to their parent and never edit authoritative queue/status.

A Luna lead walks **inside its assigned package**. The controller walks
**between packages**, owns steering, reprioritization, PLAN/idea-ledger edits,
integration, promotion, and route pivots.

Use **Astra Max** only at root/first-level lead scope after two materially
different Luna failures on the same substantive package including one
targeted repair, or for a genuine strategy/representation pivot. Nested
subagents do not escalate directly. There is no routine Sol-xhigh rung.

Every decisive mathematical result gets a fresh independent Luna reviewer
separate from the author. Model agreement, repository presence, or a passing
checker alone never promotes a theorem.

## Sharpening and escalation invariant

A `NARROWED` result counts only when it removes genuine mathematical freedom,
not when it merely splits one hard statement into smaller tasks. Every
narrowing handoff must report `sharpness_before`, `sharpness_after`, and an
`equivalence_wall` assessment using
`docs/agent/blocker-sharpness.md`.

When a blocker has reached a finite/highly rigid failure profile or a single
terminal lemma, attack it directly. If further "sharpening" is essentially
equivalent to reconstructing the arbitrary Keller source/monodromy,
classifying the entire surviving sector, or proving that sector of JC2, stop
decomposing and escalate toward a representation change / queue replenishment.

## Safety and integration essentials

This is a shared checkout. Preserve concurrent work; never reset, clean,
force-push, switch branches, or stash another process's work. Stage only owned
paths. Preserve the `CLAUDE.md` symlink. Never touch `faepop*` or
`faepcr*` hosts unless the user explicitly names one; `faepmac1` and
`faepmac2` are exempt.

Publish theorem-sized chunks after the appropriate independent review.
Reconcile an advanced `main` without overwriting concurrent work. Detailed
write/push rules are in `docs/agent/repo-safety.md`.

Unrestricted JC2, not completion of every lane, is the stopping condition.
