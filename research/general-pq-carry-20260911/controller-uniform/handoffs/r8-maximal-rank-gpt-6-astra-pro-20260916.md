# R8-2 handoff: maximal rank and the CI consumer

**Hypotheses/status.** Canonical corrected normalized GGV residuals,
all free coefficients and zero strata retained, both leading roots,
both c=mu_3 strata. All new statements are AUTHOR PROOF, not independently
reviewed. Uniform CI_d and MR_d are not established by this delivery.

Consumers: R8-1/CI, R7 finite-colength, R8 maximal-rank controller,
R7 apolarity/Hilbert lanes. No geometric-connection result is claimed.

Intended branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
No remote commit: the exposed GitHub actions were read-only. This handoff
is supplied as a complete plaintext file for the fallback delivery.
Observed main: `6b6dafcc3baa6173eafed4ac63af519394ca773e`.

Companion note:
`research/general-pq-carry-20260911/r8-resj-maximal-rank-gpt-6-astra-pro-20260916.md`.
Checker:
`research/general-pq-carry-20260911/check_r8_resj_maximal_rank.py`.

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

The completed run is 79 PASS / zero failures in 23.884 seconds external wall time. Applying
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

The existing R6 global-connection handoff supplies no missing maximal-rank
lemma and is not reproved here. The first remaining gap is uniform
nonvanishing of the canonical tail Macaulay minors (section 10), not a
missing finite-system specification. No B16 or unrestricted JC2 closure
is claimed.
