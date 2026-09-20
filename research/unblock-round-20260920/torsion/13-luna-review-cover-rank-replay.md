# Luna review: cover rank-deficit replay

20 September 2026. **INDEPENDENT-REPLAY-PASS; FINITE-CELL SCOPE.**

At `origin/main=652646b2`, the recorded cover script was independently run
with exhaustive per-class enumeration on every feasible finite cell. The
reported rows reproduce exactly:

    (2,3), mu=3..6; (3,4), mu=3; (2,5), mu=4,

with zero rank survivors and the recorded positive deficits. Empty cells also
match. Mutation controls pass `20/20`; eight representative rows agree between
the reduced and full plumbing presentations and with GAP primary invariants.

This independently validates the finite computations, not their universal
interpretation. Larger cells remain sampled, the plumbing/Tietze presentation
is imported, the `r=3` group is not yet identified as the actual affine
complement, and retained-sheet/special-point/Euler bookkeeping remain
hypotheses.

**First unsupported universal implication:** every admissible nontrivial
source-labelled cover has positive intersection-form rank. Therefore keep
`UNBLOCK_20260920_COVER_RANK_DEFICIT` computation-scoped and do not promote a C
or JC2 closure.
