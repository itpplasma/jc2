# R29 note 00 — proposer/certifier pilot for the q=3 submersion condition

18 September 2026. **EXACT-COMPUTATION-SCOPED.** JC2 remains OPEN. Nothing
here promotes a status. Companion code: `harness.py`, `selftest.py`,
`run_generation.py`.

## 1. What this is

A bounded test of one question: can a cheap language model usefully propose
candidate sources for the live `q=3` submersion item of PLAN.md R27-A, with
an exact oracle doing all the certifying? The model never sees the source
construction or the scorer. It emits parameter tuples; computer algebra
decides.

The scored quantity is the affine critical length
`L = dim_C C[x,y]/(P_x,P_y)`, by Groebner basis. The submersion condition
`(P_x,P_y) = C[x,y]` of the R27-A item is exactly `L = 0`.

This deliberately does **not** score reduced-chart row depth. Depth is
non-discriminating here: `R24_NATIVE_ARBITRARY_DEPTH_SATURATION` and
`R27_Q3_ARBITRARY_DEPTH_SHADOW` show a fixed non-Keller source has native
shadows of arbitrary depth, and PLAN.md's stop list retires any bounded-depth
`q=3` contradiction independent of mate degree. `L` is a property of `P`
alone, with no mate and no depth, so those controls do not apply to it.

## 2. Search space

Taken unchanged from R27 note 13
(`../r24-common-prefix/check_q3_smallest_polar_budget.py`): the complete
normalized smallest `r=2, ell=0` source cell, 13 rational parameters, with
`lam = b1 + d0` the `q=3` residual scalar.

The live stratum `Disc(A0) = 0` is parameterized rather than sampled:
`A0 = (u-p)^2 (u^4 + q3 u^3 + q2 u^2 + q1 u + q0)`. Every candidate lands on
the stratum by construction, so none is wasted.

## 3. Oracle test

`selftest.py` pins the scorer between two independent anchors:

- note 13's sharp squarefree sample must score `L = 24` (that note computes
  24 under lex; this scorer uses grevlex and must agree);
- Briancon's banked degree-10 critical-point-free polynomial, for which
  `(P_x,P_y) = (1)` is already checked in
  `../counterexample-target-20260910/literature/check_witnesses.py`, must
  score `L = 0`.

This test caught a real defect during construction: an earlier scorer read
the lex-first monomial instead of the leading monomial under the working
order, and reported the sharp sample as positive-dimensional. Without the
`L = 24` anchor the search would have silently discarded every candidate.

## 4. Generation 1

30 candidates, proposed by Claude Sonnet from a 1.5 kB constraint packet.

- 30 of 30 well formed and on the stratum with `lam != 0`; 0 rejected.
- Scoring all 30 took 2.5 s.
- `L` distribution: `{18:1, 19:4, 20:3, 21:4, 22:5, 23:13}`.
- Best `L = 18`, against 24 for the squarefree reference sample.

Mean `L` against `e`, the largest root multiplicity of the degree-six
opposite face:

| `e` | n | mean `L` | min `L` |
|---|---|---|---|
| 2 | 19 | 22.3 | 19 |
| 3 | 5 | 21.2 | 19 |
| 4 | 3 | 20.0 | 19 |
| 5 | 1 | 20.0 | 20 |
| 6 | 2 | 18.5 | 18 |

## 5. What this does and does not show

It shows the fitness is graded, not flat: stepping onto the stratum already
absorbs 2 of the 24 units, and `L` decreases monotonically in mean as the
face-root multiplicity `e` rises. A search has something to climb.

It does **not** show progress toward a critical-point-free source. `L = 18`
is far from 0, and 30 candidates is one generation.

**The open question this pilot raises, and the reason it should not be scaled
as written:** the harness enforces only `Disc(A0) = 0` and `lam != 0`. It
does not enforce the `q=3` passport. The observed gradient rewards higher
native face-root multiplicity `e`, and it is not established here that this
direction stays inside the live `q=3`, `ell=0` passport. Note that the `e`
of this table is a multiplicity in the **native** degree-six face, not the
reduced-chart `e = ord_omega g` that the note 07 multiple-root bound
constrains; the two are not identified here, and must not be conflated.
`../r24-common-prefix/10-critical-free-witness-q3-crosswalk.md` warns that
the submersion pivot must not silently revive a retired support claim, and
that warning applies directly to this gradient.

## 6. Next step

Add the `q=3` passport as a hard filter alongside `Disc(A0) = 0` and
`lam != 0`, and establish the crosswalk between native face-root
multiplicity and the reduced-chart passport data, before running further
generations. Until that filter exists, a larger search would optimize into
a region whose legality is undecided.

## Open Questions

- needs review: the identification, or explicit non-identification, of the
  native degree-six face-root multiplicity with the reduced-chart passport
  data `(e, ell)` of `../r24-common-prefix/07-multiple-root-leakage-jet-filter.md`.
- needs review: whether `L` alone is the right objective, or whether the
  polar budget at the infinity point of note 13 should be scored jointly.
