# JC2 research instructions
## Mission and authority
Complete unrestricted JC2 over C: for every polynomial Keller pair construct A,B with A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V; alternatively produce an explicit characteristic-zero polynomial Keller nonautomorphism and a rigorous noninvertibility certificate. `docs/target.md` is the immutable specification.
A conditional reduction, calibration cell or collection of reviewed notes is
not completion. Never claim a theorem merely to satisfy Goal Mode.
`PLAN.md` is the sole live strategy and task queue. `docs/proof-graph.yaml`
records mathematical dependencies/evidence, not instructions to assume them.
If the two disagree, preserve the weaker claim and resolve the discrepancy.
`docs/route-ledger.md` records controls and retired inferences;
`docs/unorthodox-ideas.md` stores proposals; `docs/literature.md` and
`docs/literature-statements.yaml` record sources and applicability.
This guide governs model routing; older model assignments are historical.
## Task routing
- Git-only: perform the requested Git operation and necessary checks only.
- Focused edit: read the file and its relevant dependencies.
- Research/Goal Mode: inspect current main and PLAN; read
  `docs/agent/research-workflow.md`; use
  `python3 scripts/proof_context.py --frontier --deps 1` or exact node queries.
  Select work from the current PLAN red parents or yellow execution tasks, then
  read the exact graph dependencies, route-ledger controls and relevant source
  notes for that task. Historical package labels are not live assignments.
  `research/r30-general-polar-rules/uniform-bridge-guidance-20260919.md` is
  author guidance pending review and may be consulted where its objects match
  the current task; it is not an additional dashboard.
- Whole-project audit: expand into history deliberately, not every cycle.
## Luna Max execution and review
Use Luna Max for coordination, parallel mathematical research, CAS, repairs
and independent review. Give each agent one precise obligation, minimal source
context, controls, output and bounded resources. Keep write scopes separate.
Freeze every load-bearing candidate; a fresh Luna Max that did not author it
checks both the proof and its implication for the intended theorem. Scoped
repairs are allowed; substantive new proof steps require another fresh review.
Review upstream assumptions as well as leaves. A leaf review does not certify
an unreviewed base. Keep scope, review, execution and dependency closure distinct.
Luna Max review stays standard and is always done (`review:`). The cross-model
independent review by another model (`cross_model_review:`) covers only the
live dependency set (`scripts/live_dependency_set.py`) and, complete, gates
publication. Neither review blocks author-proof progress or Lean formalization.
## Astra Max invention and escalation
Astra Max is for invention/replanning, NEVER the referee. New proof
architecture, a universal theorem aimed at a PLAN red parent, or a genuine
pivot may be assigned to Astra directly; no prior Luna failure is required.
For a bounded execution task that should normally be within Luna's scope,
escalate only after materially different Luna attempts and a repair/review
cycle fail, or when an exact control defeats the current mechanism. A routine
error or one timeout is not a strategic failure.
Send Astra the exact open implication, established inputs, controls, failed
methods when relevant, and the requested new mathematical object. Route every
Astra result back through fresh Luna Max review. Astra should not be used as an
"independent audit" of its own results. If escalation is unavailable, record
the packet and continue useful independent tasks; do not claim a consultation
occurred.

## OpenCode model routes
The canonical local launcher is `/usr/bin/opencode` v2, through
`/home/ert/code/prompts/scripts/opencode-run.sh` or its math fan-out. The four
online local routes are `llamacpp/qwen` (host-local Qwen),
`faepmac1-glm/glm-5.3-flash`, `faepmac2-qwen/qwen3.8-flash-next:125b-mlx`,
and `shiro/qwen` (Qwen 27B at `http://shiro:8080/v1`). The latter uses the
owner-only key at `~/.config/shiro/api.key`; never commit credentials.

For `opencode/*` and `opencode-go/*` hosted models, use the normal OpenCode context and built-in
`plan` agent. For every other endpoint, use the wrapper's `--bare` mode so no
project `AGENTS.md`, MCP, skills, or tools leak into the supplied clean-room
prompt. Do not treat fan-out output as reviewed mathematics: Astra invents,
fresh Luna reviews, and the coordinator integrates.
## Mathematical discipline
Keep the repository evidence classes and explicit unresolved dependencies.
Unreviewed results may guide conditional exploration, never certified closure.
Prioritize high-dependency base reviews and general mechanisms. The q=3
(2,3;2) family is a calibration outside the recorded minimal-counterexample
range, not an admissible counterexample sector. Further casework needs a named
reusable output and PLAN authorization. Do not measure progress by commits.
Preserve full native support, source-coordinate transports, zero/collision and
rank-drop strata, all branches, component identities and fiber values.
Separate P-only hypotheses, actual polynomial mates, rational mates and
truncated shadows. Do not apply Keller-only identities to non-Keller controls.
Literature import requires exact hypotheses and a source-to-instance bridge.
An aggregate classical identity is not automatically a new native restriction.
## Shared task contracts and discovery
Before assigning a task, read the current head and any existing owner, artifact
and review. Integrate or refine a running task; do not launch another research
agent merely because an old chat called it open. Each task names its quantified
input, exact conclusion, parent hypothesis, mandatory control, output file and
first unsupported implication. Separate source representation, new restriction,
local exclusion, exceptional coverage and final consumer; task readiness is not
proof status.
Luna owns all CAS implementation, execution, exact replay and gate runs.
Frontier supplies candidate mathematics and source adapters, not receipts or
reviews. Before raising a degree cap, check for an all-degree source theorem
that already excludes the fixed input and preserve bounded controls as
provenance. Cache one shared history/failure audit and literature dossier.
Follow a failed route to its exact failure criterion before reopening it; a new
attempt needs a theorem, source adapter and named consumer. Use object-based
literature searches, distinguish abstract-only leads from checked statements,
and verify fields and hypotheses of nearby or higher-dimensional examples.
## CAS and reproducibility
State the question before computing; inspect legal slices and dimension first.
A legal witness refutes emptiness; an empty slice does not prove it globally.
Use canonical exact input, explicit legal divisors, degree-drop splits and
independent identities. No-real-root output is not complex emptiness; modular
experiments and timeouts are not characteristic-zero exclusion certificates.
Prefer explicit polynomial/Bezout certificates for `../jc2-formal`.
Record imported scripts/data transitively with tool versions and commands.
A gate PASS with ungated relevant dependencies is incomplete verification.
Never fabricate a run, digest, frozen status or review. Inspect the current
gate and live-set coverage; do not infer certification from an old PASS label.
A mathematical proof need not be replaced by a CAS run. Code checks identities;
it does not establish an unproved geometric or source-to-chart implication.
## Main, updates and completion
Coordinator integrates on main; parallel agents use isolated worktrees/branches.
Fetch before assignments and integration; preserve dirty work and concurrent
commits; never reset or force-push. Use fast-forward/reconciled integration.
Before substantive pushes run `python3 scripts/gate.py` and required targeted
checks; record actual results and limitations. Freeze only genuinely replayed
evidence. Documentation-only edits do not imply a mathematical verification.
Update PLAN, graph and ledgers at mathematical checkpoints, not every small
operation. Retarget strategy for evidence-based reasons; avoid diary churn.
Keep productive general-theorem work alongside required audits.
If a lane fails, repair, reassign or escalate; do not loop on a refuted target.
Report actual theorem/control progress, review, verification, commit and first
open implication. Continue until the mission or a genuine execution limit;
leave an exact resumable handoff at a limit, without promises of background work.
