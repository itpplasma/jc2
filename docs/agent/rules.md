# Research execution rules

## Allocation

`dispatch` considers every runnable capsule globally. Its score is derived from:

- structural reduction of the current minimal JC2 obligation sets if the capsule's consumer were solved;
- currently blocked work that consumer would unlock;
- registered relevance/fan-out to terminal goals;
- option value of a frozen candidate review;
- package history (`done`, `narrowed`, `retired`);
- a greedy diversity penalty for workers already assigned to the same package,
  consumer and lane.

The diversity penalty is recomputed after every proposed worker, so marginal
value falls automatically when many workers pile onto one bottleneck. No lane
rank, success probability or hand-entered priority is permitted in PLAN or queue
records. Runtime is used only for actual occupancy/capacity, not for invented
performance data.

## Work and replenishment

A runnable capsule must name a concrete claim, consumer and falsifier. `narrowed`
means execute its new discriminator, not repeat the old checkpoint. Retire an
attack when its reviewed result leaves no new discriminator; block applications
behind their exact accepted gate. Keep historical proofs in Git rather than
copying chronology into live queue text.

Replenish only when actual capacity cannot be filled with runnable capsules, or
on an explicit user request. Replenishment searches the graph/history/literature
for new mechanisms and adds only distinct source-specific tests. It does not
manufacture 7x7 work per lane; the 7x7 target is global execution capacity.

## Evidence and review

Statuses such as AUTHOR-PROOF, INDEPENDENT-PASS-WITH-SCOPE, CONDITIONAL,
EXACT-COMPUTATION-SCOPED, REFUTED and OPEN remain distinct. A checker, finite
search, model agreement or clean CI never promotes a theorem. A fresh reviewer
reconstructs the decisive proof or returns the first bad bridge and exact
surviving scope. Only the controller changes authoritative status.

Sharpness L0-L5 describes how specifically a blocker is formulated; it is not
difficulty, probability, progress or scheduling priority.
