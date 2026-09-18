# JC2 mathematical research workflow

This document is loaded only for substantial mathematical work on the
two-dimensional complex Jacobian Conjecture. The repository contains pure
mathematics, symbolic algebra programs, exact mathematical verification scripts,
documentation checks, and Git metadata.

The root AGENTS.md is the task router. Routine Git operations and focused file
edits do not require this document.

## Sources of truth

- PLAN.md is the sole live dashboard and priority list.
- docs/target.md states the full-scope theorem goal.
- docs/proof-graph.yaml is the canonical dependency/evidence graph. Do not read
  it wholesale by default; query it with scripts/proof_context.py.
- docs/route-ledger.md is route history and records retired approaches and
  stress-test examples. Consult only when the current step depends on that history.
- docs/literature.md is the verified bibliography.
- docs/literature-statements.yaml records imported theorem interfaces. Consult
  only the entries required by the active step.
- Archived dashboards and old research notes are evidence/history, not current
  instructions.

## Progressive context loading

For a substantial mathematical task:

1. Fetch current main and read the Status lines and relevant item in PLAN.md.
2. Run python3 scripts/proof_context.py --frontier --deps 1, or query the exact
   node with --node NODE --deps N.
3. Open only the research notes/checkers named by that compact context.
4. Consult the route ledger only for an approach whose history or stress-test
   examples matter to the proposed step.
5. Consult literature files only when an imported theorem is load-bearing.
6. Expand to repository-wide history only for an explicitly repository-wide
   synthesis or audit.

Do not preload the complete proof graph, complete route ledger, complete
literature interface database, or every research note.

## Roles and branch convention

The coordinator integrates shared state. A research agent works one bounded
mathematical item at a time.

New auxiliary branches use:

    task/<slug>-<model>-<YYYYMMDD>

Historical branch/file names remain provenance and are not renamed solely for
style. A research agent does not rewrite another agent's branch.

main is merged truth. Direct work on main is permitted only when the live PLAN
assigns it or the user explicitly requests it. Otherwise a research agent uses a
task branch and the coordinator reviews and integrates it.

Before changing shared state, fetch main. Never overwrite concurrent work. If
main moved, reconcile before continuing.

## Status ownership

For concurrent research chunks, PLAN.md carries at most one Status line per
active lane/session. A Status line describes the current mathematical step,
expected completion or reason it is blocked, and is rewritten rather than
appended.

Do not create a second dashboard. Do not use research notes as hidden status
systems.

## Evidence discipline

Keep these evidence classes separate:

- PROVED HERE
- INDEPENDENT-PASS
- AUTHOR-PROOF
- EXACT-COMPUTATION-SCOPED
- QUOTED-CHECKED
- CONDITIONAL
- REFUTED
- OPEN

A result is promoted to PROVED HERE only with the repository's required frozen
candidate/digests, an exact checker where applicable, an independent reference
check, and a written review by someone other than the author.

Author proofs may be used as working graph nodes, but review remains explicit.
Finite computation proves only its stated finite system. Formal proof does not
by itself prove that the formalized statement matches the intended theorem.
A conditional implication does not construct its hypothesis. A special class
does not prove unrestricted JC2. A literature theorem is an imported interface,
not a proof of applicability.

## Algebraic scope safeguards

Preserve exact hypotheses and quantifiers.

- Retain zero-coefficient strata, kernel constants of root-projection normal
  forms, and lower fractional modes.
- Polynomial descent means explicit membership in the polynomial descent ring.
  Fraction-field finiteness, Laurent polynomiality, or integrality are not
  substitutes.
- Do not truncate a row system without a proved bound that makes the truncation
  complete.
- Keep source-root, coefficient, and Keller-sheet covers distinct.
- Do not promote a fixed degree pair or modular replay to an unrestricted
  statement.
- Do not identify different minimality notions without a proved bridge lemma.
- When a route relies on a stress-test example recorded in the route ledger,
  state exactly which inference it tests.

## Working-note template

Before substantial new reasoning, freeze a compact note:

    FULL-SCOPE GOAL: exact theorem goal and quantifiers
    ESTABLISHED FACTS: only facts needed by this step
    FIRST OPEN STEP: first unsupported implication or missing construction
    FAILURE CRITERION: what would invalidate the proposed implication/mechanism
    KNOWN INVALID INFERENCES: relevant recorded mistakes
    VERIFICATION: proof obligation, mathematical counterexample, source audit,
                  or exact computation

Work backward from the full-scope theorem goal to the first unsupported
implication. Use one mode at a time: DISCOVER, TEST, REPAIR, REVIEW, INTEGRATE.
Stop an argument at its first unsupported inference and name it exactly. State
exact predictions before a computation. If review invalidates an inference,
record that inference as retired together with the reason; do not retire an
entire area without justification.

## Uniformity filter

JC2 requires an argument uniform across the unrestricted family. Fixed-degree
decidability and fixed-support computations are valuable evidence but not a
uniform theorem.

Before investing heavily in a proposed mechanism, ask whether its decisive
quantity can distinguish two instances with the same coarse weight data.

- A purely weight-homogeneous identity cannot by itself separate all instances
  at one weight.
- An instance-varying inequality or monotone invariant is a high-value shape.
- A quantity already proved decisive in one sector should be tested for a
  genuinely uniform extension before starting a disconnected route.
- Degree bounds, gcd filters, and fixed-support certificates are search
  reductions unless accompanied by a uniform bridge.
- A reduction that returns to the same normal form without a decreasing
  invariant is not progress; record it as such.

## Retired approaches and stress tests

The authoritative retired-route table and complete stress-test list live in
docs/route-ledger.md. Do not copy the whole list into every prompt.

A task is live only if it appears in PLAN.md or is explicitly requested by the
user. Reopening a retired approach requires identifying the recorded reason for
retirement and showing why the new argument is not subject to it.

## Exact computation

The coordinator owns compute-heavy work requiring computer algebra beyond the
standard Python environment unless PLAN.md assigns it otherwise. Bounded research
agents may run exact computations and checkers but may not promote evidence
status on their own.

Every mathematical computation used as evidence states:

- the exact finite system or symbolic identity checked;
- the prediction made before the run;
- the command/checker;
- the independent reference calculation or invariant when a proof claim relies
  on computation;
- the precise scope of the conclusion.

## Delegated local research mode

A long-running research agent on a local model, driven by pi with the
`pi-goal-list-loop-audit` package. The mathematics is decided by exact
computation, never by the model's own judgement.

Roles. GLM-5.3-Flash on faepmac1 is the research agent: it reads the packet,
proposes structure, runs exact algebra, writes notes and checkers.
Qwen3.8-Flash-Next on faepmac2 is the independent critic: it is configured as
the detached auditor and the emergency compactor, so the model that claims a
result is never the model that accepts it. Singular, SymPy and Sage are the
only things that decide whether a statement is true. A stronger model reviews
a promising result before any promotion.

Branch discipline for this mode. Work directly on `main`. Pull before starting
and before every commit, so the live dashboard and the other lane's results
are always current; run `python3 scripts/gate.py`; push. Do not open a task
branch for this mode - the point is that PLAN.md updates arrive continuously.
Commit genuine mathematical checkpoints, not progress reports.

Context. The package's own compaction keeps a long run alive. Give the agent a
small packet: the PLAN.md item, the two or three notes it names, and their
checkers. Do not point it at the whole proof graph; use
`python3 scripts/proof_context.py` as described above.

What the agent may not do. It may not promote a status, edit another lane's
item lines, or record a checker-free claim above OPEN. Its output is
EXACT-COMPUTATION-SCOPED or AUTHOR-PROOF, with the scope and the gaps written
down. A result it cannot back with a runnable exact check is a note about an
idea, not evidence.

Standing instruction for the agent. Every time a theorem looks finished, spend
the next iteration trying to destroy it, and record the witness when it falls.

## Commits and gates

Use coherent commits: one mathematical checkpoint per commit when practical.
Before a substantive push:

1. fetch/reconcile main;
2. run python3 scripts/gate.py;
3. update PLAN.md and the relevant proof-graph node once for the checkpoint;
4. inspect the diff;
5. for newly finished checker-backed evidence, update frozen digests with
   python3 scripts/gate.py --freeze as documented in scripts/README.md.

The default gate skips unchanged frozen checks. Use --fast for a smoke tier and
--all only for releases or suspected environment changes.

Routine Git-only requests do not require reading mathematical evidence files.
Running the mechanical gate does not imply that an agent should load the proof
graph into model context.

## Formalization

The Lean development is in itpplasma/jc2-formal. Formalization follows the paper
proof: a statement enters the formal development only after it has the evidence
status required by that repository's gate. Missing hypotheses discovered during
formalization are repaired in the mathematical note first. Reusable general
lemmas belong in itpplasma/algebraic-analysis when appropriate.

## Language convention

Use literal mathematical and software-engineering terminology in new active
prose. Prefer:

- full-scope goal, completion criterion, reduced system;
- stress-test example or negative control;
- independent robustness review;
- failure criterion;
- coordinator and research agent;
- reference checker or independent verifier;
- research note or evidence bundle;
- open dependency;
- residual class, cokernel class, or residual propagation when that is the
  actual algebraic object;
- use, apply, analyze, test, or refute for mathematical actions.

Keep precise mathematical terms such as counterexample, critical point, root,
branch, target variety, nonproper set, and obstruction when they are the correct
terms. Do not replace them with euphemisms.

This convention is for clarity and domain disambiguation. It is not a mechanism
for bypassing platform safeguards. Historical source text and stable identifiers
may retain older wording when exact provenance matters.
