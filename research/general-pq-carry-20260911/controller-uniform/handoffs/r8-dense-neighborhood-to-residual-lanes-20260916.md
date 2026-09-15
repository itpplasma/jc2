# R8-4 handoff: an effective complex neighborhood at both m strata

AUTHOR PROOF, unreviewed. Branch:
worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Preceding checkpoint: a8d3b9bd1b75ac9ab1a4d58b43ac88652c77a61b.
Main incorporated: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Consumers: Route B, CI/MR, Fitting-support and coefficient-space lanes.

Hypotheses: full corrected normalized GGV, d>=4, BOTH leading roots,
q=y^d+sum_(r=1)^(d-2) p_r y^(d-r)+m, m=mu3, c=[y^2]A.

NEW: every full solution with p_1!=0 has

  max(|m/p_1^d|, max_(r>=2)|p_r/p_1^r|)
    > eta_d = 1/(2^69*d^8*(32d^3)^(8d)).

This is an all-d exclusion with arbitrary COMPLEX mixed coefficients,
including m!=0, not just the m=0 one-drop curve. All other coefficient
zero strata and all A-root configurations/multiplicities are retained.
No assumption bc!=0 is needed for this local nonexistence theorem.

Mechanism: the previous discrete nonlinear disconjugacy theorem gives
an explicit base gap -E4(0)>=2^-55*d^-7. The actual high-row recursion
has scalar pivots of absolute value >=1 at BOTH roots and a uniform
unit-polydisc coefficient majorant. The original square then gives
sup|E4|<=2^12*(32d^3)^(8d). Cauchy's formula bounds variation by half
the base gap throughout the displayed polydisc. Every estimate has an
all-d proof; finite complementary sign cases use exact dyadic intervals.

Also: all m=0, bc!=0 families with at most ONE active drop are now
excluded for every d. Drop 1 by the preceding theorem; any drop r>=2
would have to divide both weights 2d-1 and 2d-2 to allow b*c!=0.

Note: r8-bc-dense-neighborhood-gpt-6-astra-pro-20260916.md.
Checker: check_r8_dense_neighborhood.py; depends only on the adjacent
check_r8_dense_drop_one.py, SHA256
80d26ad27083d200df4b7625c1d12518356b0b1a0da76e44dc2b720456c198c8.
Executed: 90 total PASS, 0 FAIL, 12.281 s, 55-second total cap.
No independent referee review or repository-wide integration gate.

FIRST GAP: weighted ratios are invariant under the allowed dilation;
there is no normalization moving arbitrary coefficients into this region.
The p_1=0 chart and the large-ratio sector remain OPEN. Holomorphic
continuation of a nonzero value is not a global nonvanishing argument.
