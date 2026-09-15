# Fifth-band annihilation: handoff to CI / finite-colength / Hilbert workers

Source branch: worker/r8-resj-fitting-low-index-gpt-6-astra-pro-20260916.
Source commit: 194131b236fbb73fb079fba2ca2b77927544a000.
Main base: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Targets: r8-ci-regular-sequence, surviving R7 finite-colength and Hilbert-Betti,
original r8-resj-ten-generator-fitting-support, R8 maximal-rank.

AUTHOR PROOF, unreviewed. In the EXACT corrected miner algebra, d>=10,
BOTH leading roots, EVERY later coefficient and source c=mu3 unrestricted:

    3d/5 < r <= 2d/3  =>  q_r^5 in I_d+(q_1,...,q_(r-1)).

Together with the inherited cubic result this excludes any first-nonzero
coordinate index r>3d/5. For a low index r<=d-4 it also gives
q_r^50 in Fitt_0^B(A_d)+(q_<r), by ten actual kernel columns.
This does not assert high coordinates vanish when earlier ones are nonzero.

The proof is the all-index quartic/cubic-response identity (9) in the
companion note. The b-pivot resonance 3r=2d-1 and the c^2 correction
at 3r=2d are handled separately. At the latter endpoint the initial
uncorrected identity FAILED and was repaired by an explicit q_r^2 R_(2d)
term. No source-zero stratum was silently substituted.

COUNTEREXAMPLE to the SEVEN-ROW shortcut: for every d>=13,
q_(d-4)=s and all other q_i,c=0 satisfy the seven actual border rows.
The missing full row R_(3d-12) is a unit times s^3. Thus table plus
commutator closure cannot replace the full residual seed module.

Supersedes: the first-index cutoff floor(2d/3) for the full residual ideal.
Does NOT supersede the cubic theorem, the CI worker's half-index section,
or either actual free-cover theorem. Uniform B16 / origin support remains
unproved. The lower sector r<=floor(3d/5) is being attacked on this branch.

Checker: check_r8_ten_generator_fifth_support.py. Current default replay
passed all symbolic identities, exact sign tests, controls and 12
full-higher-coordinate regressions in 14.155 seconds. The extended
previous delivery checked 26 regressions. Finite checks are not the
all-d proof, and no independent review or repository-wide gate is claimed.
