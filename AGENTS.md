# JC2 research contract

The immutable target is original unrestricted JC2 over C, with all four
polynomial inverse identities, or an exact genuine plane Keller
counterexample (`docs/target.md`). The target remains OPEN. The mission is
to close it by whichever route `PLAN.md` names as primary - currently the R27
uniform lanes of PLAN.md (trace-residue bridge primary) - and
to deliver the proof as a paper, as the producer `jc2_of_mu_one_producer` of
`itpplasma/jc2-formal`, and as a Palomar package.

## Read these four files before anything else

| File | What it answers |
|---|---|
| `PLAN.md` | What is live now: the frontier, the owners, the status lines, the ranked next work. The **sole** live dashboard |
| `docs/route-ledger.md` | What has already been tried, which routes are dead, and the exact control that killed each one. Standing hostile controls every new argument must survive |
| `docs/literature.md` | What is already known in the literature, DOI-verified, with an explicit "does not give" line per entry, and the prior-art collisions this project has already paid for |
| `docs/proof-graph.yaml` | The dependency graph, the evidence status of every node, and the authoritative `blocked_inferences` list |
| `docs/literature-statements.yaml` | Every imported theorem, in our notation, with its exact citation, how it was read, its hypotheses and the nodes that consume it. An import is an interface, never our proof |

`docs/target.md` states the immutable terminal contract. Open a research note
only when the active question needs it. Do not create a parallel status system:
`PLAN.md` is the dashboard, the ledger and the bibliography are history, and
the graph is structure.
Archived dashboards in `docs/history/` and the handoff/obstruction records in
`research/` are history and controls, never instructions.

## Roles and branches

- `main`: merged truth and the controller's working branch. A chunk is
  one step of one item, worked in
  a worktree (one per agent) and integrated on `main` alone: the gate of
  "Commits and gates" runs there (`python3 scripts/gate.py`, with
  `--freeze` for the chunk's finished entries) and the result is pushed.
  External workers deliver on `worker/<slug>-<model>-<date>` branches
  (never to `main`); the controller reviews (reviewer != author)
  and merges them into `main` at the reviewed scope, with a graph node,
  a gate entry and a PLAN line; live worker branches are merged, not
  cherry-picked, and stay open while their worker continues. Status
  commits (below) go to `main` without the gates.
- Formalization is dormant. The Lean development lives in
  `itpplasma/jc2-formal` on its own `main`; nothing here is ready for it,
  because Gate F admits a statement only after it is PROVED HERE, reviewed
  on paper and shown load-bearing. A lemma enters Lean as an explicit
  hypothesis with its citation, never as `sorry`. When the lane restarts,
  paper fixes found in Lean come back here under the chunk protocol on a
  `worker/` branch like any other work.
- Default ownership: the controller owns every compute-heavy run, everything
  needing computer algebra beyond Python (msolve, Singular, Macaulay2, Sage),
  and every blocker step. `PLAN.md` tags every live item with its owner.
- Parallel agents are desired. Each lane runs several bounded agents at
  once on independent items (one worktree per agent, one commit per
  item, exact checkers); the order in PLAN.md is a priority list, not
  a queue. The mathematics of a blocker is worked one item per worker,
  under a frozen packet, with predictions before every computation and
  an independent review before integration.
- Look before you start. At the start of every session and before every
  item: `git fetch --all --prune`, read the Status lines of PLAN.md on
  `origin/main`, then read what is going on in the other branches:
  every `origin/worker/*` branch, and the diff of
  PLAN.md and the proof graph between them. An item whose tag names the other
  lane, or that the other branch is visibly working on (commits, notes,
  checkers in flight), is not started; a handoff line is written
  instead.
- Claiming and status. Every chunk starts with a status push, before
  the first edit: write the item's Status line in PLAN.md
  (`Status (<lane>, <DD Mon HH:MM>): <step>; <expected end | done |
  blocked: reason>`, one line per chunk in flight, directly after the
  Owner line), commit that line alone on top of `origin/main`, push it
  to `main`, merge `main` into your branch, push your branch, then
  start. The line is rewritten the same way when the step changes and
  when the chunk ends. Work only an item whose tag names your lane. To
  take an item outside the default, the status push carries the new
  tag; the earlier push wins, and the later lane records a handoff line
  in the item instead of working it. A lane never edits the other
  lane's item lines in PLAN.md or the proof graph. The sequence, with
  `../jc2-main` as the main worktree:

  ```text
  # start of a chunk: status push
  git fetch origin && git worktree add ../jc2-main origin/main
  #   edit PLAN.md in ../jc2-main: the item's Status line only
  git -C ../jc2-main commit -am "Status: <lane> <item>: <step>"
  git -C ../jc2-main push origin HEAD:main   # rejected: fetch, repeat
  git worktree remove ../jc2-main
  git merge origin/main && git push origin <lane>
  # end of a chunk: the chunk alone, after the gates
  git fetch origin && git worktree add ../jc2-main origin/main
  git -C ../jc2-main cherry-pick <chunk commits>   # run the gates there
  git -C ../jc2-main push origin HEAD:main
  git worktree remove ../jc2-main
  git merge origin/main && git push origin <lane>
  ```
- Reconcile into your own branch automatically. At the start of every
  chunk, after every status push, and whenever `origin/main` has moved
  (fetch before every commit), merge `origin/main` into your branch and
  push it before continuing. When your item depends on work that is on
  the other lane's branch but not yet on `main` (a note, a checker, a
  data file, a graph node), cherry-pick those commits into your branch,
  keep their hashes in the commit message, and never rewrite or push
  the other lane's branch.
- Evidence status. Either branch records AUTHOR PROOF, CONDITIONAL, REFUTED and
  OPEN, and obstruction records. Promotion to PROVED HERE happens on
  `main` only, with the frozen candidate, the checker with an
  independent oracle, and a written review by someone other than the
  author (the other lane, or an independent model review whose log is
  kept), recorded in `chris-wave-independent-reviews-20260913.md` or its
  successor. Section 4 packages never promote a status.
- `itpplasma/jc2-formal`: the Lean development, on its
  `main` only, gate `bash scripts/verify.sh`; its `AGENTS.md` names the
  paper sources, the module list (`B16/README.md`), the model and
  escalation rules (a Codex Sol coordinator, parallel Luna workers, Sol
  then Astra on blockers) and the rule that paper fixes found in Lean go
  back here under the chunk protocol; `Challenge.lean` is never touched. Gate F: a statement is formalized only after it is PROVED HERE
  and reviewed on paper in this repository and shown to be load-bearing
  for the producer; the paper is upstream, Lean follows and never
  changes the mathematics (a missing hypothesis found in Lean is
  repaired in the note first); reusable, non-proof-specific lemmas go to
  `itpplasma/algebraic-analysis` (`main` only, no side branches kept)
  and are consumed pinned.
- Model policy: no autonomous frontier-model research lanes on the
  blockers (no `research/*` branches, no unsupervised agent loops that
  write proofs). A blocker is worked by a person with agents under the
  working packet: predictions stated before every computation, the
  first gap named, review before promotion. Bounded worker runs (Sol,
  Luna) are allowed on both branches for computation with an exact
  checker, never promoting a status.

## Stop list

Do not work on anything in the retired table of `docs/route-ledger.md`
section 2 (cusp-only attempts, the universal producers G0/G1 and their
feeders, the two-ended budget, tuple-specific searches, immersed-reduction and
family-minimality arguments, the gradient/support route, the earlier
direct-route handoffs). Where such a node still exists in the graph it carries
`execution: OBSOLETE-STOP`. A task is live only if it appears under "Exact next
work" or in a frontier section of `PLAN.md`, on either branch. Reopening a
retired route requires rerunning the control recorded against it in the ledger
and showing that the new argument survives it.

## Keeping the repository readable

The failure mode here is not a wrong theorem, it is a repository that no longer
tells a new reader the truth quickly. Five rules, enforced by
`scripts/drift_check.py` inside the gate:

- **One dashboard.** `PLAN.md` only. No `STATUS.md`, no second plan, no new
  top-level document. The gate fails if one appears.
- **Rewrite, never append.** A status line is rewritten in place when the step
  changes and removed when the chunk ends: at most one per lane in flight, at
  most four in the file. `PLAN.md` stays under 230 lines. When a frontier is
  superseded, archive the dashboard to `docs/history/PLAN-before-<change>.md`
  and write a clean one; do not let sections accumulate.
- **History has a home.** Retired routes go to `docs/route-ledger.md` with the
  control that killed them, not into the dashboard. Packets stay where they
  are, as evidence.
- **References must resolve.** Every `files:` entry of every graph node must
  exist; every DOI cited in `docs/` must appear in `docs/literature.md`,
  verified. Add the entry in the same commit that first cites it.
- **The gate must have teeth.** At least one graph node must carry a `.py`
  checker, and a qualifying node with a checker needs a frozen entry. A gate
  that selects nothing is worse than no gate: it reports green.

When you consolidate, the test is whether a reader who knows nothing can, in
ten minutes, say what is proved, what is open, what was tried and what is
forbidden. If not, the consolidation is not finished.

## Evidence discipline

Keep PROVED HERE, QUOTED-CHECKED, CONDITIONAL, REFUTED, AUTHOR PROOF and
OPEN separate. A result is promoted to PROVED HERE only with a frozen
candidate (SHA256), a checker with an independent oracle, and a written
review recorded in `chris-wave-independent-reviews-20260913.md` or its
successor. Finite computation is a proof only of the fixed system it
computes; an exact computer-algebra certificate for a fixed (m,n) is a proof
for that (m,n) and nothing more. Author proofs are the working currency:
build the graph on AUTHOR-PROOF nodes and review them in a later pass; the
`review:` field (a path, or `pending`) only records whether that pass happened.

```text
finite computation != universal proof
formal proof != statement faithfulness
conditional consumer != construction of its hypothesis
special class != terminal theorem
literature theorem != verified applicability
review verdict != project promotion
```

Preserve exact algebraic scope:

- retain every zero-coefficient stratum, every kernel constant of the
  root-projection normal form and every lower fractional mode;
- polynomial descent must be explicit (membership in the descent ring);
  fraction-field finiteness, Laurent polynomiality and integrality are
  not descent;
- never truncate a row system without the leading-form bound that makes
  it finite; the finite-row hostile family and the completion control
  f+alpha*w exist for this reason;
- keep source-root, coefficient and Keller-sheet covers distinct;
- do not promote fixed-degree-pair closure or modular replay to an
  unrestricted statement;
- do not identify GGV's degree-gcd minimality with degree-sum minimality
  without the bridge lemma;
- the cusp of the boundary parametrization is not used by the machine;
  do not reintroduce cusp-only arguments as load-bearing steps.

Hostile controls every argument must survive; `docs/route-ledger.md` section 3
carries the complete current list, including the R17 falsifiers, and is updated
whenever a control is added: the completion control
f+alpha*w (everything except descent), the finite-row family (violates
the leading form), the (32,48) near-Keller control (fails J_11=0), the
extreme-row control (fails row 2), the Jacobian-zero composition
controls, the automorphisms P=x+y^n, Q=y+P^k, and the Abhyankar
weight-(1,0) control C=x^2 y (y+1)^3, D=x y (y+1) with dC^dD=C dx^dy
(Abhyankar 1994, Lemma 3.5, Remark 1): a "leading coefficient is a
perfect power" step that does not visibly use J=-kappa w, the top forms
and gcd(m,n)=1 is refuted by it.

## Working method

Before substantial work, freeze a compact working packet:

```text
TERMINAL CLAIM: exact target and quantifiers
ESTABLISHED: only facts needed by the proposed step
FIRST GAP: first unsupported implication or missing construction
FALSIFIER: what would kill the proposed step/mechanism
FORBIDDEN INFERENCES: exact recorded mistakes relevant here
CHECK: proof obligation, counterexample, source audit, or exact computation
```

Work backward from the terminal claim to the first load-bearing gap. Use
one mode at a time: DISCOVER, FALSIFY, REPAIR, REVIEW, INTEGRATE. Stop a
proof attempt at its first unsupported inference; name it exactly. State
every exact prediction before running the computation. When review defeats
a step, blacklist the failed inference, not the area.

## The uniformity filter

JC2 is a countable conjunction of individually decidable statements: for fixed
degrees the invertibility question is a bounded first-order sentence over ACF_0
- bounded because Bass-Connell-Wright caps the inverse degree in the plane - and
ACF_0 is decidable. Moh and GGHV are literally running that decision procedure
instance by instance, which is why forty years bought twenty-five degrees. What
the conjecture lacks is not decidability but UNIFORMITY across the family.

Lang's theorem says the natural reductions - minimal counterexample, leading
form, RNS - map the family to itself. A fixed-point reduction can never supply
uniformity, because it never distinguishes one instance from another.

So every proposed mechanism is filtered by one question, before any effort:

    does this quantity take different values on two instances that share the
    same weights?

- A weight-homogeneous identity fails the filter outright. Every edge and row
  identity is scale invariant, assigns the same value to every instance at a
  given weight, and therefore cannot separate the family. This is the deeper
  reason for the standing prohibition on new edge and row identities; the
  falsifiers were only the empirical symptom.
- A mechanism whose success shape is an inequality between two functions of the
  instance parameters is the most valuable kind, because that is what a uniform
  argument looks like. Rank against column count is the current example.
- An instance-varying quantity that closes one sector is worth extending before
  anything new is started. The Liouville residue closed slope one exactly
  because it is nonzero there; that is the existence proof that the shape works.
- Region exclusions - degree bounds, gcd filters, fixed-support certificates -
  are instance-varying but accumulate one region at a time. Use them to bound a
  search, never expect them to become a proof.
- A reduction that lands back in the same normal form is not progress. Say so
  in the packet rather than presenting it as a step.

## Commits and gates

Work in coherent waves; one commit per checkpoint (a theorem, a decisive
obstruction, a reusable control, a route-changing repair). Before every
push except a status push: reconcile `main`, run the gate
`python3 scripts/gate.py` (it must exit 0), update `PLAN.md` and
`docs/proof-graph.yaml` once for the wave, inspect the diff as one
mathematical checkpoint. The gate is graph-driven and frozen by digests
(`scripts/frozen-checks.yaml`, `scripts/README.md`): every live node of
`docs/proof-graph.yaml` with a checker and a status PROVED HERE, AUTHOR
PROOF, EXACT or CONDITIONAL has an entry; an entry whose recorded files
still hash the same and whose recorded result is PASS is reported
FROZEN and skipped, everything whose inputs changed is rerun, changed
YAML/JSON is validated and the proof map is rebuilt
(`python3 docs/proof-map/build_proof_map.py --build`, zero errors). A
frozen state runs in seconds. Whenever the final version of a note and
its checker is committed (a new node, a promoted status, a repaired
checker), the same commit carries its frozen digests: add the entry's
`command` (and `expect`, `cap_seconds`, `extra_files` as needed) and
run `python3 scripts/gate.py --freeze`; the digests are the definition
of "finished". An `UNFROZEN` line (a qualifying node without an entry)
is a warning that must be resolved in the chunk that created the node,
never left on `main`. `--all` reruns everything (the old 25-minute
loop, for a release or a suspected environment change); `--fast` is the
smoke tier. Every note has a checker; every checker has an independent
oracle where a proof is claimed. There is no generic executable game
layer and no parallel dashboard.
