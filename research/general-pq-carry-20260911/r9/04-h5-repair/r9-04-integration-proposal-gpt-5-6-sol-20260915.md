# R9-04 integration proposal — H5 A/B repaired two-row dual

**Worker result status: AUTHOR PROOF; independent review required before repository promotion.**

Branch: `worker/r9-04-h5-repair-20260915`
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`

Do not edit shared dashboards or gates from this worker branch. This file is the handoff to the coordinator/reviewer.

## Proposed mathematical integration

Review the terminal proof

`research/general-pq-carry-20260911/r9/04-h5-repair/r9-04-terminal-h5-ab-exclusion-gpt-5-6-sol-20260915.md`.

If the review passes, register the result at exactly this scope:

> Under the reviewed literal-H5 marked-support/common-H hypotheses, the exact two-endpoint system has no nonzero-source solution on A (`n=4m-1`) or B (`2n=5m-1`). Combined with the already reviewed family-C exclusion and the reviewed H9 family classification, the H5 fixed-shape mission is closed at the inherited conditional scope.

Do NOT promote unrestricted H9, H10 or JC2 from this lane.

## Load-bearing author-proof files

1. `r9-04-original-plane-row-transfer-gpt-5-6-sol-20260915.md`
   - derives the finite and polar row transforms from original plane monomials;
   - proves `D3-E=I-1`;
   - removes dependence on either disputed transfer formula.

2. `r9-04-same-global-mode-order-link-gpt-5-6-sol-20260915.md`
   - proves finite and polar complete modes are expansions of the SAME algebraic `C F^alpha`;
   - proves polar order is twice finite order;
   - collapses all nonlinear products at fixed total order.

3. `r9-04-complete-mode-quotient-dual-gpt-5-6-sol-20260915.md`
   - classifies polar homogeneous modes and parity;
   - repairs the omitted cubic `(1+X)Q1^3` term;
   - proves the next even mode misses the selected coordinate;
   - constructs `Lambda(a0,a3)=a3-h3*a0`.

4. `r9-04-finite-source-column-gpt-5-6-sol-20260915.md`
   - derives the finite source ODE directly from the original plane Jacobian;
   - derives `H^K R` and quartic degree;
   - proves the first inhomogeneous coefficient is `-kappa/9`.

5. `r9-04-terminal-h5-ab-exclusion-gpt-5-6-sol-20260915.md`
   - assembles the common-row contradiction;
   - checks family arithmetic/intersections;
   - composes with reviewed family C at the exact review scope.

6. `r9-04-positive-lag-two-row-theorem-gpt-5-6-sol-20260915.md`
   - reusable H10 consumer with explicit applicability contract and fallback;
   - no H5-specific data are silently generalized.

## Executable controls

- `check_r9_04_h5_repair_original_plane.py`
  - worker run: 11,889 exact checks in 10.5 s;
  - no rational Groebner basis, no floating point;
  - starts from original plane monomials.

- `check_r9_04_h5_family_dual_regressions.py`
  - exact smallest-family controls: `(2,7)` for both A quadratic roots and `(3,7)` for B;
  - confirms the dual source value `-kappa/9` in each fixed case.

The failed brute-force expansion attempt is preserved separately and is not evidence.

## Required independent review checklist

A reviewer should independently verify, in this order:

1. **Original-row transfer.** Recompute from `x^a y^b=u^a t^(2a-b)` that the polar reversal uses the full factor `(1+X)^(v+D)`, and check both selected row indices.

2. **Same-global-mode linkage.** Verify that a single algebraic mode `C F^alpha` gives finite order `d=3n-3m alpha` and polar order `2d`; reject any argument that chooses endpoint scalars independently.

3. **All nonlinear products.** Verify the exponent sum giving one complete direction at fixed total order and that arbitrarily early modes feed source order only through the aggregate scalar C.

4. **R9 cubic repair.** Independently expand the deficit-three primary term and confirm that the `f1^3` summand becomes `(1+X)Q1^3`, contributing the top `A1^3` term.

5. **Secondary/later/source separation.** Check `X^2Q1` has degree at most three after stripping `X^(2E)`, while the selected residual slot is `X^4`; check direct polar source starts at `I` and selected coordinate is `I-1`.

6. **Finite source ODE.** Recompute the finite chart determinant, the `tau` source `-kappa tau`, the coefficient equation `3R'-2(H'/H)R=kappa`, polynomial/quartic conclusion, and `-kappa/9` coefficient.

7. **Dual contradiction.** Verify finite coordinates are `(r4+C,(r4+C)h3-kappa/9)` while polar coordinates lie in the span `(1,h3)` through the selected order.

8. **Scope.** Compare the terminal composition against the independent H9 review `r3-h9-universal-pole-lemma-astra-opus-3.md`, the independent family-C review, and the independent R6 two-endpoint review. Confirm no unsupported positive-defect theorem is imported.

9. **Zero strata / roots.** Confirm there is no division by `r4`, `A1`, beta, b or a root difference, and both A conjugates remain.

10. **Controls.** Run both new checkers under the repository time cap and replay the false mod-three and full-contact hostile controls conceptually against the proof hypotheses.

## Suggested review verdicts

- **PASS / CONDITIONAL-PASS:** if all ten items verify. Register A/B at the inherited literal-H5 conditional scope and then compose family C.
- **FAIL:** identify the FIRST exact failed equality or missing hypothesis, not a generic concern. The likely fallback is the block-dual construction in the positive-lag theorem: stack the next common row(s), compute the complete nuisance image exactly, and find a source-separating dual.

## Git-history integration

This worker branch deliberately contains many OPEN checkpoint commits and one early checkpoint whose commit trailer predated reading the repository preamble. Do not cherry-pick checkpoint noise individually. After mathematical review, prefer a reviewed squash/integration of the final R9-04 files or cherry-pick only the final substantive file states according to coordinator policy.

No main/max/dashboard write is requested from this worker.
