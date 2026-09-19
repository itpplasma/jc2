# R29 — Luna independent review of the q=3 triple-partition synthesis

19 September 2026. **PASS WITH SCOPE.** JC2 remains **OPEN**. This review
does not promote `PLAN.md` or `docs/proof-graph.yaml`.

## Frozen review input

The candidate is
`38-q3-triple-partition-synthesis.md`, whose declared base is
`265d143dbb1de3a1583563eebcdb9d88797cc644`. Current `main` is
`ae06d54f0a093b8e3c9247256785312eaf83f39b`, a descendant. For reproducibility
the intervening patch is the output of

```text
git diff --binary --no-ext-diff 265d143dbb1de3a1583563eebcdb9d88797cc644..ae06d54f0a093b8e3c9247256785312eaf83f39b | sha256sum
91a2a93fadce8cd4bb1f776ab44a8c9cd76262cee6c838630596dbbc9904c359
```

None of the candidate's 36 listed input paths changes between the declared
base and current `main`. Their ordered manifest recomputes to
`a96e1a93abe0d7d1cbb56f375f54a0d1b03a3801725ac23805aed805ff61a950`.
The untracked candidate note itself has SHA-256
`be64092ecf900f64f6d597ae74fd0f839dd590fbe5a23feec1afe8034f27f2da`.
The imported R27 budget note and checker are also unchanged, with hashes
`1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4` and
`a0e42faf470b2be9e22cf012527bc5b6d86193f9139b6a69f5d0ecf90cdb36d0`,
respectively.

The review lineage is the recorded Luna chain: local bundle review 17,
partition reviews 18, 20, 21, and 22, and the independent genus/delta review
37. Their stated frozen inputs and repairs were inspected; no gate PASS was
treated as a substitute for the mathematical scope audit.

## Scope audit

The synthesis is correct at the literal, position-honest packet-13 scope
`q=3, ell=0, r=2`, opposite face, fixed missing budget 24, and the stated
submersion/no-common-component hypothesis, for the three degree-six passports
containing a triple root:

* `[3,1,1,1]`: the three simple-root derivatives are units, so their local
  contributions are `(0,0,0)`; the imported triple-root cap gives total at
  most `14 < 24`.
* `[3,3]`: for `B != 0`, the six and only six order pairs are
  `(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)`, with totals
  `4,5,5,6,16,16`. For `B=0`, the shared-jet/k2 saturation excludes both
  roots exceeding 8, giving `8+14=22 < 24`. The split is exhaustive.
* `[3,2,1]`: `h q (h+q) != 0` makes the simple-root derivative a unit and
  gives `I_d=0`. The closed allocations have bounds
  `17,3,4,15`; the double-zero subbranches have bounds at most `8` and
  `12`; and the remaining `(0,1)` and `(1,1)` allocations are excluded by
  the independently reviewed compactified-fiber genus/delta bridge. The
  degree-two `B=0`/nonzero and order allocations are exhaustive.

Thus every named partition is below 24 or has the stated reviewed exclusion;
the candidate does not silently treat the coupled `B=0` stratum as a
nonzero-band allocation.

## Replay

At current `main`, all 15 commands printed in the candidate were run and
exited zero:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_newton_reduction.py
python3 research/r29-local-repeated-root-polar/check_triple_root_perfect_cube_bound.py
python3 research/r29-local-repeated-root-polar/check_triple_root_simple_tangent_special.py
python3 research/r29-local-repeated-root-polar/check_triple_root_generic_contact_compression.py
python3 research/r29-local-repeated-root-polar/check_triple_root_A2_curve_exclusion.py
python3 research/r29-local-repeated-root-polar/check_triple_root_A2_y2plus1.py
python3 research/r29-local-repeated-root-polar/check_triple_root_z_infinity_chart.py
python3 research/r29-local-repeated-root-polar/check_triple_root_generic_k7.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_1_1_1_accounting.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_3_Bzero_coupling.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_3_nonzero_B_accounting.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_root_partial.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_partial.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_exceptional.py
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_genus_delta_candidate.py
```

The inherited budget control also passed:

```text
python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
PASS R27 smallest-q3 polar budget
symbolic q=3 family; lambda=b1+d0
squarefree sample: projective infinity orders 27,30; affine critical length 24
```

The replay confirms exact algebra and the named local allocation controls;
the genus/normalization argument remains mathematical review evidence, not a
checker-generated proof.

Replay environment: `Python 3.14.6`, `sympy 1.14.0`.

## Boundary and first unsupported implication

There is no unsupported implication inside the stated three-passport,
position-honest cell. The first unsupported broader implication is transport
from this literal normalized cell to arbitrary source/passport cells (and,
before that, treating the imported 24-unit budget and its submersion premise
as reproved here). The candidate correctly leaves open source normalization,
other cells, `r>2`, `ell=1`, other multiplicity passports, the immersed
endpoint, and unrestricted JC2.

No repair was needed, so no fresh repair review is triggered. No file besides
this review note was changed by this review; unrelated concurrent worktree
files were preserved. `PLAN.md` and `docs/proof-graph.yaml` were not modified.
