# R8-3 publication handoff

Status: AUTHOR PROOF for the stated lemmas; arbitrary mixed-sector
exclusion OPEN. No independent review or repository-wide gate is claimed.
Hypotheses: corrected normalized scalar GGV system over C, c=0, b!=0,
both m strata and both leading roots. Formal/CRT controls are not full
polynomial solutions. The zero-quadratic-jet exclusion assumes m!=0
and the precise H1/S1 rational profile in section 2 of the note.

Publication branch:
worker/r8-mixed-full-residual-publication-astra-20260916

This branch preserves concurrent delivery
6575da00cba30a5395af6903213322965b3be6ba from
worker/r8-mixed-full-residual-astra-20260916. A non-fast-forward ref
update was rejected; no force push or overwrite of that branch occurred.
The base contains main 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc.
Neither main nor max was written. All writes used complete UTF-8 text
through the GitHub connector; no encoded or compressed payload was sent.
This record supersedes historical no-write statements in earlier copies.

Files, relative to research/general-pq-carry-20260911/:

- r8-mixed-full-residual-astra-20260916.md
- r8-mixed-full-residual-astra-20260916-check.py
- controller-uniform/handoffs/r8-mixed-full-residual-publication-astra-20260916.md

Completed publication checkpoints:

- 6f59c507144131a17c9a9b0998c519859fb45211: retain unrestricted q_4,q_5
  in the original-square oracle and check the exact quadratic remainder;
  preserve explicit failures under Python -O and the check-count guard.
- 1ec68ed6d81cb66ffce934b9cf21bda44b44ebdc: reconcile proof provenance,
  cite overlapping R8/global-connection work, give the elementary
  resultant calculation, and record the completed local verification.

The checker returned 54 PASS, 0 FAIL in 4.002 s under normal Python,
and 54 PASS, 0 FAIL in 4.099 s under python3 -O, with a 55-second cap.
These are exact identity/regression checks, not a universal emptiness
certificate, fixed-degree unit-ideal computation, or independent referee.

Most useful mathematical result for the parallel R8-3 worker: on its
minimal H1/S1 profile, q_2=0 with m!=0 would force
27d^2-322d+243=0. Its discriminant 77440 is not a rational square,
so no integer d is allowed. This closes only that zero-jet branch.
The elementary remainder is 3(1-z)^4=(44z-5)/9 modulo 3z^2-8z+2.
An explanatory draft had a transcription error in this remainder;
it was corrected before publication and the added exact check passes.
The existing theorem and resultant were unchanged.

Coordination: the parallel R8-3 file at
3bae8588530f85372b3f9bea9745d6c7160c89a3 already proves formal lifting,
first mismatch, and delayed CRT families (Theorem 2, Lemma 3, Theorem 4),
including a stronger borderline-degree continuation. These overlaps are
credited rather than claimed as further progress. The global-connection
handoff at checkpoint 216ebabae9f9a363c41b04271b52c8c04343fce9 was read;
its field/square-class arguments are not duplicated or promoted here.

Section 4's all-degree profile corollaries use the reviewed R6 degree
bounds AND the controller-supplied C_d certificates through d=8:
h=1,s<=2 is excluded at m=0; h=1,s<=1 is excluded at m!=0.
The degree-48 row can be canceled at q_3=28sqrt(15)/25; arbitrarily
long prefixes remain possible on CRT relaxations, not full solutions.

First gap: common-zero exclusion for the COMPLETE residual on arbitrary
mixed profiles with unbounded contact mass h or simple-A count s.
No claim closes R8-3, (C_d), (Res_j), B16, or unrestricted JC2.

Content hashes for the publication files:

Note: 16992 UTF-8 bytes; Git blob
c2e9e39880ca58408d3876278309444aea36fe99;
SHA-256 694086bb351f7b82b10f10fbd1a3a51418c86a0a4da3724526bcd38778965478.

Checker: 7902 UTF-8 bytes; Git blob
6da4097542227d55817769329e8b6677460df4ad;
SHA-256 08791402d1cbb0ab682f685de24010755262e2215b0dad363b2c2c6ebc34a365.
