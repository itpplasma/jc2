# Independent review: W16 first-forcing continuation

**VERDICT: PASS WITH SCOPE.** The continuation correctly identifies an exactness-passing profile and keeps the full fixed-profile nonzero-Jacobian system open. It does not infer impossibility from the absence of a certificate and makes no promotion beyond this one degree/profile tuple.

## Freeze and provenance

- Declared base `638e6689db33b17fec5a14e9947e5e32feec6b5d` exists; it is an ancestor of the current checkout `5dbb226b9f7143bef11317388d5f2f844c87bd3f`. The working tree is dirty/untracked as declared, including unrelated changes.
- All nine frozen input paths in `freeze.json` match their recorded SHA-256 values, and the continuation `result.md` matches its frozen output hash, except `docs/proof-graph.yaml` (current SHA-256 differs).
- The graph mismatch is explained by the intervening commit `5dbb226b` (`Record reviewed W16 chart and exactness results`), descendant of the declared base. The W16 strict delayed exactness and exactness-passing profile context was added there. The continuation accurately reflects that committed update. The graph’s current bytes are not the exact frozen input, so this review records the discrepancy rather than treating it as a matching frozen hash.
- `docs/queue/w16.yaml` exactly matches the declared hash. `research/jobs/W16/strict-delayed/strict-tail-control/result.md` and its freeze match; this cited sibling system was added in the same intervening commit and is present in the current checkout.

## Mathematical audit

- The tuple is arithmetically consistent: for `d=2,h=2,k=3`, `p=dh=4`, `q=dk=6`, `L=hk-h-k=1`; with `delta=3`, `w=dL+1+delta=6`, `D=dhk-w=12-6=6`, and `N=D+delta=9` (also `d(h+k)-1=9`).
- For `R=s^3(s-1)` and `T^2=R`, direct differentiation gives `d(2T/s^2)= (2T/s^2)\{R\prime/(2R)-2/s\}ds = ds/T`, since `R\prime/R=3/s+1/(s-1)` and `T^2=R`. Thus the stated Kummer exactness primitive exists.
- The inherited first-forcing identity specializes to `X_9\prime=c_*/sqrt(R)` with nonzero constant `c_*`; the primitive above means that this relation itself is consistent with the profile. It does not construct the same polynomial pair.
- The continuation accurately points to the entire strict-tail-control system: all six coefficients of `B^2-A^3` below `z^6`, the complete `r=0..10` rows of both Jacobian/differential identities, and every membership row `H_j(P)` (`j=0..4`) and `H_j(Q)` (`j=0..6`). The displayed explicit array has `kappa=0` and is only a control after dropping the nonzero-J premise.
- The disposition is properly limited: no certificate found is reported as a scoped no-go on the present coefficient route, not as mathematical impossibility. It asserts neither exclusion nor existence for `kappa != 0`, and makes no claim about other profiles, chart admission, source integrality, W16, or JC2.

## Scope

The note’s mathematical claim passes within its stated profile and frozen source system. The kappa-nonzero fixed-profile compatibility problem remains open. No change to result, freeze, queue, graph, or parent status was made.
