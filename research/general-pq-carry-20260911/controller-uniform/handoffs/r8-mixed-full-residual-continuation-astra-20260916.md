# R8-3 continuation handoff: new exclusion theorems, not delivery metadata

Branch: worker/r8-mixed-full-residual-publication-astra-20260916.
Main reconciled: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Status: AUTHOR PROOF at the stated sectors; full R8-3 remains OPEN.

1. Uniform new sector (commit b85fc2feaebdc6710f4be9a9b863f0fcc3b6bb20):
FULL corrected scalar system over C, m=c=0, b!=0, k=ord_0 q>=2, one
simple contact (h=1), s=2k-3 simple-A locations. This is EMPTY for every
k, every degree, both leading roots and all initial noncontact
multiplicities. No reality of locations and no low-degree certificates
are assumed. Proof: full E bounds give d=3k-2,3k-1,3k; a negative-
conjugate coefficient-field argument excludes all irrational branches;
an explicit alternating-residue positivity proof excludes every remaining
positive-integer root. Repetitions at a simple-A location are included.

Note: ../../r8-mixed-minimal-pole-mass-astra-20260916.md
Checker: ../../check_r8_mixed_minimal_pole_mass.py
Checks: 62 PASS, 0 FAIL in 2.676 s; python -O, 3.067 s.
New remaining bound: h=1,m=0 requires s>=2k-2.

2. New d=9 boundary certificate: FULL system, m=c=0, b!=0, h=2,s=0.
The full degree bound forces k=2 and five simple regular noncontacts,
then q=H W/[theta(2theta-1)]. The contact congruence and one exact source
row give a nonzero univariate resultant for two distinct contacts and
29515 theta/4608 for a double contact. Both leading roots survive until
the contradiction. The independent Sylvester determinant matches the
resultant. Together with the supplied d<=8 certificates this excludes
h=2,s=0 for every degree; those low-degree inputs were not rerun here.

Note: ../../r8-mixed-h2-boundary-astra-20260916.md
Checker: ../../check_r8_mixed_h2_boundary.py
Checks: 29 PASS, 0 FAIL in 0.360 s; python -O, 0.352 s.
An initial checker implementation extracted a coefficient before
expanding N; that extraction was corrected. No proof formula changed.

Reusable equality lemma (second note section 1): if the reviewed bound
d<=5h+2s-k+1 is sharp, J is squarefree and
W=theta(2theta-1)y^(2k-2)J, q=y^(2-k)H W/[theta(2theta-1)].
This is a full-equation consequence, not a property of CRT relaxations.

FIRST GAP: excess pole mass h=1,s>=2k-2; general h>=2 with simple-A
locations (or larger contact mass); and m!=0. No arbitrary-sector,
(C_d), (Res_j), or B16 promotion. No independent referee or repository-
wide gate has been claimed. Main/max and other workers were not written.
Global-connection rational descent and finite-colength work were not
duplicated. Consumers: R8-3, global-connection, T9 profile enumeration,
and CI/finite-colength sector cuts.
