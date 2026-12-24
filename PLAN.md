---
active: []
reserve: []
execution:
  board: docs/discovery-queue.json
---
# JC2 plan: next steps

The two-dimensional Jacobian conjecture over C ([`docs/target.md`](docs/target.md))
is open. Chris paused the work on 12 December 2026 in favour of
generalized-stafford, and it resumes only at his request. Workflow:
[math-frontier](https://github.com/krystophny/prompts/blob/d52dff205c3f74818e718687c244203acc69ecd8/skills/math-frontier/SKILL.md).

On resumption, in this order:

1. **Wright's ring** (`wright-ring-index3` in
   [`docs/discovery-queue.json`](docs/discovery-queue.json)). Prove Conjecture C of
   [all-n-geometric](research/experiments/source-first/series-a-normalizer-20261111/all-n-geometric/attempt.md).
   It excludes Keller pairs of the first kind of the quadratic normal form in
   C[y, xy, x²y, x³y−x] and is verified up to degree 7. The open step is (U2) of
   [all-n-algebraic](research/experiments/source-first/series-a-normalizer-20261111/all-n-algebraic/attempt.md):
   for odd degree, U has a unique zero of smallest 2-adic absolute value.
   The stronger form "exactly one zero in the open unit disc" (§7a) fails at
   degree 7 on 64 of 264 solutions, while (U2) holds there
   ([degree-7 count](research/experiments/source-first/series-a-normalizer-20261111/all-n-structure/n7-zero-count.md))
   and, numerically, on all 2860 degree-9 solutions with nonzero coordinates
   ([degree 9](research/experiments/source-first/series-a-normalizer-20261111/d9-padic/result.md)).
   Then the second kind and the family (1;(6,2)), whose first degree pair is
   (140,56).
2. **Shared gap** (`cross-library`). At a missing prime of the normalization
   where one source coordinate has a pole and the other positive valuation,
   show that the same global polynomial outputs with the same constant Jacobian
   force a relation absent from the local data. Finite-order local data cannot
   do this
   ([no-go](research/experiments/source-first/local-realization-nogo-20261021/result.md)),
   nor can generic-line Hurwitz counting
   ([transport](research/experiments/source-first/boundary-defect-transport-20261021/result.md)).
   The new input must use that aP+bQ=c is one plane curve of degree d.
3. **Blind3 B1** in [`docs/idea-inbox.md`](docs/idea-inbox.md), unexecuted. Run
   its cheapest refutation test (its section 7) before any proof attempt.

Before claiming a restriction, search
[`docs/restriction-library.md`](docs/restriction-library.md),
[`docs/parked-bridges.md`](docs/parked-bridges.md) and both proof graphs.
