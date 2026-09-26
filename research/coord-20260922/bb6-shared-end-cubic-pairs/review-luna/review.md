# Fresh Luna review: shared-end (2,3)/(2,3) cubic pairs (bb6)

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** The normal form, contact calculation, translation argument, complete exact computation of (B), and Theorem SE/Keller consumer pass at the scope stated below. No bad bridge found. The exact per-case replay is recorded in [`exact-replay.log`](exact-replay.log).

## Frozen inputs

At review time, `HEAD` was `6b1ee7350d5b2f354d60b539eead9a9ae99e4567`. All reviewed inputs below were present at that commit; their Git blob IDs and SHA-256 digests are recorded here:

| File | Git blob | SHA-256 |
|---|---|---|
| `proof.md` | `e3d13c4b4c15538e8dc66fc9d1ed4bceb1a95102` | `853f6311aa09376506a35ab137321a7bbc18ad2ba55bab3f647968713f852704` |
| `contact_symbolic.sage` | `2848f4b085c1ed241db9a8f3c47914ca0a201c08` | `66bf55d23ceca0fe6ce0b72d9bee2eb704625619d7d64c27f697efd6805f572f` |
| `strata_B.sage` | `1c3f9c78a86a6b6bbd921dffc4d547869f67ad9b` | `2f7d317a428c680b7fec13102736856fa13489771fc57ef05058edeb5392ce50` |
| `review-opus/review.md` | `b5ea89aa2b6609a4c811dece105182800a8f3d7f` | `d4413faf9db0a2d85b83cb02e9f62741e240baa28b661036b6eedc7ce634511c` |
| `review-opus/zvk_mine.py` | `20563e74f8b8d8909d5e0fe4fefb2a3339d2f5be` | `4b9be5d1edb1ea2b6e3b73a6566648adea719d407b95aed8160d52b60d463023` |

The author-recorded source base is `beb26c00` (short hash as in the proof header); the exact review base is the full `HEAD` above. The 12-case replay used unchanged proof and driver blobs at `a23c262aa52f22af053ab7e9164c5b776d6bf65b`; the driver blob is `1c3f9c78a86a6b6bbd921dffc4d547869f67ad9b`. The bb5 Theorem SE proof and its existing Luna review were also read; Theorem SE’s reviewed scope is recorded in `docs/proof-graph.yaml` as `C_20260923_R7_SHARED_END_SE_THEOREM`.

## Mathematical audit

The normal form retains the two curves as `x=t^2, y=t^3+al t` and `x=s^2+b, y=c s^3+e2 s^2+c1 s+e0`, with `c != 0`. The resultant is
`(A+B^2-C)^2-4B^2A`, where `A=x(x+al)^2`, `B=e2(x-b)+e0`, and `C=(x-b)(c(x-b)+c1)^2`. I reran `contact_symbolic.sage` exactly in Sage. It returns degree 6 with leading coefficient `(c-1)^2(c+1)^2`; after `c=±1`, degree 5 with leading coefficient `-4e2^2`; after `c=1,e2=0`, degree 4 with leading coefficient `(2al+3b-2c1)^2`; on its zero locus degree 3 with leading coefficient `-4e0^2`; and then degree 2 with leading coefficient `b^2(4c1-3b)^2/16`. Since both implicit equations are monic in `y`, these degrees count affine intersection multiplicity, and the sole common point at infinity has contact `9-deg`. The stated strata and their L values follow.

Translation changes `(b,e0)` by the translation vector and hence changes `theta=2al+3b-2c1` by `3w_1`. On I, II, and III off `theta=0`, the controlling nonzero leading coefficient stays nonzero near zero translation, so (A) holds. On III* the contact drops from at least 6 to 5 for generic direction, so the excluded locus is correctly left out. I found no error in the existence of an affine mutual point outside III*: its affine intersection count is respectively 6, 5, or 4.

For (B), the proposed passage is valid if the exact sample presentations have the reported properties. Each stratum is irreducible; squarefreeness and degree L define an open subset, and one good sample makes it nonempty. Along that subset the own singularity types, L transverse affine intersections, and the germ at infinity (three smooth branches with pairwise contacts `3,3,9-L`) are fixed. The quoted equisingular triviality then makes the complement group constant up to component-preserving identification. Kleiman transversality places a generic translate of any fixed pair in this open subset. In a sample presentation, a partition of all generators into component meridians, together with literal cross-commutator relators, does imply that the generated subgroups commute and contain the respective normal closures. The proof of that implication is sound.

I reran all 12 exact cases individually with timeout 115 using the direct y-monic projection. Every command exited 0. The concise results are:

| Stratum | Own types (C1/C2) | Sample `(b,e0)` | L | Exact output |
|---|---|---|---:|---|
| I | A2/A2 | `(1/5,2/7)` | 6 | squarefree; full letter partition; literal cross relators |
| I | A2/A1 | `(1/5,2/7)` | 6 | squarefree; full letter partition; literal cross relators |
| I | A1/A2 | `(1/5,2/7)` | 6 | squarefree; full letter partition; literal cross relators |
| I | A1/A1 | `(1/5,2/7)` | 6 | squarefree; full letter partition; literal cross relators |
| II | A2/A2 | `(3/4,-5/3)` | 5 | squarefree; full letter partition; literal cross relators |
| II | A2/A1 | `(3/4,-5/3)` | 5 | squarefree; full letter partition; literal cross relators |
| II | A1/A2 | `(1/5,2/7)` | 5 | squarefree; full letter partition; literal cross relators |
| II | A1/A1 | `(1/5,2/7)` | 5 | squarefree; full letter partition; literal cross relators |
| III | A2/A2 | `(1/5,2/7)` | 4 | squarefree; full letter partition; literal cross relators |
| III | A2/A1 | `(1/5,2/7)` | 4 | squarefree; full letter partition; literal cross relators |
| III | A1/A2 | `(1/5,2/7)` | 4 | squarefree; full letter partition; literal cross relators |
| III | A1/A1 | `(1/5,2/7)` | 4 | squarefree; full letter partition; literal cross relators |

The stratum parameters are `I: c=2,e2=1/3`; `II: c=1,e2=1/3`; `III: c=1,e2=0`. Within each row pair, the A2/A1 choices mean `al=0/1` and `c1=0/-3`. The selected III values of `theta=2al+3b-2c1` are `3/5,33/5,13/5,43/5` in table order, so all four are genuinely III, not III*. The alternative II translation parameters leave the own types and defining `c,e2` stratum unchanged. Full commands, stdout, and exit codes are preserved in the replay log. The separate Opus numerical-root oracle remains corroboration only and is not needed for this exact computation.

Finally, the Keller consumer is correctly scoped. The reviewed Theorem SE requires (A), generic translated (B), and an affine mutual point, with an actual plane Keller map whose ramified part is exactly these two components. This proof supplies the first and third conditions outside III*; the completed 12-case exact replay supplies the second. Lemma G/Theorem A then contradicts the actual source monodromy at an affine mutual point. No enlargement to other component types or to the whole row 8c / R7 is justified, and the separate (2,3)/(2,7) result is unrelated to this scope.
