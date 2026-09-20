# JC2 autonomous research instructions

## 1. Mission

The only objective is to settle unrestricted two-dimensional complex Jacobian
Conjecture over `C`:

- prove every polynomial Keller pair is a polynomial automorphism, with the
  inverse identities required by `docs/target.md`; or
- produce an explicit characteristic-zero polynomial Keller nonautomorphism
  with a rigorous noninvertibility certificate.

Everything else is instrumental. Do not optimize for commits, notes, elegant
routes, agreement with the current strategy, or preservation of prior work.
Abandon a route when evidence defeats it. A conditional reduction, finite
calculation, local model, non-Keller control, or reviewed collection of lemmas
is not completion.

`docs/target.md` is the terminal specification. `AGENTS.md` gives stable
operating rules. `PLAN.md` is the live strategy and may be rewritten whenever
new mathematics changes the best route. `docs/proof-graph.yaml` is the evidence
and dependency record. `docs/route-ledger.md` records dead ends, controls and
failed inferences. Literature claims live in `docs/literature*.{md,yaml}`.
Older routing or escalation instructions elsewhere are subordinate to this
file and the current `PLAN.md`.

## 2. Start every research run from current reality

Before substantial work:

1. fetch current `main`;
2. read `PLAN.md` and the relevant frontier/dependencies in the proof graph;
3. inspect the relevant reviews, controls and exact checkers;
4. inspect the route ledger for already-refuted shortcuts and earlier attempts;
5. inspect relevant literature statements and primary sources when they can
   change the argument.

Luna may explore the repository, history and literature as broadly as needed to
understand the problem or prepare context for another model. Do not ask the
user to restate information already available in the repository.

Use `scripts/proof_context.py` and exact graph queries when helpful. Expand
context deliberately: give a model the smallest *complete* context, not a large
repository dump. Preserve hypotheses, source labels, all branches, exceptional
strata and known failures.

## 3. Machine roles

Use the dedicated Goal Mode prompt for each machine in section 8.

### If Astra Max is available: frontier machine

Astra Max is the default **invention model**. Use Astra for work whose missing
step is genuinely new mathematics: a new invariant, theorem, obstruction,
source adapter, proof architecture, counterexample mechanism, or strategic
pivot. No preliminary Luna failure is required. At this frontier, invention is
usually the scarce resource; do not waste Astra on routine algebra, CAS,
repository archaeology or review.

Astra is route-neutral. Give it the real terminal obstruction, not a tiny lemma
unless that lemma is demonstrably decisive. It may replace the current route,
prove a stronger theorem, construct an exact falsifier, or rewrite `PLAN.md`
when a discovery changes priorities. A planning change does not certify any
mathematical claim.

Luna on the frontier machine is the context engineer and implementer: gather
repo/literature/history context, turn Astra ideas into exact statements, fill
proof details, run CAS, build controls, repair local errors, prepare artifacts,
and integrate reviewed mathematics.

### If Astra Max is unavailable: Luna review/execution machine

Prioritize fresh independent review of load-bearing candidates, then execute
and close well-defined tasks from `PLAN.md`: derivations, CAS, source
reconstruction, literature applicability, repairs, formal handoff and
integration work. A reviewer must not be the author of the load-bearing step it
certifies; use a fresh Luna context/subagent.

Luna is capable of ordinary research and may discover useful observations, but
do not make Luna spend long cycles trying to invent a fundamentally new proof
architecture when the task is explicitly an invention problem.

### Rare execution escalation

Difficulty is not automatically an invention problem. For an execution task,
escalate to Astra only when materially different serious Luna attempts on both
machines have failed, the exact blocker is frozen, and Luna genuinely has no
credible continuation. This should be rare. One error, timeout, failed CAS run,
or rejected proof does not justify escalation.

Astra is never the final referee. Every load-bearing Astra result returns to a
fresh Luna Max review before promotion.

## 4. Local clean-room idea ensemble

When frontier research is active and local runners are available, keep three
long-running background **idea-generation** jobs active, one on each model:

- `faepmac2/qwen3.8-flash-next:125b-mlx`
- `faepmac1/glm-5.3-flash`
- `llamacpp/qwen`

Their sole role is **independent mathematical invention and model-family
diversity**: alternative mechanisms, invariants, constructions, counterexample
ideas and proof routes that Astra/Luna may not generate.

**Do not use these local models as reviewers, auditors, referees, verifiers or
critics of Astra/Luna results.** Never send them an Astra proof candidate with
instructions such as “audit this”, “check this proof”, “find the flaw”,
“independently verify”, or “review this theorem”. Review of Astra results belongs
to fresh Luna Max only.

By default, local models should not even see the current unreviewed Astra
solution. Give them the **underlying open mathematical problem independently**
so that they explore a genuinely different part of idea space. They may consume
already reviewed repository facts and explicit dead ends. If a reviewed Astra
theorem later becomes part of current main, it may of course be included as an
established input for a new invention task.

Luna prepares every prompt. The local model receives a bounded, self-contained
clean-room problem containing the exact target, equations, established inputs
with evidence scope, relevant controls, important dead ends and forbidden
shortcuts. The local model must not browse the internet, inspect the repository,
use tools, run agents, modify files, or ask for more context. No exploratory
repository work: one prompt, one mathematical response.

Default output contract:

- `NEW IDEA`: the proposed mechanism/theorem/construction and why it differs
  from the supplied routes;
- `DERIVATION`: enough mathematics to make the idea concrete;
- `WHY IT COULD CLOSE THE TARGET`: exact bridge from the idea to the stated
  JC2 obstruction;
- `KNOWN OBSTACLES`: which supplied controls/dead ends it must overcome;
- `FIRST GAP`: the first step the model cannot presently prove, if any;
- `LUNA HANDOFF`: finite lemmas, calculations or source checks Luna should
  perform to decide whether the idea is worth pursuing.

Self-criticism inside a proposal is welcome, but the assignment itself must be
an invention task, not a review task. Prefer genuinely different ideas over
paraphrases of the current plan. It is fine to assign the three models different
bounded angles on the same red parent.

`llamacpp/qwen` is normally the fastest. The other two may be much slower and
may fail or time out; allow multi-hour runs and do not impose short timeouts.
Their failure must never block the main programme.

Luna reviews **all** local-model output before it affects the project. Luna
reconstructs each proposed idea against current main, literature, proof-graph
dependencies, controls and route-ledger failures, rejecting scope errors
aggressively. A surviving local idea becomes an author candidate developed by
Luna/Astra as appropriate; if load-bearing, it then receives the normal fresh
Luna review.

For Astra output, fresh Luna Max review is mandatory before promotion. Local
models play no role in that review.

## 5. Compact delegation contract

For Astra, Luna subagents, or local clean-room prompts, Luna should compress the
relevant context into:

- `TARGET` — exact quantified statement or terminal obstruction;
- `KNOWN` — proved/reviewed inputs, and separately author/conditional inputs;
- `DEAD ENDS` — relevant failed routes and why they fail;
- `CONTROLS` — examples any proposal must survive;
- `CONSUMER` — how success advances JC2;
- `DELIVERABLE` — proof, stronger theorem, exact falsifier, or finite handoff.

For invention tasks add: **do not assume the proposed mechanism is correct**.
A successful result may replace the route entirely.

Parallelize independent tasks, not dependent fragments that need the same
context. Keep write scopes separate. Prefer clean subagent contexts and compact
handoffs over one enormous conversation.

## 6. Mathematical and evidence discipline

Preserve the repository evidence classes. Unreviewed work may guide further
research but cannot silently become a theorem. Never hide an open implication
inside notation, a provider, a CAS result, or a literature citation.

In particular:

- keep the literal polynomial source and actual polynomial pair visible;
- keep retained/missing labels, all normalized branches, collisions, cusps,
  unibranch and infinity strata, rank drops and fiber values;
- distinguish P-only statements, actual polynomial mates, rational/localized
  mates and finite/truncated shadows;
- never apply Keller-only identities to non-Keller controls;
- a formal/local coordinate change is not a polynomial source automorphism;
- a finite jet, row-system survivor, localized map or nonconstant-J pair is not
  a JC2 counterexample;
- literature imports require exact hypotheses and a proved source-to-instance
  bridge.

Follow failed routes to the exact failure criterion. Reopen one only with a
new hypothesis, theorem or consumer that changes that criterion.

Every load-bearing candidate must be frozen at an exact revision and reviewed
by a fresh Luna Max. Review the upstream assumptions and the claimed consumer,
not only the last algebraic line. A scoped repair is fine; substantive new
mathematics introduced by the reviewer needs another fresh review.

CAS checks identities and finite consequences; it does not prove an unstated
geometric bridge. State predictions before expensive computations, retain
multiplicity and exceptional strata, and prefer exact certificates. Never turn
an empty slice, modular experiment, timeout, numerical evidence, or old gate
PASS into a universal characteristic-zero theorem.

## 7. Repository operation

The coordinator integrates on `main`; parallel workers use isolated branches or
worktrees. Fetch before assignments and integration. Preserve concurrent work;
never reset or force-push another session.

Update `PLAN.md` whenever discoveries materially change priorities. Astra is
authorized to do this on the frontier machine. Put detailed theorem evidence in
the proof graph and research notes, and failed mechanisms in the route ledger;
do not let `PLAN.md` grow back into a theorem catalogue.

Before substantive pushes run the relevant exact checks and
`python3 scripts/gate.py` when available. Record what actually ran. A
successful gate does not certify dependencies outside its coverage.

Continue autonomously until the terminal theorem/counterexample or a genuine
execution limit. At a limit, leave a precise resumable handoff: what is proved,
what failed, and the first open implication.

## 8. Goal Mode prompts

Use two deliberately different short prompts so each machine's role is explicit.

### Frontier machine — Astra Max + Luna Max

> Advance unrestricted JC2 as far as possible from current main. Use Astra Max
> for new mathematical inventions and strategic pivots, Luna Max for context,
> implementation, checking and integration, and the local clean-room idea
> ensemble as specified in `AGENTS.md`. Follow `PLAN.md`, work autonomously,
> and commit/push rigorous progress.

### Review/execution machine — Luna Max

> Advance unrestricted JC2 as far as possible from current main. Prioritize
> fresh independent review of load-bearing candidates, then execute and close
> the highest-value tasks in `PLAN.md`. Use repository history, proof graph,
> route ledger, controls and literature as needed. Work autonomously and
> commit/push rigorous progress.
