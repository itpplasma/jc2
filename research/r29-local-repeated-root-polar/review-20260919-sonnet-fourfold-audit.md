Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review of R29_Q3_UNIFORM_FOURFOLD_AUDIT

19 September 2026. Base: worktree `task/review-fourfold-sonnet-20260919` from
`origin/main`. Scope: node `R29_Q3_UNIFORM_FOURFOLD_AUDIT`
(`docs/proof-graph.yaml`), status `EXACT-COMPUTATION-SCOPED`, review
`research/r29-local-repeated-root-polar/06-uniform-fourfold-luna-max-review.md`.

## Frozen inputs (sha256)

```
1f70d2c5265c2e506160918ba587641c57a58d93186c4ed467f2b0042f953e06  04-uniform-fourfold-exclusion.md
b3bf85b1f9095329ca65d3208bdebeefeee1e5a8a05ea2c5728809e05e44832a  05-uniform-fourfold-independent-review.md
0460c6257ef48a54365d1a27a427be22f998aa1203de4dd15c9be6410f440b06  06-uniform-fourfold-luna-max-review.md
381aad05652cd5c8d3c275bd7fec647185715b53bc8bf716229c30b7767d8feb  check_uniform_fourfold_exclusion.py
398f396a5dd2720c1b3697575a7229f1605fa471e5cb9875634842cf494e6ca6  check_uniform_fourfold_audit.py
766122e1e9d14fff6fd07f8d7d5b88aae215df742f911366ceedc416c1db974e  local_polar.py
5d7fc0f0efbc55fd7474477070f07ab8787c1bd13df84f3b0df7b92652a9df09  03-four-two-exclusion.md
a6658d1d06cb89a2b008645757eb6d4e8e5d11b867571274e474bb7d563413e0  review_20260919_sonnet_fourfold_audit.py
```
(paths relative to `research/r29-local-repeated-root-polar/`)

## Reading the existing Luna review first

`06-uniform-fourfold-luna-max-review.md` gives **FAIL WITH SCOPE** on note
04's headline claim: the intermediate implication `b!=0 and C0!=b^2/(4e) =>
I(F,G)=6` is refuted by two exact `C0=0` witnesses with `I=7` and `I=9`; the
finite Hensel-branch certificate (`C0=b^2/(4e)`, `nu<=8`, `I<=14`) and the
`A=0`/`A!=0` elimination on that branch remain valid; `[4,2]`/`[4,1,1]`
complete exclusion is explicitly NOT promoted, since the `C0=0` chart is
incomplete and `[4,2]`'s "double zero of B at the other repeated root"
distribution is untreated. `05-uniform-fourfold-independent-review.md` (an
"Astra Max discovery audit", explicitly marked "not the mandatory
independent Luna Max review") found the same refutation first and sketched a
partial repair of the omitted chart (generic value 7 for `C1=0`, and a
further contact equation for `C1!=0` reaching total 13 in two subcases, with
`a!=-1,j!=0` left open). The graph node's own `result:` field mirrors this
exactly ("refuted by legal C0=0 examples with local intersections 7 and 9 ...
no counterexample to headline I<=14 ... generic C0=0 branch and coupled
[4,2] accounting remain open"). No drift found between node statement,
Luna review, and the underlying notes.

## Replay

- `check_uniform_fourfold_exclusion.py` (`timeout 300`): exit 0, `PASS
  uniform multiplicity-four exclusion` (the `C0=b^2/(4e)` branch `nu<=8`
  certificate from note 04).
- `check_uniform_fourfold_audit.py` (`timeout 300`): exit 0, `PASS omitted
  C0=0 fourfold chart: exact local intersections 7 and 9`.

## Independent derivation

The central claim under audit is the **refutation itself** — that `I=7` and
`I=9` are the exact local intersection numbers at the two stated `C0=0`
witnesses, contradicting note 04's unconditional `I=6` claim. Both existing
checkers compute this via `local_polar.py`'s Singular `vdim` call in a local
ring. `review_20260919_sonnet_fourfold_audit.py` (exit 0, `OVERALL: PASS`)
independently confirms both numbers by a structurally different method:

1. Rebuilt `A,B,C,D` (note 04 section 1) and confirmed from scratch that the
   `E`-dependent terms cancel identically in `G=4*Psi-s*dPsi/ds`
   (`4s^4E-4s^4E=0`), so `G=4A+3sB+2s^2C+s^3D` needs no `E` — verified
   symbolically, not assumed.
2. Built `F=Psi_v` directly (including the `s^4*dE/dv` term, which does not
   cancel in `F`).
3. Computed the **Newton polygon** of `F(s,v)` from scratch at both witness
   points: both have the two-segment shape `(0,3)-(1,1)-(3,0)`, giving one
   smooth branch `s=phi(v)` (v the natural parameter, `s ~ -2v^2`) and one
   smooth branch `v=psi(s)` (s the natural parameter, `v ~ s^2/2` when the
   witness has `C1=0`).
4. Solved each branch to high order by direct undetermined-coefficient
   Hensel iteration (not calling any existing branch/Puiseux routine),
   substituted into `G`, and read off the order of vanishing — the standard
   parametrization formula `I(F,G;0) = sum_branches ord_t G(branch(t))`
   (Fulton, *Algebraic Curves*, Ch. 3).
5. Witness 1 `(a,d,e,b,C0,C1,C2,D0)=(0,0,1,1,0,0,0,1)`: branch orders 4 and
   3, total **7** — matches.
   Witness 2 `(1,0,1,1,0,0,0,0)`: branch orders 4 and 5, total **9** —
   matches. (I additionally verified this pair of numbers by hand before
   writing the script, tracking the Newton-polygon balance conditions and
   series coefficients directly; the script reproduces the same values.)

This is a genuinely independent confirmation: it never calls Singular or
`local_polar.py`, and it re-derives the branch equations `s~-2v^2` and
`v~s^2/2` that `05-uniform-fourfold-independent-review.md` states in prose
("One has `s=-(2e/b)v^2+O(v^3)` and contributes four units. The other has
`v=-(C1/(2b))s+O(s^2)`") — matching that prose exactly for witness 1
(`C1=0` forces the second branch to start at order `s^2`, giving total
order-3 contribution once `D0-C1^2/(4b)=D0=1` is nonzero), and confirming
why witness 2's second branch instead starts at order 5: `D0=0` there, so
the naive order-3 term (`D0`) vanishes and the next surviving order-5
term (`3/4-1/2=1/4 != 0` from `3sB` and `-s^3v` along the branch) takes
over — a detail neither existing note computes explicitly for this specific
witness, so this is a small independent addition, not merely a repeat.

## `[4,2]` umbrella coverage statement (task-required)

`R29_Q3_FOUR_TWO_EXCLUSION` (status `OPEN`) is the umbrella node for the full
`[4,2]` partition; its own file is `03-four-two-exclusion.md`, reviewed by
the same `06-uniform-fourfold-luna-max-review.md`. Exactly what is and is not
covered, cross-referencing all three:

- **Covered (closed) in `[4,2]`:** the high-contact sub-branch where `B`
  (the quadratic distinguishing the [4,2] partition's simple/double
  structure) has its double zero **at the fourfold root itself**, on the
  Hensel branch `C0=b^2/(4e)` — this is note 03's original square-cofactor
  elimination, subsumed by note 04's stronger `nu<=8` bound (`check_
  uniform_fourfold_exclusion.py`, replayed PASS above).
- **NOT covered:** (i) the generic `C0=0` chart at the fourfold root, where
  only two sub-cases are closed (`C1=0` bounded by 9 total; `a=-1` or
  `a!=-1,j=0` bounded by 13) and the case `a!=-1,j!=0` is explicitly left
  open in note 05; (ii) every `[4,2]` allocation where `B`'s double zero
  sits at the **separate** double root instead of the fourfold root, or
  distributes as simple zeros across the two roots — this is exactly the
  "coupled `[4,2]` accounting" both the Luna review and the graph node call
  out as missing. `R30_Q3_C0_DOUBLE_P7_FILTER`, `R30_Q3_SIMPLE_AT_DOUBLE_
  R10`, and `R30_Q3_SPLIT_SIMPLE_CLOSURE` (reviewed separately below) are
  precisely the later attempts at these missing `[4,2]` allocations — (2,0),
  (0,1) and (1,1) respectively, in the notation of `research/r30-general-
  polar-rules/01-four-two-allocation-ledger.md` — so this audit node is the
  historical record of the gap that the R30 pieces are trying to close, not
  a closed dependency of theirs. `R29_Q3_FOUR_TWO_EXCLUSION` itself therefore
  correctly remains `OPEN`: this audit closes nothing new in `[4,2]` beyond
  what note 04's `nu<=8` bound already gave, and explicitly reopened the
  routes note 04 had (incorrectly) claimed closed.
- `[4,1,1]` is a **different** node, `R29_Q3_FOUR_ONE_ONE_FRONTIER` (status
  `EXACT-COMPUTATION-SCOPED`, review `13-four-one-one-c0-hensel-luna-review.
  md`, not in this review's assigned node list). It depends on this audit
  node and on `R29_Q3_FOUR_TWO_EXCLUSION`, and its own `boundary:` states it
  closes only the fixed normalized q=3, r=2 `[4,1,1]` cell using the
  inherited `C0=b^2/(4e)` controls plus its own new `C0=0` chart (`check_
  four_one_one_c0_hensel.py`) — i.e. it independently repeated the "close
  the omitted C0=0 chart" step this audit flagged as missing, scoped to
  `[4,1,1]` rather than `[4,2]`. It is out of the six-node scope commissioned
  here and was not independently re-derived in this pass; flagged for a
  future cross-model review since it is EXACT-COMPUTATION-SCOPED and
  currently absent from `scripts/live_dependency_set.py --gaps`'s listing
  along with the six nodes reviewed here (see general note below).

**Post-hoc update from rebasing onto current `origin/main` before commit:**
after this review's analysis and CAS work were complete, `origin/main` was
found to have advanced with a new node `R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS`
(status `INDEPENDENT-PASS`) whose `depends_on` is exactly `[R29_Q3_FOUR_TWO_
EXCLUSION, R29_Q3_UNIFORM_FOURFOLD_AUDIT, R29_Q3_FOUR_ONE_ONE_FRONTIER,
R30_Q3_C0_DOUBLE_P7_FILTER, R30_Q3_SIMPLE_AT_DOUBLE_R10, R30_Q3_SPLIT_
SIMPLE_CLOSURE]` — i.e. it synthesizes across this audit node and all three
R30 `[4,2]` allocation pieces reviewed in this same pass. Its `result:`
states the `(2,0)`, `(1,1)`, and finite `(0,1)` allocations close, while
`(0,2)` and a new linear-`B` degree-drop boundary chart remain open (the
latter is closed by a still newer node, `R30_Q3_FOUR_TWO_LINEAR_B_DEGREE_
DROP`, feeding a `R30_Q3_FOUR_TWO_COMPLETENESS_SYNTHESIS` node claiming the
fixed normalized `[4,2]` cell has no legal budget-surviving allocation "at
this evidence scope"). `R29_Q3_FOUR_TWO_EXCLUSION` itself was **not**
modified by these commits and remains `status: OPEN` with unchanged content
(verified byte-for-byte against my working copy before rebasing). This
means the four nodes I reviewed in this pass (this audit plus the three
R30 pieces) are the direct evidentiary base under a now-larger completeness
claim on `origin/main` that this commissioned review did not examine; I
flag this for the coordinator rather than auditing the new synthesis nodes,
which are out of this pass's scope.

## Verdict

**PASS.** The audit's central refutation (two exact `I=7`/`I=9` witnesses
killing note 04's unconditional `I=6` claim) replays cleanly under both
checkers and under a structurally independent Newton-Puiseux hand/script
derivation. Scope precisely as stated: this closes nothing beyond the
`C0=b^2/(4e)` branch's `nu<=8` bound; the generic `C0=0` branch and the
full `[4,2]` coupled accounting remain open, and `R29_Q3_FOUR_TWO_EXCLUSION`
is correctly still `OPEN` in the graph.

## Comparison with the Luna review

Full agreement on the verdict and on what remains open. This review adds: an
independent from-scratch re-derivation of the two witness numbers by a
different computational route (Newton polygon + series, vs. Singular
`vdim`); an explicit symbolic check that `E` cancels out of `G` (assumed
without proof in the notes); and the explicit `[4,2]`/`[4,1,1]` umbrella
cross-reference to the later R30 allocation pieces, which neither the note
nor the Luna review spells out.
