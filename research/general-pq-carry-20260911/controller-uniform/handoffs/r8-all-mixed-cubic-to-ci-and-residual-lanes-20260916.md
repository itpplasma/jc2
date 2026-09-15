# R8-4 handoff: all mixed cubic coefficients, not just repeated indices

**Scope.** Characteristic zero, d>=4, theta=+-sqrt(d/3), both leading
roots, m=mu3=0 in the cubic calculation. Free coefficients remain complex.
**AUTHOR PROOF, unreviewed.** This is not CI_d or full bc!=0 closure.

Branch: `worker/r8-bc-many-point-gpt-6-astra-pro-20260916`.
Proof commit: `08f5270a054d2206bac95db2a2da759b8a358d50`.
Checker commit: `50e031ebdf0642d80707d9a0e932385b47063180`.
Main read: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
Consumers: CI, finite-colength, MR, Fitting-support and coefficient-space
lanes. The existing CI repeated-index theorem and its growing regular
prefix are cited, not duplicated.

NEW: the symmetric scalar kernel N_rst in the CI note, equation (2),
is STRICTLY POSITIVE for all independent 1<=r,s,t<=d-2, at both roots.
This includes triples with all three indices different.

Write C=12theta^2-6theta. The explicit numerator H satisfies

    N_rst=3rst H/[2(C-r)(C-s)(C-t)(C-r-s)(C-r-t)(C-s-t)],
    H(r,s,t)>=H(d-2,d-2,d-2)
      =8(3theta^2-3theta+2)^2(15theta^2-12theta+1)>0.

The all-degree proof shows that each partial derivative of H is negative
on the WHOLE real index cube. It reduces to four corners, each with
explicit positive polynomial certificates on theta>=1 and theta<=-1.
No integer-degree scan, parameter specialization or genericity argument
proves the universal claim. The source-free calculation and actual cubic
window retain precisely the inherited source scope.

Useful bound:

    N_rst>=12rst(3theta^2-3theta+2)^2(15theta^2-12theta+1)/C^6.

For nonnegative real u, the cubic at weight e is nonzero exactly when e
is the sum of three active indices. The same holds after a common
weighted phase p_r=h^r u_r. This does NOT prove any maximal-rank minor,
positive definiteness, or nonvanishing at unrestricted complex inputs.

Note: r8-mixed-cubic-kernel-gpt-6-astra-pro-20260916.md
Checker: check_r8_mixed_cubic_kernel.py; replay 30 PASS, 0 FAIL, 0.547 s.
Its independent oracle extracts XYZ from the original GGV square using
weighted Euler differentiation, rather than assuming the kernel formula.
All three bracket controls pass. Four chart controls are scope-only.
No independent referee, repository-wide gate or status promotion.

FIRST GAP: control the higher ordinary-degree terms of the ACTUAL tails
uniformly in d and prevent complex cancellation. Individual
noncommutative word positivity is false; permutation averaging cannot be
skipped. The general m!=0 sector is not removed.
