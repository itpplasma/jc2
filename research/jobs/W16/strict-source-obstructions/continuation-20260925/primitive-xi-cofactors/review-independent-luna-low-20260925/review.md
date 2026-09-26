VERDICT: PASS
REVIEWED SCOPE:
Frozen selected-chart strict W16 carrier in `result.md`: reduction of the exact Jacobian Bézout pair for `P_t,Q_t` over `C(s)[t]`, degree bounds, derivative syzygy/cross identities, and the claimed absence of a contradiction from clearing denominators at roots of `r`. No chart-admission or JC2 inference reviewed as a theorem.

FIRST BAD BRIDGE: none

EVIDENCE:
- Provenance: `freeze.json` pins base `c28e70631f0bd829a25459084fdcfc0bed6885ff` and frozen head `7e1db32b30944d129a72fed76bbfc66fb66c661d`; both resolve as commits. SHA-256 of `result.md` is `4a5c1a56ca69475d0c4a3c26a2a0a1de4192d3e5659abad16c497662a62a020c`, matching the freeze. `candidate.patch` hashes to `64560d7fcd36d947bd0370eb4e60a58237c2597acc8e7dcdbdeb6192eaa91cf6`, also matching. All seven listed input hashes match files read from the frozen head. The packet does not claim a fresh prior review.
- From `J=P_s Q_t-P_t Q_s=kappa`, the displayed cofactors `(-Q_s/kappa,P_s/kappa)` give an exact identity. Since a common factor of `P_t,Q_t` in `C(s)[t]` would divide 1, they are coprime. For nonconstant degrees `m=p-1,n=q-1`, Euclidean theory gives one unique representative with `deg u<n, deg v<m`; uniqueness follows because a difference is `(K Q_t,-K P_t)`, and the strict degree bounds force `K=0`. The setup has `p,q>=2`, so both degrees are positive and the ordinary reduced bounds apply.
- Dividing `Q_s=H Q_t+R_Q` yields `deg R_Q<q-1`; the quotient has degree at most one since `deg_t Q_s<=q`. Substitution into the Jacobian gives exactly `u=-R_Q/kappa`, `v=(P_s-H P_t)/kappa`. The top coefficients are `a0=alpha r^h`, `b0=beta r^k`; hence `H_1=b0'/(q b0)=r'/(d r)`. The possible `t^p` term of `P_s-H P_t` cancels because `a0'/a0=h r'/r=p r'/(d r)`. Thus `deg v<=p-1`. If it were exactly `p-1`, `vQ_t` would have degree `p+q-2`, while `uP_t` has degree at most `p+q-3`; their sum could not equal 1. This proves `deg v<=p-2`, including the cases where the actual degrees are smaller.
- Equations (5) are the direct difference between the original and reduced cofactors, and their correction is the syzygy `(H Q_t,-H P_t)/kappa`. Differentiating the constant identity with respect to `s` gives `P_ss Q_t+P_s Q_st-P_st Q_s-P_t Q_ss=0`; differentiating with respect to `t` gives `P_st Q_t+P_s Q_tt-P_tt Q_s-P_t Q_st=0`. Signs and mixed derivatives agree with the stated rows. These are consequences of `J=kappa`.
- Division in the two long-division coefficients uses `q b0=q beta r^k`; after forming `H`, the coefficients of `u,v` use at most one further such division. A common denominator supported on `r=0` exists (the stated upper bound `b0^2` is safe). For a reduced denominator its zeros remain a subset of `r`'s roots. At such a root both `a0,b0` vanish, so the specialized global degrees drop. Clearing gives (8), whose evaluation is `0=0`; it gives no contradiction. The original polynomial Jacobian still specializes to `kappa`, so no common affine root of the two specialized derivatives exists. Its fiberwise Euclidean pair may have the smaller specialized degree bounds and need not be the specialization of the generic reduced pair. Unit content of `Xi` rules out exactly-one-output-zero fibres by the cited content result, but does not imply `r` has no roots; with both leading coefficients zero, the specialization gap remains.
- The result explicitly leaves all convolution, exact Jacobian/cross-Jacobian, and literal membership rows coupled and claims only that this proposed denominator/pole obstruction fails. Its suffix does not claim existence of a pair, selected-chart admission, or survival of the full system.

REPLACEMENT ARGUMENT: none

CONDITIONAL SUFFIX THAT SURVIVES:
The reduced Bezout construction and bounds are exact over `C(s)[t]`. Its poles are supported on roots of `r`; at those points the cleared identity specializes trivially because both global degrees drop. No pole contradiction follows from this calculation alone. The full coupled equations remain uneliminated.

UNNECESSARY DEPENDENCIES:
The primitive-`Xi` content hypothesis is not needed for the generic reduced-pair computation or for the `0=0` specialization calculation; it only narrows the possible fibre types and still does not exclude roots of `r`.

NON-CLAIMS:
No exact pair is constructed or excluded. The conclusion is not that the full strict system survives or is consistent. No selected-chart source admission, transfer, integrality, W16, or JC2 conclusion follows.

REOPENING CONDITION:
Supply a same-pair consequence of the complete convolution, all Jacobian/cross-Jacobian identities, and every literal membership row that controls the reduced cofactor specialization or pole order at a root of `r` and contradicts the fiberwise Bézout identity; alternatively provide a complete exact pair satisfying the whole system.
