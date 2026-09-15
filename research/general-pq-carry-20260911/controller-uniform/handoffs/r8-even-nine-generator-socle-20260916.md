# R8 MR to central-CI, Fitting and apolarity: all-even nine-generator theorem

AUTHOR PROOF, not independently reviewed. Canonical corrected R5 residuals,
every d=2s>=4, both roots, all coordinate-zero and c strata retained.
Source branch: worker/r8-maximal-rank-gpt-6-astra-pro-20260916.
Source note: r8-even-central-socle-gpt-6-astra-pro-20260916.md.
Checker: check_r8_even_socle.py, 43 PASS, 1.246 seconds.

Consumes, without reclaiming, the CI lane's length-ten half-index section
and actual central free B-algebra. The NEW canonical tail computation is

 R_(6s) = gamma_s*u^6 mod (R_(4s),R_(5s), all q_i with i!=s),
 gamma_s != 0 at EVERY integer s>=2 and BOTH roots.

For s>=3, gamma has a displayed degree-15 numerator P(theta).
An explicit Bezout identity modulo 5 shows gcd(P,X^25-X)=1, so P has
NO rational or quadratic algebraic root. This proves all-s nonvanishing,
not just a modular-rank sample. The corrected s=2 low jet is separate.

The FULL central section is exactly

 K[u,z]/(z^2+ell*u^2*z+beta*u^4, u^3*z, u^6), beta!=0.

It has length NINE, socle weights 4s and 5s, and the explicit minimal
inverse pair U^[5]-beta*U*Z^[2], U^[2]*Z-ell*Z^[2]. All tail maps on
this section have maximal rank: precisely R_(6s) removes one dimension.

With B=K[q_i:i!=s] (c excluded), the ACTUAL full R/I is minimally generated
by 1,u,...,u^5,z,u*z,u^2*z over B. Proof: the coefficient of u^6 in the
actual central-free normal form of R_(6s) is the scalar gamma_s by natural
weights. Eliminate that basis entry using a scalar pivot. Reduction mod
B_+ proves nine is minimal. This is not a B-freeness assertion.

The existing exact ten-row presentation can be reduced to NINE rows by
Schur elimination of the column R_(6s)*1 at its scalar u^6 entry.
No free-parameter inversion or new commutator-closure assumption is needed.

FIRST GAP: the resulting B-support can still be non-origin. Neither full
CI_d/MR_d nor B16 follows solely from this section or finite B-generation.
No proof status promotion or repository-wide gate has been claimed.
