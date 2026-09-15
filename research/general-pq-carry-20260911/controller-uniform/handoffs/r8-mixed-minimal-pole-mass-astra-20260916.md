# R8-3 handoff: a new uniform one-contact exclusion

Status: AUTHOR PROOF, not independently reviewed. Full R8-3 remains OPEN.
Branch: worker/r8-mixed-full-residual-publication-astra-20260916.
Reconciled main: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

Note: ../../r8-mixed-minimal-pole-mass-astra-20260916.md
Checker: ../../check_r8_mixed_minimal_pole_mass.py

Exact new theorem: on the FULL corrected normalized scalar GGV system,
m=c=0, b!=0, k=ord_0 q>=2, one simple nonzero contact (h=1), the sector
s=2k-3 is EMPTY for EVERY k and both leading roots. S is the squarefree
simple-A location factor. No reality of locations is assumed; repetitions
at simple-A locations are included. No fixed-degree certificate is used.

The reviewed full-residual bound forces d=3k-2+v, 0<=v<=2. Maximal origin
vanishing forces N=theta y^(2k-2). Residue 1 at the S-roots gives
(y-1)^2 S'+[(theta-s)(y-1)+delta]S=theta y^(s+1).
A finite coefficient recurrence proves S is defined over Q(theta,delta).
A real monic odd-degree S cannot satisfy this equation with theta<0.
The contact and full-residual equations make negative conjugation real
for v=0 and v=1 (including a repeated S-root), and for v=2 unless theta
is an integer. The positive-integer case is excluded by an explicit
strictly positive alternating residue sum, uniformly in the integer.

Consequently every surviving h=1,m=0 full solution must have s>=2k-2.
The remaining numerator N/y^(2k-2) is then nonconstant: that is the next
gap, not covered by the theorem. Arbitrary h>=2 and m!=0 remain open.

Checker: 62 PASS, 0 FAIL in 2.676 s; optimized replay 3.067 s, same 62
checks. Original-square and independent-jet identities are computed from
definitions. Negative-theta complex-S and even-degree-S controls survive;
there is no positivity argument before field descent. No rational Groebner
basis, repository-wide gate, independent review, or B16 promotion claimed.

The earlier CRT controls are not repeated or contradicted: they fail the
reviewed full-equation degree bound. The global-connection lane's A/b
rational descent and square-class theorem are not used or reproved.
Consumers: the R8-3 full-residual lane, R7 global-connection lane, T9
profile enumeration, and the finite-colength/CI lanes as a sector cut.
