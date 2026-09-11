# Interior deformation and consolidated cluster continuation

This wave tests whether the fixed thirteen-row minor survives restoration of
previously omitted coefficients. It is not a universal residual-tail solver.
The exact meaning of a deformation certificate and its characteristic-zero
consequence are in [interior/README.md](interior/README.md).

The first test adds xi*x*y^2 to the original first component. The saved
parameter algebra defines the undeformed base, not the deformed solution
locus. A nonconstant determinant on a reduced component defeats unrestricted
persistence of this particular unit minor. It does not produce a Keller pair
or settle invertibility on the full coupled solution scheme. Preliminary
minor residuals are recomputed to expose this distinction.

## Fewer, larger allocations

Only pending old array tasks were cancelled. Running work and every saved
output were preserved. The queue snapshot and subsequent Slurm accounting
identify exactly which tasks were moved; no completed domain is replayed by
these replacement manifests.

Five allocations replace 336 pending tasks:

- Two 32-CPU jobs per cluster process plane tasks with sixteen workers each:
  116 tasks on scluster and 176 on acluster.
- One 8-CPU, 64-GB job processes the remaining 44 exact lines on scluster.
- Each allocation has an eight-hour ceiling. Individual task budgets and
  immutable outputs remain separate. Bounded plane prefixes are not full
  plane coverage; exact timeouts remain unresolved.

[batch-launch.json](batch-launch.json) records actual submissions. The batch
runner passed eight behavioral controls, including corrupted completion
records and termination of a descendant that ignores SIGTERM. Hash-verified
completions are skipped. Existing incomplete plane output directories require
explicit interval continuation, not blind automatic replay.

Interior sweeps use one legal source monomial representative for each omitted
normalized coefficient position, at z=1, on each of the two saved beta=9
factors. Different x exponents at the same y exponent coincide in this slice;
this sweep does not test their distinct global z dependence, simultaneous
interior deformations, beta=11, different p,q, or full Jacobian/descent
compatibility. Those remain separate mathematical work.

Two additional 8-CPU jobs run 90 interior tests (45 coefficient positions on
each saved factor); [interior-launch.json](interior-launch.json) pins these
submissions. Both initial xi*x*y^2 pilots give degree-four determinants and
a failed preliminary minor at xi=1. The algebraic inference and pilot were
independently reviewed at the source hash in [review.json](review.json).

## Completion audit — 11 September 2026

The cluster queue is empty. The two plane allocations on each architecture
finished at the batch level. Their returned artifacts contain 292 plane
records and 14,684,143,840 visited finite-field states: 176 bounded-prefix
records on acluster, and 56 interval-complete plus 60 bounded-prefix records on
scluster. The 44 exact-line tasks all returned `PROJECTED_LOCUS_COMPUTED`.
The scheduler and artifact counts are frozen in
[cluster-completion-20260911.json](cluster-completion-20260911.json).

The later wave-4 continuation returned `ALL_COMPLEX_LINE_EXCLUDED` for all 40
p6q9 slices on scluster. The old acluster solver left four p8q12 slices
`UNRESOLVED`; the accelerated replay then returned
`ALL_COMPLEX_LINE_EXCLUDED` for all 20 corrected p8q12 slices. These are exact
affine-line exclusions in the specified normalized families. They produce no
original-plane Keller candidate and do not prove the unrestricted JC2.
