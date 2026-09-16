# R15-X1 direct Poisson counterexample producer

Date: 2026-09-16. Working branch:
`worker/r15-x1-poisson-counterexample-ert-20260916`.
The requested branch is occupied; its proof commits are consumed with
`git cherry-pick -x` and independently replayed here.

## Working packet

TERMINAL CLAIM: find F,G in
`B_n=C[q,w,r]/(q^n r-w(w-1))` with `{F,G}=1` for an even n, then decode
to a native polynomial Keller collision; or prove a genuinely unbounded
no-pair theorem for the construction family and hand its exact invariant to
P1/P2.

ESTABLISHED: the R14-X2 decoder gives native polynomial q,w,r and an exact
collision for every even n. The occupied R15-X1 branch proves the fixed-q
recurrence obstruction, the complete 16-support Plucker obstruction, the
all-finite-jet compatibility formula, and the one-sided-weight / mixed affine-r
obstructions. Those results are scoped to B_n and do not prove JC2.

FIRST GAP: no theorem yet excludes genuinely two-sided F and G in B_n, and
no single bracket-one pair is known.

FALSIFIER: an exact `{F,G}=1` pair, a nonzero remainder in any claimed unit
certificate, an omitted normal-form coefficient, or a false assertion that a
finite q-jet failure excludes the completed solution.

FORBIDDEN INFERENCES: a sum of brackets is not one bracket; a rational map is
not a JC2 counterexample; finite support closure is not the unbounded theorem;
componentwise q=0 equations cannot be aggregated; and one-sided weight
exclusion does not cover mixed weights without a proved normalization.

CHECK: independently generate the n=2,4,6 normal-form systems, run Singular
over characteristic zero on the complete 16-variable support, solve exact
fixed-F linear mates at caps 8, 12 and 16, replay the q=0 component equations
and finite q-adic formula, and verify the native decoder and all certificates
on the relay-backed sCluster.

## Cluster route

Jobs are submitted from the local checkout through
`ssh 192.168.178.28` (`mailuefterl`) -> `ssh faepmac1` ->
`ssh -i /Users/ert/.ssh/id_rsa scluster`. `faepmac1` is transit only. The
sCluster stage is immutable and each job has a distinct run root, manifests,
SHA-256 outputs and scheduler logs. aCluster is not needed for these bounded
exact jobs.

## Evidence boundary

- `OPEN`: a single bracket-one pair for any even n and unrestricted JC2.
- `AUTHOR-PROOF` imported: all-degree fixed-q, complete 16-support and
  unbounded restricted-family obstructions, pending independent review.
- `EXACT-CHECKED`: cluster replay, native decoder controls, complete
  16-support unit ideals, and independent cap-12/cap-16 left-kernel replays
  are now sealed in the packet.
