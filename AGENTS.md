# JC2 research instructions

The immutable target is `docs/target.md`. Unrestricted JC2, not completing
all historical lanes, is the stopping condition.

## One source of truth and one query tool

`docs/proof-graph.yaml` owns statements, evidence references, controls, route
expressions and next tests. `PLAN.md` front matter alone assigns active/reserve
IDs. Do not maintain another status table, strategy graph, registry or snapshot.
Start with `python3 scripts/proof_context.py --summary`; for an assignment use
`--node ID --deps 1 --list-files`, then read its exact proofs and reviews.
A controller starts replenishment with `--replenish` and `--shortcuts`.
Use `--map` for candidate AND/OR logic and `--impact ID` for typed target
relevance. `--tree` remains an evidence/context view, not a proof map.

The graph records an immutable archive commit. `--history --search WORDS`
searches historical nodes; an absent ID loads automatically from that archive.
`--read PATH` recovers a removed file at the pinned commit; `--ref FULL_SHA`
selects another immutable revision. `--history-log REGEX` searches Git changes.
Do not recreate `docs/history`, commit generated query output or copy archived
research back into HEAD unless it becomes a real working dependency.

## Mathematical discipline

A current scoped proof/review outranks stale summaries. Legacy `depends_on`
means retrieval/provenance unless explicit logical applicability is audited.
Candidate AND/OR routes do not certify a proof. Unknown scope stays unknown.
L0-L5 measures formulation specificity, not difficulty or proof progress.
Do not prefer W16 to another route merely because it has a lower L label.
An equivalence claim needs an actual argument, not the word "terminal".

Every package names its exact source, claim, control, consumer, first gap,
cheap falsifier, next test and owned output path. Subtract reviewed coverage
before new work. Keep source maps, all primes and component markings intact.
No-go results retire only the tested implication; preserve valid suffixes.
Read `docs/agent/mathematical-contract.md` for transfer, computation, literature
or formalization. Treat repository counterexamples as scoped claims to verify.
Before external paper lookup, check `literature/` for the cited title or
identifier and exact version; read a matching local PDF first and record its
version and relevant pages. Put a needed new PDF there without duplicating an
existing copy.

## Models and ownership

Luna Max is the default theorem lead and executor. Leads may use as many useful
parallel Luna subagents as the shared harness cap permits; descendants can
subdelegate independent lemmas, CAS, literature and adversarial tests.
Do not fabricate agent runs. If this interface cannot spawn agents, say so.
A lead owns synthesis inside one package; only the controller changes the queue.
Astra Max/frontier escalation is for two substantively different failed Luna
attempts including repair, or a genuine representation/strategy pivot; nested
agents report upward. No standing expensive strategy job or routine Sol rung.
Use a fresh independent Luna reviewer for decisive mathematics; never self-review
or promote from model agreement, a bounded test or a clean build.

## Triggered protocols

- finishing a package: `docs/agent/queue-lifecycle.md`;
- repeated reformulation: `docs/agent/blocker-sharpness.md`;
- evidence/review: `docs/agent/review-and-evidence.md`;
- writes/pruning: `docs/agent/repo-safety.md`;
- **replenish the queue**: execute `docs/agent/queue-replenishment.md` immediately.

Preserve concurrent work and the `CLAUDE.md` symlink. Never reset, clean,
force-push, switch shared branches or stash another process's work. Stage only
owned paths. Never touch `faepop*`/`faepcr*` unless the user names the host;
`faepmac1`/`faepmac2` are exempt. Pin before pruning; preserve recent/in-flight
packets and retrieve older evidence with its original revision.
