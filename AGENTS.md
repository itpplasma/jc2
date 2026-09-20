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
`docs/literature-statements.yaml` record sources and applicability;
`docs/state-of-art-and-novelty.md` records priority/novelty boundaries.
Proof status and novelty status are orthogonal.
This guide governs model routing; older model assignments are historical.
## Task routing
- Git-only: perform the requested Git operation and necessary checks only.
- Focused edit: read the file and its relevant dependencies.
- Research/Goal Mode: inspect current main and PLAN; read
  `docs/agent/research-workflow.md`; query
  `python3 scripts/proof_context.py --frontier --deps 1` or an exact node.
  Select current PLAN red/yellow work, then read its graph dependencies,
  route-ledger controls and source notes. Historical package labels are not
  live assignments. `research/r30-general-polar-rules/uniform-bridge-guidance-20260919.md`
  is author guidance pending review, not an additional dashboard.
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
`/home/ert/code/prompts/scripts/opencode-run.sh` or its math fan-out. The five
online local routes are `llamacpp/qwen` (host-local Qwen),
`faepmac1-glm/glm-5.3-flash`, `faepmac2-qwen/qwen3.8-flash-next:125b-mlx`,
`shiro/qwen` (Qwen 27B at `http://shiro:8080/v1`), and `macbook/qwen` (the
LAN MacBook Qwen endpoint). Shiro and MacBook credentials are owner-only and
never enter Git. The active online cloud pool includes seven verified
Cloudflare Workers AI free-plan routes. SiliconFlow models are configured but
inactive until its account balance permits a real completion smoke test. For
`opencode/*`
and `opencode-go/*` hosted models use normal context and built-in `plan`; all
other endpoints use wrapper `--bare`, so project instructions, MCP, skills and
tools do not leak into clean-room prompts. Fan-out is not reviewed mathematics:
Astra invents, fresh Luna reviews, and the coordinator integrates.
Use fan-out across **all configured routes** for breadth, not replication: assign
A0/B0/C0/E mechanism slots and
falsifier slots, request compact packets (new object, derivation, controls,
first gap, one decisive test), triage locally, then send only top survivors to
Astra. Re-run independent blind controls after Astra; Luna owns CAS, triage and
review. Keep bare output bounded and never promote raw fan-out volume.
## Mathematical discipline
Keep evidence classes and unresolved dependencies explicit; unreviewed results
guide conditional exploration, never certified closure. Prioritize high-
dependency reviews and general mechanisms. The q=3 `(2,3;2)` family is a
calibration outside the minimal-counterexample range, not an admissible sector;
new casework needs named reusable output and PLAN authorization, not commit
count. Preserve native support, coordinate transports, all strata/branches,
component identities and fiber values. Separate P-only hypotheses, polynomial
mates, rational mates and truncated shadows; import literature only with exact
hypotheses and a source-to-instance bridge. Aggregate identities are not new
native restrictions automatically.
## Shared task contracts and discovery
Before assigning a task, read current head and existing owner, artifact and
review. Integrate/refine running work rather than relaunching an old chat. Each
task names quantified input, exact conclusion, parent hypothesis, mandatory
control, output file and first unsupported implication; separate source
representation, restriction, local exclusion, exceptional coverage and final
consumer. Readiness is not proof status.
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
State the question before computing and inspect legal slices/dimension first. A
legal witness refutes emptiness; an empty slice does not prove it globally. Use
canonical exact input, legal divisors, degree-drop splits and independent
identities; no-real-root output, modular experiments or timeouts are not
characteristic-zero exclusion certificates. Prefer explicit polynomial/Bezout
certificates for `../jc2-formal`; record scripts/data transitively with tool
versions and commands. A gate PASS with ungated dependencies is incomplete.
Never fabricate runs/digests/statuses/reviews; inspect gate/live-set coverage.
CAS checks identities but does not establish an unproved geometric bridge.
## Main, updates and completion
Coordinator integrates on main; parallel agents use isolated worktrees/branches.
Fetch before assignments/integration, preserve dirty/concurrent work, never
reset or force-push, and use fast-forward/reconciled integration. Before pushes
run `python3 scripts/gate.py` and targeted checks; record results/limitations
and freeze only replayed evidence. Update PLAN/graph at checkpoints, keep
general-theorem work alongside audits, repair/reassign/escalate failed lanes,
and leave an exact handoff at execution limits.
