# R8-3 infinity reconstruction handoff

Status: AUTHOR PROOF, unreviewed. Terminal arbitrary mixed exclusion OPEN.
Branch: worker/r8-mixed-infinity-residual-astra-20260916.
Base: 3b80f6043e1b773409d6b051af81a9a51c19f815, preserving the publication
lane's minimal-pole-mass and h=2 boundary work and main 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

Hypotheses: full corrected scalar GGV system, c=0, q monic degree d>=2,
m=q(0), reconstructed A=(q^2-2mq+4by)/(4R), R=1-2yT,
T=theta/y+O(y^-2), 3theta^2=d. The target additionally requires d>=4,
b!=0, polynomial A and all marked IC. Both leading roots and m strata,
including q_2=0, are retained.

New theorem: a fixed rational T admits at most one monic polynomial
q and constants m,b with the FULL reconstructed residual zero, even
allowing rational A. It now includes m!=0, which [GC]'s First gap leaves.
An explicit infinity recursion reconstructs q,m,b,A over T's coefficient
field. This is uniqueness/field descent, NOT arbitrary-T nonexistence.

With tau(t)=T(1/t)/t and r=1-2theta, define u(0)=w(0)=1,
t u'=(2d-6tau^2)u, w^2=(1-2tau)u/r. Then
q=sum_(n=0)^(d-1)w_n y^(d-n)-theta*w_d/r, m=q(0).
The constant full-F row reconstructs b by its nonzero pivot -theta/r.
The remaining complete tests are q'(0)=0, b!=0, D|(q^2-2mq+4by),
and the WHOLE original E=0, D=P-2yN, T=N/P.

Both-stratum contact consequence: -2bS/(3N) is a square in K[y]/(H),
including nonreduced H, with norm (-2b/3)^h Res(H,S)/Res(H,N) a K-square.
No generic-nonsquare-to-every-specialization inference is made.

Files: ../../r8-mixed-infinity-rigidity-astra-20260916.md and
../../check_r8_mixed_infinity_rigidity_astra.py.
Publication replay: 167 PASS, 0 FAIL, 14.664 s. Original-square high-row
elimination is independent of the infinity recursion. The genuine d=3
m!=0,q_2=0,b=0 family survives. d=11 checks are F_101 regressions only.
No rational Groebner basis, independent referee, or repository gate.
Consumers: global-connection (both-stratum descent), R8-3 (fixed-T tests),
T9 (deterministic coefficient-field candidate, not a unit-ideal result).
First gap: exclude this candidate for EVERY admissible mixed rational T.
