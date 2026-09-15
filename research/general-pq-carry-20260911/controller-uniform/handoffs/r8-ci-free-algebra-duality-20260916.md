# Handoff: R8 CI to finite-colength, Fitting, apolarity and MR lanes

**AUTHOR PROOF**, unreviewed. Characteristic zero, exact corrected R5
GGV rows, every d>=4, BOTH leading roots and ALL coefficient-zero strata.
Source branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
First continuation commit: a53f08e659ec84c1ed8af7219dc3084cb8f257b9.
Source note: r8-ci-free-cover-gpt-6-astra-pro-20260916.md, Sections 1-4.
Checker: check_r8_ci_free_cover.py (169 PASS, 2.689 s; 58-second cap).

Put n=d-2, a=floor(2d/3), m=n-a and B=K[q_1,...,q_a]. The ACTUAL rows

    P_d=(R_(2d), R_(3(a+1)), ..., R_(3n)) subset J_d

are a monic Groebner complete intersection OVER B. Set M=3d^2+1,
C=16d^2+4; give low q_i weight zero and each high variable of natural
index i weight C*i-M-i^2 (c has index d), then break ties by a monomial
order. The leading monomials are exactly c^2,q_(a+1)^3,...,q_n^3.
The scalar cubic units are cited from the prior R8 CI Theorem 2 and the
ten-generator sharp-cube handoff, not reclaimed. The simultaneous
GLOBAL order and its consequences below are the new results.

U_d=R/P_d is an ACTUAL FREE B-algebra, basis c^epsilon prod q_r^alpha_r,
epsilon<2, alpha_r<3, rank D=2*3^m. Every fiber has that length.
Its monic division terminates and is confluent without extra relations.
Unlike a free covering module, no commutator-closure correction is needed.

Let Omega=c prod q_r^2. Coefficient of Omega in normal form defines a
perfect B-pairing. In complementary bases its Gram determinant is 1;
in the same basis it is +/-1. No polynomial denominator is inverted.
For each of the a remaining PREFIX rows form M_e=mult(NF(R_e)) on U_d.
Then [M_e] is an exact D by aD presentation of R/J_d over B.

At EVERY geometric base point x, (R/J_d)_x is nonzero iff there exists

    M_e(x)*v=0 for ALL remaining e, with v_Omega=1.

This normalization loses no fiber: choose a functional on the quotient
sending its unit to 1 and use the perfect pairing. ALL nonzero low
support is covered by the a exact systems (q_i-1,v_Omega-1,M_e*v),
i=1,...,a. Full CI_d is equivalent to all those ideals being unit.
That last unit assertion remains OPEN. Finite free over B is NOT
Artinian over K. A same-degree nonzero-tail control in Section 4 refutes
automatic closure from this structure alone. B16 is not marked closed.

Checks retain all free coefficients at d=4..7, both embeddings and the
d=12 split algebra, zero/dense-low fibers through d=13, original-square
identities, every selected overlap, polynomial pairing and remaining
operator checks. No rational Groebner search or independent review.
