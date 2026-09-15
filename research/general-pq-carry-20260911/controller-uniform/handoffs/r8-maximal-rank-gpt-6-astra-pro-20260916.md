# R8-2 handoff: maximal rank and the CI consumer

**Hypotheses/status.** Canonical corrected normalized GGV residuals,
all free coefficients and zero strata retained, both leading roots,
both c=mu_3 strata. All new statements are AUTHOR PROOF, not independently
reviewed. Uniform CI_d and MR_d are not established by this delivery.

Consumers: R8-1/CI, R7 finite-colength, R8 maximal-rank controller,
R7 apolarity/Hilbert lanes. No geometric-connection result is claimed.

Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Latest incorporated main: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
The earlier publication base was `4a98d94ac3fbdbed7f4b4995c687e3870386e9bc`.
Existing worker tip `b2fdd1753cd6db48f1065bae09cf5f3b3f96b9ce` was
preserved in merge `516c571ebaa10f6175f3b0e04bd07a9ee2ab087d`.
Concurrent fallback-recovery commits through
`1e041f1b0d44a96870530a41b6586a918b2c01d2` are also retained, including
the original checker log. The published checker restores only the nine
comment/docstring lines omitted by that recovery; its executable code
is identical. The note is reflowed below 400 lines, with updated
provenance and citations, without changing its mathematical arguments.

This is the supplemental flat-prefix/MR_5 package, delivered through
the GitHub connector. The previous plaintext fallback was not a push.

Existing R8 handoff:
`controller-uniform/handoffs/r8-maximal-rank-to-ci-apolarity-20260916.md`.
Its MR_4 certificate, first-defect theorem, finite rank contract and
final-series/stepwise counterexample remain intact. They are credited
as prior work; the main R7 structure review is not a review of this
new package. Uniform MR and CI remain OPEN here.

Companion note:
`research/general-pq-carry-20260911/r8-resj-maximal-rank-gpt-6-astra-pro-20260916.md`.
Checker:
`research/general-pq-carry-20260911/check_r8_resj_maximal_rank.py`.

Latest-main cross-reference: `r7-prefix-model-astra-20260915.md`,
Propositions 1-2, also supplies the CI-alone consequence and exact CI_5.
Those results are credited as prior; the MR_5 tail maps and flat-prefix
lifting theorem are the supplemental contribution here.

## CI can consume this immediately

Assuming CI_d, its socle weight is S=d(2d-3). Since
(d-1)(2d-1)=S+1, the conditional uniform certificate is

    b^(d-1) in (R_(2d),...,R_(3d-2)).

In particular CI_d ALONE gives origin support and the residual radical
conclusion; MR is not needed for that implication. This is not a fixed
b-exponent, and no all-d cofactor formula is asserted.

The formal CI Hilbert product has the exact factorization

    (1-t^(3d-1)) P_d(t)=(1-t^(d-1))*[3d-1 choose d]_t.

Its cyclotomic exponents are all zero or one (proof in section 3), but
this is not an identification of the actual CI ring with a cohomology
ring or proof of any Lefschetz map.

## Maximal-rank data can be lifted, not just labelled modular

The flat-prefix theorem in section 4 proves: a special-fiber CI followed
by maximal-rank homogeneous multiplication maps has the same Hilbert
functions and maximal ranks over the characteristic-zero fraction field.
It requires a good coefficient place and a COMPLETE stopping window.
Generic/special equality is proved inductively; an arbitrary modular
rank deficiency is not being lifted.

The checker reproduces MR_4 exactly over Q(sqrt(12)), then proves MR_5
via full Macaulay matrices at BOTH roots 3131,26940 modulo 30071.
It verifies every weight through the CI stopping windows 21..24 (d4)
and 36..40 (d5). Tail dimensions removed:

    d4: 90 -> 70 -> 66       (20,4)
    d5: 572 -> 406 -> 359 -> 338  (166,47,21).

Publication replay: 79 PASS / zero failures, 23.238 seconds internally;
the prior run took 23.884 seconds external wall time. Applying
the same theorem to the controller's stated d6,d7 stepwise records is
valid once their complete special-fiber conditions are certified; this
checker does NOT replay those larger full systems.

## Three shortcuts now have explicit obstructions

1. At d4 replace only R12 by q1*R11. The true CI, cutoff 14 and monomial
   dichotomy survive, but the last multiplication map is zero on a
   1 -> 7 pair of components, and length is 70 rather than 66. Therefore
   a socle bound plus monomial dichotomy cannot prove the fingerprint.
2. The inverse-polynomial surrogate h_(2d)=...=h_(3d-2)=0 is NOT uniformly
   a CI: it has nonzero c!=0 solutions for every d congruent to 7 mod10.
   At d7, Q=(1-z^2)(1-i*z^5) divides 1-z^20; all six inverse coefficients
   vanish. The ACTUAL GGV R14 at that coefficient point is nonzero at
   both leading roots, checked exactly. Do not import a Grassmannian
   comparison without a genuine isomorphism or appropriate deformation.
3. There is no direct surjective weight-preserving graded map from the
   d+1 coefficient ring (or its residual quotient) to the d ring:
   indecomposables have no weight-d generator in the former, but c_d
   gives one in the latter. More elaborate inductions remain possible.

The existing R7 global-connection handoff supplies no missing maximal-rank
lemma and is not reproved here. The first remaining gap is uniform
nonvanishing of the canonical tail Macaulay minors (section 10), not a
missing finite-system specification. No B16 or unrestricted JC2 closure
is claimed.

## Integrity and replay record

Published source Git blobs (complete UTF-8, compared with local hashes):

    checker: e7fb954885a91e60556377e745dcfbe5791eb455
    note:    5cf52f152b977f16dbf8e602a80421928834cdd3

Checker SHA-256:
`52c3553c4b8ba7b0c06d1e936d70a334960d8e580a747ec4e3c0b9679b92744a`.
No independent referee review or repository-wide gate is claimed.
