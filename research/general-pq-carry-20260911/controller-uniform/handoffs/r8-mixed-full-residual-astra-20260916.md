# R8 mixed full-residual handoff

Branch: worker/r8-mixed-full-residual-gpt-6-astra-pro-20260916.
Original base: main 5d318ba7f4a2e9122596464bc1573449ae78a9a3.
Reconciled base for this checkpoint: main 6b6dafcc3baa6173eafed4ac63af519394ca773e.
Status: AUTHOR PROOF for the note's theorems, no independent promotion.
Terminal arbitrary mixed c=0, b!=0 exclusion: OPEN.

Consumers: R7 global-connection, R8 mixed/full-residual, profile/CRT workers.
Do not duplicate the rational-connection descent or square-class lane.
No dependency on CI/maximal-rank, H9 or H10 is asserted.

Files: r8-mixed-full-residual-gpt-6-astra-pro-20260916.md and
check_r8_mixed_full_residual.py in research/general-pq-carry-20260911/.

First checkpoint 544e855ba94cf1fc150fd7454140576b133b3751 proves an exact
all-strata residual perturbation identity and first-mismatch formulas.
If a polynomial first differs from a full formal comparison germ at y^L,
then ord E=L+k+1 on m=0, q~eta*y^k; ord E=L+2 on m!=0,q-m~eta*y^2.
The displayed leading coefficients are nonzero. q_2=0 is NOT excluded;
it remains in the exact perturbation identity and full row system.

This checkpoint extends R6 CRT controls to arbitrary finite FULL E prefixes:
L>=3, d>=L+8, both leading roots, both sigma roots, m=0 with any b!=0,
or m!=0 with the explicitly nonzero square-root jet (7). First failure
is generically y^(L+3) or y^(L+2). A scaled borderline pencil works at
d=L+7, including degree 11 with m=0 passing y^6 and failing y^7.
The first unmatched row is an affine polynomial with an actual zero;
nonzero-polynomial/generic-leading-form arguments do not remove it.
Every member is nevertheless a NON-solution by the existing R6 H1/S1
full-system bounds d<=6 (m=0), d<=8 (m!=0), including exceptional members.

Degree-48 calibration: q_3=28sqrt(15)/25 kills the old y^6=-1008 row;
with q_4=0 the new first failed row is y^7=-281664/125.
The old fixed row is therefore not a profile-wide obstruction.

Corollary of REVIEWED C1 compression, not claimed as a new underlying
result: on C1 (9), rows through 2k+2j-s (m=0) or 2j-s-1 (m!=0) suffice
for E=0. This is a degree-dependent finite system; its uniform emptiness
for unbounded pole mass is still the first gap.

Checker: 186 PASS, 0 FAIL, 3.868 s. The original square supplies the
oracle. Degree-11 finite-field full-polynomial controls in both m strata
are calibration checks, NOT characteristic-zero ideal decisions.
No rational Groebner basis, repository-wide gate, or independent review.
