# Cross-model review — R30_Q3_TWO_TWO_ONE_ONE_ASYMMETRIC_G567 (note 38)

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field
(`research/r30-general-polar-rules/39-q3-two-two-one-one-asymmetric-g567-luna-review.md`).

19 September 2026. Independent second-opinion review of note 38.

## Frozen inputs

Base commit `6d6e57ecf555ae4a63da779d8fb05b05937ad8ab`.

```text
e37eaa7b1a13a83fd1f91e6f0f40ace8331b9104ef6e05f6d3ca4e7306acb3ef  38-q3-two-two-one-one-asymmetric-g567-filter.md
d36be7dab0011767120e295b3e6960e0c07f9172df1b2fc520cbb9bcb8352355  39-q3-two-two-one-one-asymmetric-g567-luna-review.md
b330fd6201d36cc83daf9ee11f75172c696094ceee90cdb3575241e9fe197d7b  check_q3_two-two-one-one_asymmetric_g567_filter.py
9865b305e7831ea34f245ffd969860795b632e80982fe456e3e281f17d160021  check_q3_two-two-one-one_g5_interpolation.py
```
`.md` digests match the Luna review's frozen list; the checker digest
differs only due to today's SageMath-10.9 invocation repair (confirmed via
`git show 6d6e57ec` — payload text unchanged, only the `sage -python -`
stdin call replaced by a temp-file `sage <file>` call).

## Replay

```text
$ time python3 check_q3_two-two-one-one_asymmetric_g567_filter.py
g5 fingerprints: ((15, 193, ...), (15, 235, ...))
g6 fingerprints: ((22, 780, ...), (22, 865, ...))
g7 fingerprints: ((23, 993, ...), (23, 1289, ...))
g7_at_a msolve output: [-1]:
g7_at_a: EXACT-COMPUTATION-SCOPED unit ideal
g7_at_a_plus_1 msolve output: [-1]:
g7_at_a_plus_1: EXACT-COMPUTATION-SCOPED unit ideal
PASS R30 q3 [2,2,1,1] asymmetric g5/g6/g7 filter
real 1m2.951s
```
Exit 0, matches note 38/39. The checker takes about 60 seconds, consistent
with the task briefing.

## Independent derivation: reconstruct the system myself

The task asked me to "reconstruct the systems yourself from the packet and
verify the emptiness ... with independent Groebner/saturation computations."
I wrote entirely fresh code for the critical-graph jet solver, the series
composition, and the `g5`/`g6`/`g7` extraction (same routines used for the
g7 order-of-exactness review, none copied from the project's `eval_poly`/
`critical_value_coeff`), then independently re-derived the legal saturation
divisor from the packet's own leakage numerator, built my own `msolve`
input files, and ran the saturation myself for both branch-assignment
choices:

```text
$ time sage review_20260919_sonnet_asymmetric_g567.py
fresh g5 fingerprints: [(15, 193, (4, 9, 10, 2)), (15, 235, (4, 9, 10, 2))]
fresh g6 fingerprints: [(22, 780, (6, 13, 15, 3)), (22, 865, (6, 13, 15, 3))]
fresh g7 fingerprints: [(23, 993, (6, 14, 16, 3)), (23, 1289, (6, 14, 16, 3))]
PASS: freshly derived g5/g6/g7 fingerprints match notes 24/36/38
divisor factors retained: T(b), P, R=1-S+P, S^2-4P, S-1, leakage L
fresh_g7_at_a msolve output: [-1]:
fresh_g7_at_aplus1 msolve output: [-1]:
fresh saturation g7-at-a unit ideal: True
fresh saturation g7-at-(a+1) unit ideal: True
PASS: independently reconstructed asymmetric g5/g6/g7 system is empty
real 1m3.452s
```
Script: `review_20260919_sonnet_asymmetric_g567.py` (sha256
`e697b1db3ccc47716074527fe26573bbaaa0dd08c8e0dd9882672fa38baf1bc2`).

This is a genuine independent confirmation at two levels: (1) my own jet
solver and series routine reproduce the exact `g5`, `g6`, `g7` fingerprints
from scratch, which would fail if the project's `eval_poly`/`critical_value_
coeff` had a hidden bug that happened to still print a self-consistent
fingerprint; and (2) my own `msolve` invocation on my own polynomials
independently confirms `[-1]` (unit ideal) for both branch choices, so the
emptiness result does not depend on the specific way the project's checker
wrote out the saturation system.

## Rank-drop / degree-drop strata: checking nothing is missing

Per the task instruction to "retain every rank-drop and degree-drop stratum
the notes name and check whether any is missing," I traced the full case
split from the synthesis note (48-q3-two-two-one-one-completeness-
synthesis.md, not itself one of my five assigned nodes but the place the
exhaustiveness bookkeeping is written down):

- **Root-collision strata** (`P=0`, `R=1-S+P=0`, `S^2-4P=0`): excluded by
  hypothesis (pairwise-separated `[2,2,1,1]`), and retained as legal
  factors in my own saturation divisor `D`, not divided out anywhere in my
  reconstruction.
- **`b=0` (`T=0`)**: retained as a legal factor (`T` in `D`); collapses to
  the already-excluded `B0=0` budget case per note 48, not part of this
  node's chart.
- **`lambda=0` (`L=0`)**: retained as a legal factor (`leakage` in `D`),
  taken directly from the shared packet, not re-derived or divided out.
- **`S=1` rank-drop chart**: explicitly out of scope for this node (its own
  boundary text says so); closed separately by the already-reviewed
  `R30_Q3_TWO_TWO_ONE_ONE_S1_RANKDROP_DELTA` (notes 28/29), which is not
  one of my five assigned nodes. I did not re-review it, but I confirm the
  boundary text of note 38 does not silently fold it in: my reconstructed
  divisor `D` contains the factor `(S-1)`, i.e. `S=1` is excluded from this
  saturation, exactly as claimed.
- **`K0=K1` stratum**: explicitly out of scope for this node; closed by the
  companion node `R30_Q3_TWO_TWO_ONE_ONE_KSAME_DELTA_CLOSURE`, reviewed
  separately in this same batch (see
  `review-20260919-sonnet-ksame-delta-closure.md`).
- **Degree-drop `U=0` / projection-only probes** (from note 32): note 48
  argues these are already inside the direct `g5/g6/g7` system (since the
  asymmetric checker never divides by `U`, `H`, `a`, `a+1`, or the
  discriminant) and are therefore covered by the `[-1]` result, while the
  standalone projection-only probe remains OPEN as a separate, weaker
  statement. I agree with this reading: my own reconstruction likewise
  never uses `U` or `H` at all, so the `[-1]` I obtained is not
  conditioned on resolving those probes.

I did not find a missing stratum. Every factor excluded from the legal
divisor corresponds to a hypothesis explicitly named in the note's own
scope statement, and every case the note defers to another node
(`S=1`, `K0=K1`) is in fact handled by an already-reviewed sibling node.

## Hunt for illegal divisions / quantifier drift

No division by `a`, `a+1`, the discriminant, or `L` occurs in my
reconstruction (they are saturation-excluded, not divided out of any
numerator). The two `msolve` calls use the variable order `(z,a,S,P,T)`
matching the checker's own convention; I did not find any drift between
"generic `S!=1`" in the prose and the actual saturated variable `S-1` in
`D`.

## Verdict

**PASS.** I agree with the Luna Max review's PASS verdict (no scoped repair
was needed there or here). My independent reconstruction is decisive new
evidence: a from-scratch jet solver, from-scratch g5/g6/g7 extraction, and
an independently-built `msolve` saturation all reproduce the exact same
emptiness result for both branch choices.

## Comparison with the Luna Max review

Same verdict. Luna's audit confirmed the checker replays note-24
fingerprints correctly and that no illegal division occurs, by reading the
checker's own code. I instead rebuilt the whole computation independently
(fresh jet solver, fresh polynomial construction, fresh `msolve` input
files) rather than auditing the existing code, which is a stronger form of
independence for exactly the kind of "did the CAS actually compute what the
prose claims" question this evidence class calls for.

## Exact scope

Fixed packet-13 q=3, `ell=0`, `r=2`, `[2,2,1,1]` two-double-zero profile,
generic `S != 1` chart, `K0 != K1` budget necessity. This excludes only
this fixed chart. The `K0=K1` stratum is handled by
`R30_Q3_TWO_TWO_ONE_ONE_KSAME_DELTA_CLOSURE`; the `S=1` chart is handled by
`R30_Q3_TWO_TWO_ONE_ONE_S1_RANKDROP_DELTA`. Together (see the exhaustiveness
discussion in my final report) these three results, plus the exhaustive
`B0`-pattern split in `R30_Q3_TWO_TWO_ONE_ONE_CONTACT_BUDGET`, close the
literal, root-separated, submersion, fixed-budget `[2,2,1,1]` two-double-
zero cell. Root collisions, `lambda=0`, other `A0` partitions, other
passports, and unrestricted JC2 remain open.
