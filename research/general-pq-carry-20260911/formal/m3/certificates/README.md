# Nullstellensatz certificates for the m=3 endgame systems

Technical package T9 (PLAN section 4), controller lane, 14 September 2026.
EXACT-COMPUTATION-SELF-AUDIT evidence. A certificate here is a proof of the
emptiness of the one fixed system it names and of nothing else (`AGENTS.md`,
Evidence discipline). No status of PLAN section 2 changes.

## m3n4_review_endgame

`m3n4_review_endgame_system.ms` (541 bytes, SHA256
`cc38564d0a895059fb0e75de1e8c36cad777cb4b53ad03da0b0ca9d4f9b27e2b`)
is the msolve input of the collapsed m=3, n=4 endgame in the reviewer's
formulation: 14 equations in the 12 unknowns `u0,u1,u2,v0..v3,H,alpha,t,
kappa,lambda2` (`lam` in the file) plus the two integration constants
`A0p,A1p`, with the saturation `kappa*eta - 1` appended; 15 generators, 15
variables. It is produced verbatim from the independent review oracle
`controller-uniform/review-m3-opus/oracle_part5b_n4_system.py` by
`controller-uniform/cas-pipeline/review_endgame_to_msolve.py`, which executes
that oracle up to the line finishing the system and writes its `eqs` list with
integer coefficients. Nothing of the notes' own checkers enters.

`m3n4_review_endgame_cofactors.txt` (34209 bytes, SHA256
`5a58681113ddb33b556605b98ff54584decb4725baa3418e0d4c00cf78c6a897`)
holds the 15 cofactors `c_1..c_15` over Q, one per line in the generator order
of the `.ms` file, 12 of them nonzero; they were produced by Singular 4.4.1
`liftstd` over Q (0.82 s wall) and normalised by the unit constant
`11222954799754635000` that `liftstd` returns.

Identity certified:

    sum_i c_i f_i = 1   in  Q[u0,u1,u2,v0,v1,v2,v3,H,alpha,t,kappa,lam,A0p,A1p,eta]

Verification (a different engine from the producer: SymPy 1.14.0 sparse ring
arithmetic over Q, exact expansion, no numerical evaluation):

```bash
python3 ../../../controller-uniform/cas-pipeline/verify_cofactors.py \
    m3n4_review_endgame_system.ms m3n4_review_endgame_cofactors.txt
# CERTIFICATE VERIFIED: sum c_i f_i == 1
```

Scope. This certifies that the reviewer's 14-equation formulation of the (3,4)
collapsed endgame has no solution with `kappa != 0` over any field of
characteristic 0, hence over C. It is NOT a certificate for the 69-generator
system `~/data/jc2-scratch/m3/t9/collapsed_m3n4_Q.ms` written by
`controller-uniform/collapsed_endgame_m3.py` and by
`controller-uniform/cas-pipeline/to_msolve.py`; those two systems are two
formulations of the same endgame in different coordinates and parameter sets,
and no cofactor certificate for the 69-generator one was obtained inside the
bounds recorded in `../../chris-wave-independent-reviews-20260913.md`. It says
nothing about r-collapse, about n >= 7, or about m >= 4.
