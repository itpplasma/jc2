# Sole-active R7 bypass search: CAP does not close the one-cycle slice

**Disposition: exact no-go for the positive-\(xy\) capacity route at its reviewed scope.** The reviewed CAP identity is a same-source global invariant and retains every positive-\(xy\) missing prime, including index-one omissions. On the frozen one-cycle sole-active predicate, however, it supplies neither an upper bound nor a based relation. It therefore does not exclude the residual or bypass Row8c by itself.

## Frozen source slice

Fix the actual source, finite normalizer, and complete reduced support from `R7_SOLE_ACTIVE_SINGLE_CYCLE_MARKING_SCOPE` at base `89c38626386f21f571971dd9279c9006487d414e`. Preserve all inactive components and fixed labels. The predicate gives one ramified missing prime over the sole active component \(W\), with \((e,f)=(e,1)\), and allows index-one missing primes over both \(W\) and every inactive component. Its root-capacity consequence is at most one distinct nonzero leading root on an original positive-pole D0 chart. The surviving one-root equality case has no supplied GI-visible face and no based connector generation.

## Candidate invariant tested

The reviewed CAP theorem for the same original Keller pair is

\[
C(P)=W(P)-\deg P(x,0)-\deg P(0,y)
=\sum_{Z\,\mathrm{missing},\ v_Z(xy)>0}
 v_Z(xy) f_Z n_P(\operatorname{image}Z)\ge 0.
\]

This is genuinely global over the positive-\(xy\) boundary sector. It preserves all terms in that sector, not merely the D0 chart, and the source proof identifies those terms with actual missing primes of the same normalizer. The independent review passes the identity at this scope.

The identity does not yield a contradiction from the frozen R7 data:

1. It has no source-independent upper bound on \(C(P)\). The checked one-root D0 leading face is compatible with the finite support calibration \(C(P)=8\); the review explicitly warns that the calibration is not a Keller source, so it is only a ledger control, not a counterexample or source witness.
2. Terms with \(v_Z(xy)\le 0\) are outside CAP. Sole activity says nothing that removes those active primes. Even a bound on \(C(P)\) would not control them without a further same-source theorem.
3. CAP is a scalar valuation sum. It records neither the complete based meridian frame nor connector words, and it cannot identify the fixed letters prime-by-prime at singular values. Thus it cannot supply the missing full-complement generation relation.
4. The root-capacity theorem bridges a second root to a second ramified missing prime only when that root is produced on the original chart. The missing GI-visible face is precisely one such producer; the one-root equality data do not imply it.

Accordingly, the proposed CAP bypass reduces to at least one still-missing input: either (a) same-source admission of the residual chart to the reviewed GI-visible face, which yields the forbidden second root, or (b) an additional global theorem bounding/excluding the uncovered valuation sectors and, for a group-theoretic route, supplying the actual complete based generation data. The CAP identity alone provides neither.

## Exact conclusion and scope

This is a no-go for CAP as a stand-alone bypass, not a theorem that every possible independent global invariant must reduce to Row8c. It does not discard inactive support, fixed labels, or index-one omissions; it does not treat the known finite support calibration as a Keller source; and it does not assert a source witness for the equality slice. The R7 sole-active residual and multiple-active contracts remain open. No parent state is promoted or edited.

## Pinned inputs

- Frozen base: `89c38626386f21f571971dd9279c9006487d414e`.
- Single-cycle marking result and its scoped Luna review: `research/jobs/COVERING_GLOBAL/r7-support/sole-active-marks/`.
- CAP proof/review: `research/coord-20260924/row8c-global-active-support/{proof.md,review-luna-low/review.md}`; nested freeze identifies its earlier authoring base and patch.
- Original target: `docs/target.md`.
