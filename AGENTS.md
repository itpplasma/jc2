# JC2 agent guide

This repository is a pure-mathematics research project on the unrestricted
two-dimensional complex Jacobian Conjecture. Its programs perform symbolic
algebra, exact mathematical checks, documentation validation, and Git
maintenance.

Keep the always-loaded instructions small. Load deeper context only when the
current task requires it.

## Task routing

1. **Git-only operation.** For status, diff, log, commit, push, branch inspection,
   or another routine repository operation, perform only that operation plus the
   mechanical checks it requires. Do not open the proof graph, route history,
   literature database, or research notes merely because they exist.
2. **Focused file task.** Read the named file and only its directly relevant
   dependencies. Do not expand to repository-wide research history unless the
   requested change alters a mathematical claim that depends on it.
3. **Substantial mathematical research.** Read the relevant item in PLAN.md,
   then read docs/agent/research-workflow.md. Query compact proof context with
   python3 scripts/proof_context.py --frontier --deps 1 or an exact --node query.
   Open only the notes/checkers named by that context.
4. **Repository-wide mathematical synthesis or audit.** Only here should the
   broader route history, literature interfaces, and larger proof-graph context
   be traversed deliberately.

## Sources of truth
- PLAN.md: sole live dashboard, priorities, owners, and status lines.
- docs/target.md: exact full-scope theorem specification.
- docs/proof-graph.yaml: canonical dependency/evidence graph; query it through
  scripts/proof_context.py rather than reading the whole file by default.
- docs/route-ledger.md: route history, retired approaches, and mathematical
  stress-test examples; consult when the active step depends on that history.
- docs/literature.md: verified bibliography.
- docs/literature-statements.yaml: imported theorem interfaces; read only the
  entries needed by the active step.
- docs/agent/research-workflow.md: detailed process for substantial research.
- scripts/README.md: gate and compact-context commands.
Archived dashboards and historical research notes are evidence/provenance, not
current instructions.

## Repository and branch discipline
main is merged truth. Fetch before writing and preserve concurrent work.
New auxiliary branches use:

    task/<slug>-<model>-<YYYYMMDD>

Existing historical names and stable identifiers are provenance and are not
renamed solely for style.
Direct work on main is allowed when PLAN.md assigns it or the user explicitly
requests it. Otherwise use a task branch and integrate reviewed work according
to docs/agent/research-workflow.md.
The delegated local research mode works on main by design, pulling before every
commit so PLAN.md and the other lane's results stay current; see
docs/agent/research-workflow.md, "Delegated local research mode".
Do not create another dashboard. PLAN.md remains the one live status surface.

## Model routing and review

Use Luna Max for coordinator/workers and mandatory independent review of every load-bearing candidate.
Astra Max is not a reviewer; use it only after Luna fails or for new strategy,
tactics, pivots, replanning, or route intervention. Assigned reviewers may make scoped repairs; coordinator validates, integrates, and promotes them.
## Evidence discipline
Keep PROVED HERE, INDEPENDENT-PASS, AUTHOR-PROOF,
EXACT-COMPUTATION-SCOPED, QUOTED-CHECKED, CONDITIONAL, REFUTED, and OPEN
distinct.
Finite computation proves only its stated finite system. A special class does
not prove unrestricted JC2. A conditional implication does not construct its
hypothesis. Imported literature is not automatically verified applicability.
Formal proof does not by itself establish faithfulness to the intended statement.
Promotion rules, exact algebraic scope safeguards, review requirements, and the
working-note template live in docs/agent/research-workflow.md and are loaded for
substantial mathematical work only.

## Language convention for new active prose
Use literal mathematical and software-engineering terminology. Prefer
full-scope goal, completion criterion, reduced system, stress-test example,
independent robustness review, failure criterion, coordinator, research agent,
reference checker, research note, evidence bundle, open dependency, residual
class, cokernel class, and residual propagation when those describe the actual
objects or roles.
For mathematical actions prefer use, apply, analyze, test, prove, refute, or
construct.
Keep precise mathematical terms such as counterexample, critical point, root,
branch, target variety, nonproper set, and obstruction when they are correct.
Do not replace real mathematics with euphemisms.
The terminology convention improves clarity and domain disambiguation. It is
not a method for bypassing platform safeguards. Historical source text,
filenames, and stable identifiers may retain older wording when provenance
requires exact fidelity.

## Mechanical checks
Before a substantive push run:

    python3 scripts/gate.py

Use the frozen-check workflow documented in scripts/README.md for newly
finished checker-backed evidence. A routine Git-only request does not require
loading mathematical evidence into model context merely to run the mechanical
gate.
The drift check enforces the compact root guide, task routing, active-prose
terminology, graph integrity, review fields, bibliography consistency, and the
single-dashboard rule.

## Formalization
The Lean development lives in itpplasma/jc2-formal. Formalization follows the
paper proof and its evidence status. Missing mathematical hypotheses discovered
during formalization are repaired in the paper/research note first. Reusable
general lemmas belong in itpplasma/algebraic-analysis when appropriate.
