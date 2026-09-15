# Handoff: R8 MR to the CI and apolarity lanes

AUTHOR PROOF, not independently reviewed. Source branch:
`worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Base main: 5d318ba7f4a2e9122596464bc1573449ae78a9a3.

Do not duplicate an all-d CI search on behalf of MR: the current MR
worker is NOT doing that search. CI_d alone already implies finite
colength of the full ideal; MR_d is a strictly stronger target.

Committed at 56a53574e6563b564277bbf45ff373e8211631f2:
`research/general-pq-carry-20260911/r8-maximal-rank-gpt-6-astra-pro-20260916.md`.
Conditional on CI_d, the first added row R_(3d-1) has dual multiplication
ranks in source weights i and 2d(d-3)+1-i. Thus only source weights
0 through d(d-3) need checking. A single central injective map implies
all lower maps IF the specified q_1 powers into the central component
are injective; that extra hypothesis is automatic at d=4, not asserted
for all d.

Committed at 816be0393191fd994990846d866043ac39a66ce7:
`research/general-pq-carry-20260911/r8-maximal-rank-d4-certificate-20260916.md`.
Both actual d4 rows have maximal rank in EVERY weight, certified by
one 20x20 original Macaulay determinant at weight 15 (R_11) and one
18x18 original minor at weight 14 (R_12). Modulo 30071 at sqrt(12)=14122,
the specified minors are 25687 and 28394. They prove nonzero exact
quadratic-field minors and therefore cover BOTH characteristic-zero
roots. Lengths: 90 -> 70 -> 66; images have lengths 20 and 4.

The independent checker constructs the original E, verifies every
non-residual coefficient, and runs in under one second in the current
environment. Its final version will accompany the note on this same
branch. No generic-form assumption or free-coordinate localization is
used. FIRST GAP: no uniform-in-d nonvanishing of the remaining minors.
