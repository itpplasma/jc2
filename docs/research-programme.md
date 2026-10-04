# Goal-driven discovery and a reusable mathematical library

The repository now treats proof architecture as an emergent result of research,
not as an input that every future idea must satisfy. We keep the target, actual
polynomial source, quantified hypotheses, proof standards and evidence history
fixed; we keep representations and routes replaceable.

This change follows a simple software-development analogy with an important
mathematical strengthening: stable requirements should not depend on volatile
implementation choices. In JC2, the stable requirement is the unrestricted
target. RNS, W16, conductor modules, heights, Poisson models, Gauss--Manin,
normal forms and other machinery are libraries of mathematics, not framework
interfaces through which every proof must pass.

## What the repository history taught us

The project accumulated real results, but several generations of execution
machinery gradually converted research choices into software invariants:
consumer IDs, fixed lane boundaries, leverage scores, mandatory bundles and
route-specific admission tests. This made agents very effective at completing
the selected architecture while making it harder to ask a question that did
not already fit that architecture.

The lesson is not that dependency graphs or plans are bad. The proof graph is
valuable as a record of claims, scopes, reviews and conditional logic. The
mistake was coupling work admission to it. A current OR-node is a description of
known candidate proofs, not a theorem that all future proofs factor through it.

Likewise, repeated interface escalation -- conductor to module to Tor to Ext,
or one fixed-cover mechanism to another representation of the same defect --
can produce useful mathematics without adding the missing information. New
objects earn architectural importance only after use demonstrates that every
relevant counterexample must satisfy a genuinely new constraint.

## Current operating model

Current work is the small question board in `docs/discovery-queue.json`.
Historical lane queues stay intact as retrieval libraries. A worker may combine
facts from any former lane or introduce a new representation without first
creating a consumer or route node.

The default loop is:

1. state the mathematical question;
2. retrieve the strongest relevant facts, controls and ideas;
3. choose the smallest discriminating derivation or construction;
4. execute it on the actual hypotheses;
5. record exactly what changed;
6. revise the next question;
7. only then refactor shared proof architecture if repeated use justifies it.

Independent review remains separate from discovery. A scoped result can be
published as an author result without pretending it is accepted. Review is
prioritized when a result is about to carry decisive weight, or when reviewing
it is itself high-value research.

## Large idea reservoir

Do not throw away the exploratory history. Search:
- existing JSONL idea banks and worker idea files;
- unconventional-method notes;
- legacy lane queues and their outcomes;
- the route ledger and proof graph/history;
- `docs/breakthrough-methods-20261004.md`;
- `docs/structural-methods-literature.md`;
- scoped positive theorems and hostile controls across all former lanes.

Original locations and provenance are retained. Search results do not become
accepted facts. An old failed technique may be reopened when a new premise or a
different use changes the mathematical question.

## Lessons from major breakthroughs

The historical study remains useful as mechanisms rather than mythology.
Wiles/Taylor--Wiles illustrates returning to old machinery only after genuinely
new auxiliary information appears. Perelman illustrates an actually signed
quantity plus independent control of degeneration. Kenig--Merle separates
construction of a critical object from its rigidity theorem.
Adiprasito--Huh--Katz constructs the structure that makes the desired
inequality true. Normal-form and patching results show that a legal change of
representation can be decisive even when it temporarily increases complexity.

These examples do not prescribe a route, success probability or number of
failed attempts. Their common message is to search for new mathematical
information, not to optimize completion of a preconceived diagram.

## Pruning boundary

The old active scheduler is retired. Its queue files, mathematical packets,
reviews, literature and idea records remain in Git and are readable through
legacy retrieval. Obsolete scheduler code should not remain as a second active
execution model.

Tests should preserve evidence integrity and execution safety, not historic
strategy choices. Exact mathematical checkers and frozen review inputs remain
valuable. Policy snapshots that permanently require old PLAN text, old
priorities or old OPEN statuses do not.

The success criterion for this method change is not a prettier queue. It is
that the next genuinely useful mathematical question can be asked and executed
without first predicting the final proof architecture.
