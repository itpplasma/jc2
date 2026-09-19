# Cross-model review — R30_Q3_TWO_TWO_ONE_ONE_KSAME_DELTA_CLOSURE (note 40)

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field
(`research/r30-general-polar-rules/41-q3-two-two-one-one-same-critical-value-delta-luna-review.md`).

19 September 2026. Independent second-opinion review of note 40.

## Frozen inputs

Base commit `6d6e57ecf555ae4a63da779d8fb05b05937ad8ab`.

```text
2b4810f4742668ec99c5b11a39e2f0ed790e9071be39b4a21d8ec6e2edd806e2  40-q3-two-two-one-one-same-critical-value-delta-closure.md
cb017ad30a9b0bf345ceedbae5ee0f0801adf055848039103f3bfd1f8d639516  41-q3-two-two-one-one-same-critical-value-delta-luna-review.md
9a08263b74a07fa0eb7cf325c581a72e55def4de9f0447b8dd8dba0c1b99df5b  check_q3_two-two-one-one_same_critical_value_delta.py
```
All three digests match the Luna review's frozen list exactly. This checker
was not touched by today's SageMath-10.9 repair (it is a pure arithmetic
oracle, no Sage subprocess call — confirmed by reading the file: no
`subprocess.run`).

## Inherited assumptions

Like the companion `KDIFF_BUDGET_BRIDGE` node, this closure is built on
note 22's compactification facts (arithmetic genus 15, corner delta 6, at
most two components, capacity 10) and the fixed budget `I0+I1=24`,
`I0,I1>=6`. These are inherited from the already-reviewed note 22, outside
my assigned scope; they enter at "each fiber has away-corner delta capacity
10," used here for a *single shared* fiber (both marked points on the
fiber `f_K = Psi - K*s^4`) rather than the two distinct fibers used by the
`KDIFF` bridge.

## Replay

```text
$ python3 check_q3_two-two-one-one_same_critical_value_delta.py
PASS R30 q3 [2,2,1,1] K0=K1 same-fiber delta closure
compactified fiber: genus 15, corner delta 6, away capacity 10
contact budget: I0+I1=24, I0,I1>=6; minimum delta sum = 11
scope: fixed packet-13 same-value stratum; other q3 strata remain OPEN
```
Exit 0, matches note 40/41 exactly.

## Independent derivation

The note's argument reduces to two checkable facts: (a) the shared-fiber
local forms have delta `floor(I_i/2)` (the same local-form fact used by the
`KDIFF` bridge, here applied twice on one fiber instead of once on two
fibers), and (b) the integer minimization
`min floor(I0/2)+floor(I1/2) = 11` over `I0+I1=24`, `I0,I1>=6`.

**(a)** I reused the same two independent delta-invariant algorithms
(Milnor number/branch-count via Singular's Groebner basis and `factorize`,
and Singular's `normal.lib` delta from the normalization) applied here
specifically to `n=12` and `n=13` — the two corner forms this node's
capacity-10 hypothesis actually needs (`Y^2+X^12` for `K!=0`, `Y^2+X^13`
for `K=0`), rather than repeating the full `n=4..17` sweep already done for
the `KDIFF` review:

```text
$ python3 review_20260919_sonnet_ksame_delta_closure.py
n= 12  delta_from_mu= 6  expected=6  match= 1
n= 13  delta_from_mu= 6  expected=6  match= 1
n= 12  normal.lib delta= ... 6
n= 13  normal.lib delta= ... 6
```

**(b)** I enumerated every integer `I0` from 6 to 18 (with `I1=24-I0>=6`)
and computed `floor(I0/2)+floor(I1/2)` directly, rather than relying on the
parity argument by hand:

```text
--- minimal floor(I0/2)+floor(I1/2) over I0+I1=24, I0,I1>=6 (brute force) ---
minimum value: 11 attained at (7, 17) (capacity is 10)
CONFIRMED: minimum delta sum is 11 > 10, so the same-critical-value
stratum is impossible for every integer contact split, not just a sample
PASS: independent delta-invariant and integer-minimization checks agree with note 40/41
```
Script: `review_20260919_sonnet_ksame_delta_closure.py` (sha256
`0c5cbc1a4bf11122fbea6eb4c4e1a8e1b3897774610a0b00cdbff0a5952883d7`).

The brute-force minimum (11, attained at `(7,17)` or symmetric points, and
also at `(11,13)`/`(13,11)` by the parity argument — both odd splits give
11) confirms the note's claim exactly: since `24` is even, `I0,I1` are
either both even (delta sum 12) or both odd (delta sum 11); no integer
split reaches 10, so the argument does not depend on which extreme is
tightest.

## Hunt for omitted strata / illegal divisions / quantifier drift

- The "distinct finite points" step (the two double roots are distinct, so
  the two marked singular points on the shared fiber are genuinely
  different points, not the same point counted twice) is stated correctly
  in both the note and the Luna review; I have no independent way to
  re-derive "the two double roots are distinct" beyond the pairwise-
  root-separation hypothesis, which is assumed throughout the whole q=3
  `[2,2,1,1]` chain (inherited, not reproved here).
- No division occurs in this node; it is pure geometric/integer reasoning.
- I checked for a hidden asymmetry between this node's "both branches on
  one fiber" bookkeeping and the `KDIFF` node's "two different fibers"
  bookkeeping: the away-corner capacity 10 is the *same* number in both,
  and it is used correctly in both cases (once per fiber, and here there is
  only one fiber to budget against, which is the harder case — this is why
  the `KSAME` minimum of 11 immediately exceeds 10, while the `KDIFF` case
  needed the two-branch split `floor(I_i/2)+2<=10` per fiber).

## Verdict

**PASS.** I agree with the Luna Max review's PASS verdict (no repair
needed, matching Luna). The two mechanisms (local-form delta invariants,
integer minimization) are independently confirmed by different algorithms
and by exhaustive enumeration rather than a single sample computation.

## Comparison with the Luna Max review

Same verdict, same scope. Luna's audit re-derived the away-corner capacity
from the normalization sequence and confirmed there is "no hidden `K=0`
exception" by checking both corner forms give delta 6; I independently
recomputed those same two delta invariants via two different CAS algorithms
and replaced the minimum-sum claim with an exhaustive brute-force check
instead of the parity argument stated in prose. No disagreement.

## Exact scope

Fixed packet-13 q=3, `ell=0`, `r=2`, `[2,2,1,1]` two-double-zero,
pairwise-separated, `lambda!=0`, submersion, fixed-budget scope,
`K0=K1`. This closes only the same-critical-value stratum. Other q=3
profiles, passports, source cells, and unrestricted JC2 remain open.
