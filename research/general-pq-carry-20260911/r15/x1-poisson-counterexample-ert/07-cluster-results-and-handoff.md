# R15-X1 cluster results and handoff

This note is completed after retrieval of the sealed roots. The source stage
and run roots are immutable and keyed by the worker checkpoint in
`results/cluster-index.json`. The route is local -> mailuefterl
`192.168.178.28` -> `faepmac1` -> sCluster, with the RSA key
`/Users/ert/.ssh/id_rsa` used for the final hop. `faepmac1` was used only as a
WireGuard transit host; all exact jobs ran on sCluster node4.

## Exact outcomes

The independent replay checks the fixed-q recurrence, the native decoder, the
two separate q=0 component equations, the finite q-adic identity and the
16-support affine/Plucker certificate for n=2,4,6. The replay has no floating
point or modular step and passes its local checksum audit.

The Singular array computes the complete 16-variable/19-equation normal-form
system for n=2,4,6. Each characteristic-zero standard basis is `[1]`, with
`UNIT_REMAINDER=0`. This is an exact exclusion of that displayed support,
including all zero/rank-drop coefficient strata; it is not an exclusion of
unbounded B_n.

The cap-8 fixed-F array (Slurm 2791620) has 162 G variables per case and
returns an exact left-kernel nonmembership certificate for all five named
mixed F families and all n=2,4,6. The cap-12 extension (2791733, array tasks
2791734/2791735/2791733) has 338 G variables per case and 389/441/493 rows
for n=2/4/6; all 15 certificates are again exact `EXACT_NO_MATE`. The local
checker recomputes all 15 cap-12 matrices and verifies every dual against
every column. Neither finite cap is promoted to an unbounded theorem; the
imported unbounded weight-halfspace, affine-r, and monomial-r theorems supply
the broader restricted scope.

The complete bilinear array initially failed as Slurm 2791617 with exit 127
because batch PATH omitted the user-local Singular binary. This is retained
as a launcher diagnostic only. After the script was repaired to export
`/home/ert/.local/bin`, retry 2791727 completed all three tasks with
`Singular 4.4.1`, standard basis `[1]`, and `UNIT_REMAINDER=0`. The replay
control 2791737 completed independently. The cap-12 tasks completed in
4:32, 5:13, and 5:42 with peak RSS 67.8, 71.3, and 77.8 MB.

The cap-16 array 2791770 completed all three tasks in 38:26, 48:54, and
52:37, with peak RSS 176.0, 192.4, and 198.0 MiB. Its 578-variable systems
again returned `EXACT_NO_MATE` for every one of the 15 cases. The local exact
checker replays every cap-16 left-kernel identity. The cap-20 array 2791767
is still running and has not yet been interpreted.

No F,G with `{F,G}=1` was found, so no native P,Q candidate exists in this
packet. The native collision and decoder were nevertheless independently
verified, preserving the exact terminal construction if a future mixed pair
is produced.

The enlarged 18-variable bilinear support and the all-degree monomial-r
Laurent obstruction are also imported as author-proof checkpoints from the
occupied R15-X1 branch. They narrow the remaining search to genuinely
two-sided mixed coordinates; they do not close the unrestricted producer.

## Larger queued campaign

Following the bounded cap-12 replay, arrays 2791770 (cap 16) and 2791767
(cap 20) were submitted from the immutable 0099c242 stage. Each array has
tasks n=2,4,6 and all five fixed-F families, with one CPU, 16 GB RAM and a
four-hour wall limit per task. Their outputs are not yet part of the sealed
result roots; the index records their launch roots. They are a search for a
stable symbolic left-kernel pattern, not an unrestricted proof.

## Evidence boundary and next pivot

The current positive information is a structural obstruction on B_n:
one-sided weights, regular Poisson-shear images of one-sided weights, the
fixed-q family and the constant-r mixed affine family have no polynomial mate.
Finite q-adic compatibility is explicitly possible, so formal-jet failure is
not a valid universal argument. Any remaining producer must be genuinely
two-sided in both coordinates and evade the displayed shear normalizations.

The construction route remains OPEN. The exact invariant to hand to P1/P2 is
the two-chart transition `v_1=v_0-q^{-n}` and the requirement that a global
regular Darboux pair glue across it; this is a consumer statement only until
an original-plane theorem supplies that two-chart extension.

Reproduce the retrieval audit with:

    python3 research/general-pq-carry-20260911/r15/x1-poisson-counterexample/scripts/check_cluster_results.py
