# Registration queue: notes merged to main but not yet in the proof graph

Generated 15 September 2026 at the round-7/round-8 branch ingest, when 26
worker branches were merged into `main` (302 commits, 313 files).

**A note on `main` is not an accepted result.** Worker branches never touch
`docs/proof-graph.yaml` or `scripts/frozen-checks.yaml` by design, so merging a
lane's delivery makes its note and checker present without registering, freezing
or reviewing anything. Every note below is therefore UNREGISTERED: it has no
graph node, no frozen digest, and no status. None of them may be cited as PROVED
HERE, quoted as an input to another note, or formalized in `jc2-formal` (Gate F)
until its node exists and its files are frozen.

Unregistered notes: 152 of 152 merged.

Per note the controller must: read it, decide its evidence class, write a graph
node with `result` and `boundary`, run and freeze its checker, and record the
review. That is a review task, not a mechanical one, which is why this file is a
queue and not a patch.

## other (2)
- [ ] LITERATURE-FULL-AUDIT-20260915.md
- [ ] PROVENANCE-FULL-AUDIT-20260915.md

## r7-b16 (5)
- [ ] r7-b16-exact-source-slice-gpt-5-6-sol-20260915.md
- [ ] r7-b16-m0-half-descent-gpt-5-6-sol-20260915.md
- [ ] r7-b16-minimal-route-b-gpt-5-6-sol-20260915.md
- [ ] r7-b16-nb-support-gcd-gpt-5-6-sol-20260915.md
- [ ] r7-b16-scaling-quotient-gpt-5-6-sol-20260915.md

## r7-four (1)
- [ ] r7-four-section-uniform-20260915.md

## r7-ggv (8)
- [ ] r7-ggv-critical-orbit-budget-gpt-6-astra-pro-20260915.md
- [ ] r7-ggv-infinity-descent-gpt-6-astra-pro-20260915.md
- [ ] r7-ggv-infinity-rigidity-gpt-6-astra-pro-20260915.md
- [ ] r7-ggv-nonzero-m-dynamics-gpt-6-astra-pro-20260915.md
- [ ] r7-ggv-odd-critical-map-gpt-6-astra-pro-20260915.md
- [ ] r7-ggv-one-contact-two-simple-gpt-6-astra-pro-20260915.md
- [ ] r7-ggv-pole-mass-three-gpt-6-astra-pro-20260915.md
- [ ] r7-ggv-ramification-defect-gpt-6-astra-pro-20260915.md

## r7-h10 (11)
- [ ] r7-h10-all-kernel-rectification-covers-gpt-6-astra-pro-20260915.md
- [ ] r7-h10-biorder-descent-and-source-monomial-gpt-5-6-sol-20260915.md
- [ ] r7-h10-canonical-darboux-subfield-gpt-6-astra-pro-20260915.md
- [ ] r7-h10-canonical-subfield-and-polar-trace-gpt-6-astra-pro-20260915.md
- [ ] r7-h10-contact-publication-gpt-6-astra-pro-20260915.md
- [ ] r7-h10-critical-six-overlap-resonance-gpt-5-6-sol-20260915.md
- [ ] r7-h10-formal-source-termination-gpt-6-astra-pro-20260915.md
- [ ] r7-h10-full-marked-contact-lifts-gpt-6-astra-pro-20260915.md
- [ ] r7-h10-nonseparated-rational-obstruction-gpt-6-astra-pro-20260915.md
- [ ] r7-h10-rational-separated-rigidity-gpt-6-astra-pro-20260915.md
- [ ] r7-h10-two-ended-differential-laurent-normal-form-gpt-5-6-sol-20260915.md

## r7-jc2 (1)
- [ ] r7-jc2-bridge-joint-routing-gpt-5-6-sol-20260915.md

## r7-resj (6)
- [ ] r7-resj-current-five-invariants-gpt-6-astra-pro-20260915.md
- [ ] r7-resj-euler-current-structure-gpt-6-astra-pro-20260915.md
- [ ] r7-resj-high-section-structure-gpt-6-astra-pro-20260915.md
- [ ] r7-resj-hilbert-betti-completion-20260915.md
- [ ] r7-resj-hilbert-windows-gpt-6-astra-pro-20260915.md
- [ ] r7-resj-low-jet-structure-20260915.md

## r8-alpha1 (9)
- [ ] r8-alpha1-b8-zero-shift-gpt-6-astra-pro-20260916.md
- [ ] r8-alpha1-centralizer-rank-gpt-6-astra-pro-20260916.md
- [ ] r8-alpha1-complete-kernel-gpt-6-astra-pro-20260916.md
- [ ] r8-alpha1-gauge-slice-gpt-6-astra-pro-20260916.md
- [ ] r8-alpha1-label-repair-gpt-6-astra-pro-20260916.md
- [ ] r8-alpha1-long-prefix-control-gpt-6-astra-pro-20260916.md
- [ ] r8-alpha1-nonlinear-contraction-gpt-6-astra-pro-20260916.md
- [ ] r8-alpha1-quadratic-module-gpt-6-astra-pro-20260916.md
- [ ] r8-alpha1-sourced-lifting-b8-q1-gpt-6-astra-pro-20260916.md

## r8-assembly (9)
- [ ] r8-assembly-r2-arithmetic-contract-20260916.md
- [ ] r8-assembly-r2-common-power-20260916.md
- [ ] r8-assembly-r2-eigenform-20260916.md
- [ ] r8-assembly-r2-endpoint-ten-thirds-20260916.md
- [ ] r8-assembly-r2-ramified-obstruction-20260916.md
- [ ] r8-assembly-r2-small-corner-theorem-20260916.md
- [ ] r8-assembly-r2-small-ramified-endpoints-20260916.md
- [ ] r8-assembly-r2-starting-corner-20260916.md
- [ ] r8-assembly-uniform-coverage-20260916.md

## r8-b16 (2)
- [ ] r8-b16-gcd2-chi-pencil-astra-20260915.md
- [ ] r8-b16-gcd2-parity-astra-20260915.md

## r8-bc (21)
- [ ] r8-bc-active-proof-state-20260916.md
- [ ] r8-bc-complement-mason-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-cubic-off-shell-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-current-objectives-20260916.md
- [ ] r8-bc-dense-drop-one-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-dense-neighborhood-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-do-not-stop-note-20260916.md
- [ ] r8-bc-execution-log-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-field-rigidity-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-many-point-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-many-point-higher-traces-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-many-point-projective-control-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-math-worklog-20260916.md
- [ ] r8-bc-next-invariants-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-origin-window-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-proof-strategy-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-quadratic-cover-norm-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-rational-map-ramification-gpt-6-astra-pro-20260916.md
- [ ] r8-bc-route-b-scratch-20260916.md
- [ ] r8-bc-route-d-scratch-20260916.md
- [ ] r8-bc-support-band-exclusions-gpt-6-astra-pro-20260916.md

## r8-ci (16)
- [ ] r8-ci-3h1-cubic-cover-astra-20260915.md
- [ ] r8-ci-central-free-cover-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-ggv14-monicality-audit-gpt-5-6-sol-20260916.md
- [ ] r8-ci-halfdegree-section-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-k13-k14-newton-pivots-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-k4-axis-pivot-astra-20260915.md
- [ ] r8-ci-k4-axis-pivot-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-k5-axis-pivot-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-k6-axis-pivot-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-k7-newton-pivot-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-k8-k12-newton-pivots-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-norm-coefficient-membership-gpt-5-6-sol-20260916.md
- [ ] r8-ci-norm-descent-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-norm-support-gpt-5-6-sol-20260916.md
- [ ] r8-ci-norm-support-gpt-6-astra-pro-20260916.md
- [ ] r8-ci-quartic-pivot-gpt-5-6-sol-20260916.md

## r8-d3h1 (2)
- [ ] r8-d3h1-half-mode-scalar-compression-gpt-5-6-sol-20260916.md
- [ ] r8-d3h1-zero-slope-exclusion-gpt-5-6-sol-20260916.md

## r8-d5h (1)
- [ ] r8-d5h-quintic-triangle-gpt-5-6-sol-20260916.md

## r8-even (1)
- [ ] r8-even-central-socle-gpt-6-astra-pro-20260916.md

## r8-extremal (1)
- [ ] r8-extremal-specialization-gpt-6-astra-pro-20260916.md

## r8-froberg (1)
- [ ] r8-froberg-does-not-imply-stepwise-mr-20260916.md

## r8-h10 (7)
- [ ] r8-h10-contact-monodromy-gpt-6-astra-pro-20260916.md
- [ ] r8-h10-exact-gauge-strata-gpt-6-astra-pro-20260916.md
- [ ] r8-h10-families-gpt-6-astra-pro-20260916.md
- [ ] r8-h10-keller-galois-section-gpt-6-astra-pro-20260916.md
- [ ] r8-h10-marked-composition-gpt-6-astra-pro-20260916.md
- [ ] r8-h10-six-overlap-transfer-gpt-6-astra-pro-20260916.md
- [ ] r8-h10-two-endpoint-source-primitives-gpt-6-astra-pro-20260916.md

## r8-h9 (13)
- [ ] r8-h9-algebraic-base-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-contact-deformation-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-contact-degree-budget-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-contact-discriminant-jet-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-contact-normalization-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-cyclic-contact-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-general-corner-contact-cut-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-general-corner-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-general-corner-triangular-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-global-defect-passport-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-global-scalar-chain-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-selected-defect-transport-gpt-6-astra-pro-20260916.md
- [ ] r8-h9-valuative-contact-gpt-6-astra-pro-20260916.md

## r8-low (1)
- [ ] r8-low-index-power-and-derivation-obstructions-20260916.md

## r8-m0 (1)
- [ ] r8-m0-denominator-square-gpt-6-astra-pro-20260916.md

## r8-maximal (2)
- [ ] r8-maximal-rank-d4-certificate-20260916.md
- [ ] r8-maximal-rank-gpt-6-astra-pro-20260916.md

## r8-mixed (11)
- [ ] r8-mixed-cubic-kernel-gpt-6-astra-pro-20260916.md
- [ ] r8-mixed-full-residual-astra-20260916.md
- [ ] r8-mixed-full-residual-gpt-6-astra-pro-20260916.md
- [ ] r8-mixed-h2-boundary-astra-20260916.md
- [ ] r8-mixed-infinity-rigidity-astra-20260916.md
- [ ] r8-mixed-infinity-rigidity-gpt-5-6-sol-20260916.md
- [ ] r8-mixed-laguerre-collapse-gpt-5-6-sol-20260916.md
- [ ] r8-mixed-minimal-pole-mass-astra-20260916.md
- [ ] r8-mixed-next-pole-band-gpt-5-6-sol-20260916.md
- [ ] r8-mixed-origin-dichotomy-astra-20260916.md
- [ ] r8-mixed-v3-local-congruences-gpt-5-6-sol-20260916.md

## r8-odd (1)
- [ ] r8-odd-eight-generator-gpt-6-astra-pro-20260916.md

## r8-resj (1)
- [ ] r8-resj-maximal-rank-gpt-6-astra-pro-20260916.md

## r8-seventh (1)
- [ ] r8-seventh-band-scout-gpt-5-6-sol-20260916.md

## r8-sharp (1)
- [ ] r8-sharp-high-band-cubic-annihilation-20260916.md

## r8-source (2)
- [ ] r8-source-curve-normalization-gpt-5-6-sol-20260916.md
- [ ] r8-source-image-compression-gpt-5-6-sol-20260916.md

## r8-ten (4)
- [ ] r8-ten-generator-axis-fitting-20260916.md
- [ ] r8-ten-generator-fifth-band-and-obstructions-20260916.md
- [ ] r8-ten-generator-fitting-presentation-20260916.md
- [ ] r8-ten-generator-two-low-support-20260916.md

## r8-terminal (9)
- [ ] r8-terminal-bottom-affine-source-moment-gpt-5-6-sol-20260915.md
- [ ] r8-terminal-ellminus3-source-cokernel-gpt-5-6-sol-20260915.md
- [ ] r8-terminal-first-inhomogeneous-coefficient-lemma-gpt-5-6-sol-20260915.md
- [ ] r8-terminal-first-source-mismatch-gpt-5-6-sol-20260915.md
- [ ] r8-terminal-h5-ramified-image-congruence-gpt-5-6-sol-20260915.md
- [ ] r8-terminal-one-order-lag-criterion-gpt-5-6-sol-20260915.md
- [ ] r8-terminal-six-overlap-plane-basis-gpt-5-6-sol-20260915.md
- [ ] r8-terminal-source-lag-native-corner-formula-gpt-5-6-sol-20260915.md
- [ ] r8-terminal-universal-source-lag-formula-gpt-5-6-sol-20260915.md

## r8-weighted (1)
- [ ] r8-weighted-first-defect-20260916.md
