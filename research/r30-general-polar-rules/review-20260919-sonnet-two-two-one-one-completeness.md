# Cross-model independent review — R30_Q3_TWO_TWO_ONE_ONE_COMPLETENESS_SYNTHESIS (note 48)

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field
(`research/r30-general-polar-rules/49-q3-two-two-one-one-completeness-luna-review.md`).

19 September 2026. This is the umbrella node for the q=3 `[2,2,1,1]`
opposite-face case split; per AGENTS.md an umbrella is where coverage gaps
hide, so this review centres on exhaustiveness rather than re-auditing
arithmetic already independently confirmed today in the four constituent
reviews.

## Frozen inputs

Base: worktree branch `task/review-completeness-synthesis-sonnet-20260919`
at `origin/main` commit `9db7376ec36b70bb131c954b6ad2739b1d85876a`.

```text
sha256                                                            file
b5a6effc3c0a301c62dfd7549413044412de5473670849a5d11308736da7a9d0  48-q3-two-two-one-one-completeness-synthesis.md
6338a5b6122a3b3882d9cc0ab58bbe08603bbe7f2c2e64922d8293f6897e405e  49-q3-two-two-one-one-completeness-luna-review.md
7b37b31b1ac89ccacfb26b6efe54fd154e60f4128be0de8bc4cadb0cce523066  22-q3-two-two-one-one-contact-budget.md
e37eaa7b1a13a83fd1f91e6f0f40ace8331b9104ef6e05f6d3ca4e7306acb3ef  38-q3-two-two-one-one-asymmetric-g567-filter.md
2b4810f4742668ec99c5b11a39e2f0ed790e9071be39b4a21d8ec6e2edd806e2  40-q3-two-two-one-one-same-critical-value-delta-closure.md
2ccb3e032b8c0af7c8126cad826879400e4d37e406bba76bad37365a3c772c9f  28-q3-two-two-one-one-rankdrop-delta-closure.md
```

`48`'s digest (`b5a6ef...`) matches exactly the digest recorded inside the
Luna review's own frozen manifest; `22`, `38`, `40`, `28` match the digests
cited in the four already-completed cross-model reviews of this chain's
`depends_on` nodes (`review-20260919-sonnet-budget-filter.md`,
`-asymmetric-g567.md`, `-ksame-delta-closure.md`, `-rankdrop-delta-closure.md`,
all read first per the task briefing, all already `PASS`). No drift found.

Note 48 has no dedicated checker of its own (pure synthesis, "adds no
elimination"); its "Replay list" cites 10 checkers belonging to its
ancestor nodes.

## Replay

All 10 checkers named in note 48's "Exact replay list" were replayed here,
sequentially, `timeout 300` each, from the frozen worktree:

```text
checker                                                    exit  time  status
check_q3_two-two-one-one_budget_filter.py                   0     1s   PASS
check_q3_two-two-one-one_g5_interpolation.py                 0     1s   PASS
check_q3_two-two-one-one_g5_projection.py                    0     1s   PASS (projection probes OPEN, as claimed)
check_q3_two_two_one_one_g5_legal_survivor.py                0     1s   PASS (legal (6,6) control, K0!=K1)
check_q3_two-two-one-one_different_critical_value_budget.py  0     0s   PASS
check_q3_two-two-one-one_g7_fingerprint.py                   0     1s   PASS
check_q3_two-two-one-one_asymmetric_g567_filter.py           0    59s   PASS (both g7 choices [-1])
check_q3_two-two-one-one_same_critical_value_delta.py        0     0s   PASS
check_q3_two-two-one-one_g56_rankdrop.py                     0     1s   PASS (g5-only OPEN; g5+g6 [-1] twice)
check_q3_two-two-one-one_g5_generic_saturation.py            0    16s   OPEN (msolve timeout, no certificate — as claimed)
```

Every transcript is byte-identical in substance to the note's own quoted
output (fingerprints `(15,193)`, `(22,780)`, `(23,993)` etc., divisor
`D=T*P*R*(S^2-4*P)*(S-1)*L`, `{6,18}` forcing, `K0-K1=(45p^2+95p+16)/12`).
No FAIL, no timeout at 300s (max observed 59s), no drift from the claimed
transcript. This matches the Luna review's own replay record exactly.

## Independent enumeration of the case split

`review_20260919_sonnet_two_two_one_one_completeness.py` (this folder, run
`python3 research/r30-general-polar-rules/review_20260919_sonnet_two_two_one_one_completeness.py`
from the frozen worktree), three checks written from scratch rather than
citing the note's own case names:

**(1) `B0` zero-pattern exhaustiveness, by degree count.** A quadratic has
at most 2 roots (fundamental theorem of algebra), so its zero set relative
to the two fixed double-root points `{p,q}` is exactly one of: identically
zero (`B0=0`, a genuinely separate degenerate case, since `B0=0` trivially
"vanishes" at `p,q` without the nonzero-quadratic local jet structure that
forces high contact); a nonzero quadratic missing both `p,q`; a nonzero
quadratic hitting exactly one of `p,q`; or a nonzero quadratic with zero
set exactly `{p,q}`. There is no fifth pattern for a degree-2 polynomial.
This is note 22/48's split verified independently from the algebra alone,
not by trusting the note's enumeration. **PASS.**

**(2) `K0=K1` shared-fiber delta-sum minimum**, by brute force over every
integer `I0` in `[6,18]` (`I1=24-I0>=6`) and independently by the parity
argument (24 even ⇒ `I0,I1` same parity ⇒ delta-sum is 12 if both even, 11
if both odd). Brute force gives minimum `11` at `(7,17)`; parity gives the
same `11`. Both exceed capacity `10` for **every** integer split — the note
does not need the specific extremal split to be the tightest. **PASS**,
matches notes 40/41 and my own review of that node.

**(3) Coverage-logic check — the actual gap hunt.** Note 48's prose lists
"Same value: K0=K1" then, under a separate top-level heading, "Generic
interpolation chart S!=1" and "Rank-drop chart S=1". Read narrowly, this
layout could suggest the `S=1`/`S!=1` split only partitions the `K0!=K1`
branch, leaving the `(K0=K1, S=1)` cell to depend on whichever closer
"wins" the ambiguity — exactly the kind of umbrella-assembly gap this
review is supposed to find. I re-derived, from each depends_on node's own
boundary/result text (not from note 48's paragraph order), which `(K,S)`
cell each closer actually covers:

- `KSAME_DELTA_CLOSURE` (note 40): its argument uses only the shared-fiber
  delta sum and the budget `I0+I1=24, Ii>=6` — no `S`-dependence anywhere.
  It closes `K0=K1` for **every** `S`, not just `S!=1`.
- `S1_RANKDROP_DELTA` (note 28, eq. (8)): explicitly covers "`K_low !=
  K_high`" and "`K_low = K_high`" in the **same** derivation (delta 2 or 3
  respectively, both giving `>=11>10`). It closes `S=1` for **every**
  `K0`-vs-`K1` relationship, not just `K0!=K1`.
- `ASYMMETRIC_G567` (note 38): its own boundary text says "generic `S!=1`
  chart under the `K0!=K1` budget necessity" — closes only `(K0!=K1,
  S!=1)`, exactly the fourth cell.

Enumerating all 4 cells of `{K0=K1,K0!=K1} x {S=1,S!=1}` against these
*actual* (not narratively-implied) scopes: every cell has a closer, with
deliberate double coverage at `(K0=K1,S=1)` (both `KSAME_DELTA_CLOSURE` and
`S1_RANKDROP_DELTA` independently close it) and no cell left open. **PASS**
— the apparent narrative ambiguity is not a real gap; the union of the
depends_on nodes' actual proved scopes is strictly wider than what the
prose section order suggests, not narrower.

## Exhaustiveness table

```text
Cell (retained hypotheses: packet-13, lambda!=0, submersion, pairwise-
separated roots, 24-unit budget)         | Closing node                          | Exactness
B0=0 identically                          | CONTACT_BUDGET (note 22)              | matches: contact<=3, total<24
B0 nonzero, misses both double roots      | CONTACT_BUDGET (note 22)              | matches: contact=1 each, total<24
B0 nonzero, hits exactly one double root  | CONTACT_BUDGET (note 22)              | matches: I=23 forces delta>=11>10
B0 nonzero, hits both (two-double-zero),  |                                        |
  K0=K1 (any S)                           | KSAME_DELTA_CLOSURE (note 40)         | matches exactly; no S-dependence
  K0!=K1, S!=1                            | ASYMMETRIC_G567 (notes 38/39)         | matches exactly (both g7 choices)
  K0!=K1, S=1 (subset of S=1 below)       | S1_RANKDROP_DELTA (note 28)           | matches (superset closure)
  S=1, any K0 vs K1                       | S1_RANKDROP_DELTA (note 28)           | matches exactly; covers K0=K1 too
Root collisions (P=0,R=0,S^2-4P=0)        | none — legal divisor factor, OPEN     | not closed, correctly flagged OPEN
lambda=0 (L=0, "vanishing leakage")       | none — outside corner hypothesis, OPEN| not closed, correctly flagged OPEN
Degree-drop outside legal divisor D       | none — note 48's "Degree-drop audit"  | correctly argues U=0/H=0 IS inside D
  (projection-only U=0,H=0 probes)        | explains only the projection-only     | (not divided out), so [-1] covers it;
                                           | probe itself stays OPEN               | the standalone probe stays OPEN
g5-only generic saturation                | none — 15s msolve timeout, OPEN       | correctly NOT used as an exclusion
Other A0 partitions / other passports     | none, OPEN                            | correctly flagged OPEN
r>2, ell=1                                | none, OPEN                            | correctly flagged OPEN
Source-to-packet normalization bridge     | none, OPEN (see below)                | shown structurally partial, not just open
```

## What the umbrella does and does not establish

The task briefing's second-half-reviewer summary — that the closures
exhaust only the fixed literal, root-separated, submersion, 24-unit-budget
two-double-zero cell, leaving root collisions, vanishing leakage,
degree-drop probes outside the chart, other partitions and passports,
`r>2`, `ell=1`, and the source-to-packet normalization bridge open — is
**confirmed**, and matches word-for-word the node's own `boundary:` field
in `docs/proof-graph.yaml` ("Projection-only probes, retained-pivot charts
outside the legal divisor, root collisions, lambda=0, other A0
partitions/passports, r>2, ell=1, and unrestricted JC2 remain open"). I
found nothing to correct in this list; my exhaustiveness table above
confirms each named-open item genuinely has no closer among the depends_on
nodes, and (per check (3) above) confirms the items the note does claim
closed genuinely are closed with no hidden fifth stratum.

The normalization-bridge partiality is independently confirmed structural,
not merely unproved: `research/r24-common-prefix/review-20260919-sonnet-q3-normalization-bridge.md`
(read today, part of this same reviewer's batch) derives the exact
transformation law `c_k = h_k/(alpha*(ab)^k)` for the diagonal bridge acting
on a nonconstant common prefix `h(T)`, showing `c_k=0 <=> h_k=0` for any
legal invertible diagonal `(a,b)`: no diagonal legal move can ever reach the
literal packet-13 chart from a source whose common prefix has degree `>=1`.
This is a structural exclusion of a whole class of sources from the chart
this umbrella's `[2,2,1,1]` closures operate on, confirming the umbrella's
own "not a source-to-packet or normalization theorem" disclaimer is not
merely cautious wording — the bridge really is only partial, by an
if-and-only-if computation, not by absence of proof.

## Hunt for specific failure modes

- **Cell claimed closed by a node whose own boundary excludes it**: none
  found. Checked all four depends_on boundary texts against note 48's use
  of them (see coverage-logic check above); each is used exactly within,
  or a genuine subset of, its own stated scope.
- **Quantifier drift from fixed instance to generic**: none found. Every
  closure stays at the fixed literal packet-13, `q=3, ell=0, r=2` instance;
  no node's PASS is stated for or silently extended to a generic/parametric
  family.
- **Inherited CONDITIONAL 24-unit budget entering silently**: not silent.
  Note 48 states the budget as a retained hypothesis explicitly and labels
  its own status "AUTHOR-PROOF / OPEN; not promoted"; the constituent
  `CONTACT_BUDGET` cross-model review independently flags
  `R27_Q3_SMALLEST_POLAR_BUDGET` as itself an inherited CONDITIONAL
  dependency. No node in this chain claims the budget is proved.
- **Unproved covariance**: none beyond the already-documented normalization
  bridge gap (reversibility of the diagonal map itself was independently
  checked in the r24 review, no gap found there).
- **Stratum absent from the split entirely**: none found; see the
  exhaustiveness table. The `B0=0`-identically case (distinct from
  "nonzero quadratic that happens to miss both marked roots") is correctly
  kept as its own case in note 22/48 and is not folded into a different
  pattern.

## Verdict: PASS

No repair needed. The assembly is an honest, non-inflated union of the four
already cross-model-reviewed constituent closures; the coverage-logic
check (item 3 above) shows the assembled scopes actually cover all four
`(K0-vs-K1, S)` cells with intentional redundancy, not a gap disguised by
the note's linear prose order. The g5-only timeout and the projection-only
probes are correctly excluded from the closure rather than smuggled in.
The claimed-open list matches the umbrella's actual proof-graph boundary
field exactly, and the normalization bridge is independently confirmed
structurally partial rather than merely unaddressed.

## Comparison with the Luna Max review

Same verdict (`PASS WITH SCOPE`, no repair). Luna's review re-derives the
capacity-10 bound from the normalization sequence, confirms the direct
g5/g6/g7 systems supersede the timed-out g5-only probe, and independently
recomputes all frozen-input digests. This review adds: (a) fresh replay of
all 10 checkers under the `timeout 300` protocol rather than trusting the
transcript quoted in the note; (b) a from-scratch degree-theoretic
exhaustiveness argument for the `B0` zero pattern, not tied to the note's
own case names; (c) the coverage-logic check (item 3), which is the one
genuine "does the umbrella's narrative order hide a gap" question the Luna
review does not explicitly address — resolved here as no gap, by reading
each constituent node's actual proved scope rather than the assembly
note's section headings; and (d) an explicit tie to the independently
confirmed structural (not merely open) partiality of the normalization
bridge. No disagreement with Luna's verdict or scope.

## Scope note on the `[4,2]` nodes named in the task briefing

`R30_Q3_FOUR_TWO_COMPLETENESS_SYNTHESIS`, `R30_Q3_FOUR_TWO_LINEAR_B_DEGREE_DROP`,
and `R29_Q3_FOUR_TWO_OTHER_ROOT_REPAIR` all currently lack a
`cross_model_review:` field, but none is listed by
`python3 scripts/live_dependency_set.py --gaps` (which reported exactly one
gap: this node). Tracing `scripts/live_dependency_set.py`'s roots (PLAN-named
frontiers, every `R30_Q3_TWO_TWO_*` node, and `../jc2-formal`'s recorded
`upstream_node(s)`), none of the three `[4,2]` nodes is reachable — they are
not PLAN-named, not `TWO_TWO_*`, and (checked against
`../jc2-formal/docs/proof-graph.yaml`) not cited as `upstream_node`/
`upstream_nodes` by any formal Lean module. Per the review policy in PLAN.md
("Historical nodes outside this set receive no automatic cross-model
campaign"), these three are correctly out of scope for this review and were
skipped rather than reviewed.

