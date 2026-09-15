# Handoff to R8 CI and R7 finite-colength / degeneration lanes

AUTHOR PROOF, unreviewed. Branch:
worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Reconciled main: 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc.
Note: r8-ci-regular-sequence-gpt-6-astra-pro-20260916.md.
Checker: check_r8_ci_regular_sequence.py (109 PASS in 0.813 s).

NEW UNIFORM POSITIVE RESULT (Theorems 2-3): the first
h_d=max(2,floor((d-1)/3)) ACTUAL rows R_(2d),...,R_(2d+h_d-1)
are a regular sequence for every d>=4, both roots, all zero strata.
This is not just a reformulation or a finite-d rank computation.

Mechanism: exact ordinary-degree-three response C_e at c=0 has a
symmetric ordered kernel N_rst. Every N_rrt is strictly positive at
BOTH theta=+-sqrt(d/3), by the explicit rational formula (3) and its
four rectangle-corner factors (5). Highest-support strata give a
triangular coefficient 3*N_(s,s,i)*q_s^2 and exact codimension for a
growing cubic prefix. The ordinary initial forms (eta*c^2,H_1,...)
then lift to regularity of the actual GGV rows. No free variable is
globally inverted; every support stratum is accounted for.

EXACT LIMIT (Theorem 4): the full c-free cubic window has radical
(q_(floor(2d/3)+1),...,q_(d-2)). Higher ordinary-degree terms or
initial forms of combinations are essential. The full CI_d remains OPEN.

Earlier checkpoint retained (Theorem 1): a completed monomial-CI initial
ideal is impossible already at d=5, even after weight-preserving changes
of coordinates. Weights (1,2,3,5), degrees (10,11,12,13): both 11 and 13
would require the single weight-1 variable. This does NOT exclude a
non-CI monomial initial ideal or a nonmonomial degeneration.

The R7 finite-colength worker's d=4 and d=5 CI certificates and its
observation that CI alone suffices for B16 without MR are CITED, not
reclaimed. Full CI_d, B16 and JC2 are not promoted by this delivery.
