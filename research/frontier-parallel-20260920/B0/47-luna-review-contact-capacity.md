# Luna review: B0 weighted contact and capacity packets

20 September 2026. **PASS-WITH-SCOPE.**

Reviewed packets 34, 36, 39, 44, 45, and 46 at `origin/main=e575aa42`.

## Valid identities

Under the finite-etale generic-centre, clean tame local-cover, and cited
Suzuki--Gavrilov hypotheses, packet 34 gives

    lambda = D - mu + 1,
    lambda_0 = D - B,
    sum_(t != 0) lambda_t = B - mu + 1,

and hence `D >= B >= mu-1`. Packet 36 gives exact clean-centre saturation

    B=D=sum m_alpha*d_alpha,
    R_fin=sum kappa_alpha*d_alpha,
    n_fin=sum F_alpha*d_alpha,

not a universal statement at singular or non-generic contacts.

The target-side family in packet 39 attains the one-degree drop and is not a
Keller source. It blocks stronger deficits based only on degrees and one-place
target geometry.

The new generic translation floor is correct: outside finitely many centre
hyperplanes,

    d_alpha >= m'_alpha*r*(s-1),
    D >= (s-1)*(mu-1),

using the reviewed escape identity. Packets 45 and 46 correctly derive the
corresponding genus/toric necessary inequalities. The toric comparison is
non-strict in the minimal case `k=p=q=1`; a strict cross-factor improvement
requires at least two positive-bidegree factors.

## Strategic repair and boundary

The degree floor does not disprove `D<=mu-2`; it makes that upper bound a
potential contradiction if a same-source theorem proves it. The first live
bridge remains a literal RNS/source-global upper bound, or the reviewed
cross-factor adjunction sign/aggregate inequality forcing `R_fin=0`.

No packet closes B0 or JC2. The Suzuki--Gavrilov import and generic-centre
base-change hypotheses remain explicit dependencies.
