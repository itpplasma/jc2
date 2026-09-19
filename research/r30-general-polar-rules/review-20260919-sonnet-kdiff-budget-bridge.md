# Cross-model review — R30_Q3_TWO_TWO_ONE_ONE_KDIFF_BUDGET_BRIDGE (note 34)

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field
(`research/r30-general-polar-rules/35-q3-two-two-one-one-different-critical-value-budget-luna-review.md`).

19 September 2026. Independent second-opinion review of note 34.

## Frozen inputs

Base commit `6d6e57ecf555ae4a63da779d8fb05b05937ad8ab`.

```text
b0db3890b4d17231cd955969c3b9d9b9167dc4afd0ffae301ad8e519e846b2f1  34-q3-two-two-one-one-different-critical-value-budget.md
63cba83017851995626383fd6d10f35944ae4f7ae18347ca3b605267051ce48a  35-q3-two-two-one-one-different-critical-value-budget-luna-review.md
2f1db9749b3656c45b5f5f16e6a00b8511e269456d5bda4dc3a1bf130d6bf0df  check_q3_two-two-one-one_different_critical_value_budget.py
7b37b31b1ac89ccacfb26b6efe54fd154e60f4128be0de8bc4cadb0cce523066  22-q3-two-two-one-one-contact-budget.md
```

All four digests match the Luna review's frozen list exactly (this checker
was not touched by today's SageMath-10.9 repair, since it is a pure
arithmetic oracle with no Sage subprocess call — confirmed by reading it:
it contains no `subprocess.run`).

## Inherited assumptions

This node is a geometric bridge built entirely on note 22's compactification
facts (arithmetic genus 15, corner delta 6, at most two global components,
no horizontal component, away-corner capacity 10) and on the fixed 24-unit
budget `I0+I1=24`, `I0,I1>=6`. I did not re-derive these facts myself; per
the task scope they are inherited from the already-reviewed note 22
(`R30_Q3_TWO_TWO_ONE_ONE_CONTACT_BUDGET`), outside the five nodes assigned
to me. They enter this node at the single point "each fiber has away-corner
delta capacity 10," which the delta arithmetic below is built on.

## Replay

```text
$ python3 check_q3_two-two-one-one_different_critical_value_budget.py
PASS R30 q3 [2,2,1,1] K0!=K1 budget bridge
compactified fiber: genus 15, corner delta 6, away capacity 10
distinct-value companion branch: Y^2+unit*s^4, delta 2
budget implication: I0,I1 >= 7 and at least one contact >= 12
scope: fixed packet-13 bridge only; generic S!=1 closure remains OPEN
```
Exit 0. This checker is an arithmetic oracle (it prints the geometric
conclusion; it does not itself derive the delta formula or run a symbolic
computation), matching what note 22/34/35 already say about it.

## Independent derivation

The note's mechanism has two independently checkable pieces: (a) the local
singularity type `Y^2+unit*s^I` has delta invariant `floor(I/2)` (used both
for the marked branch and for the `Y^2+unit*s^4` companion, delta 2), and
(b) the resulting integer arithmetic.

**(a) Delta invariants of explicit local equations.** I computed, for the
model `f=y^2-x^n`, the delta invariant by two methods independent of
whatever the notes used: the classical Milnor-number/branch-count formula
`2*delta = mu+r-1` (`mu` = `dim_C C[x,y]/(f_x,f_y)`, `r` = number of
irreducible/analytic branches, both computed by Singular's own Groebner
basis and `factorize`), and Singular's `normal.lib` delta invariant from
the actual normalization map — a second, independent algorithm in the same
CAS. Both agree with `floor(n/2)` for every `n` tested, including `n=4`
(the companion branch): `mu=3`, `r=2`, `delta=2`; `normal.lib` also reports
`2`.

```text
$ python3 review_20260919_sonnet_kdiff_budget_bridge.py
n= 4  delta_from_mu= 2  floor(n/2)= 2  match= 1
n= 6  delta_from_mu= 3  floor(n/2)= 3  match= 1
n= 7  delta_from_mu= 3  floor(n/2)= 3  match= 1
n= 12  delta_from_mu= 6  floor(n/2)= 6  match= 1
n= 13  delta_from_mu= 6  floor(n/2)= 6  match= 1
n= 17  delta_from_mu= 8  floor(n/2)= 8  match= 1
n= 4  normal.lib delta= ... 2
n= 12  normal.lib delta= ... 6
n= 13  normal.lib delta= ... 6

--- integer budget consequences (brute force) ---
survivors (I0,I1), sum=24, I_i>=6, floor(I_i/2)<=8: [(7, 17), (8, 16), ..., (17, 7)]
CONFIRMED: I0,I1 in [7,17] and max(I0,I1)>=12 for every integer solution
PASS: independent delta-invariant and integer-budget checks agree with note 34/35
```
Script: `review_20260919_sonnet_kdiff_budget_bridge.py` (sha256
`f0505721097bdb0aa46df73e08da799d8a7d0108fc0c8237af34b6e170e03b65`).

**(b) Integer consequences.** I enumerated every integer pair `(I0,I1)`
with `I0+I1=24`, `I0,I1>=6`, and `floor(I_i/2)<=8` (the capacity-10 bound
minus the companion branch's delta 2), rather than trusting the by-hand
algebra. The survivor set is exactly `{(7,17),(8,16),...,(17,7)}`: every
survivor has both coordinates in `[7,17]` and `max(I0,I1)>=12`, confirming
the three numeric claims in note 34/35 (`I_i<=17`, `I_i>=7`,
`max(I0,I1)>=12`) exhaustively rather than at a single sample point.

## Hunt for omitted strata / illegal divisions / quantifier drift

- The note is careful to attribute the no-horizontal-pivot and
  two-component facts to note 22's *exhaustive* `B0` zero-pattern split,
  not to an unfiltered `B0` — this is exactly the repair the Luna review
  already made, and I found no further quantifier drift beyond it.
- No division occurs; this node is pure geometric/integer reasoning, so
  there is no legal-locus division to audit for illegality.
- The `K=0` vs `K!=0` corner-form distinction (`Y^2+X^12` vs `Y^2+X^13`,
  both delta 6) is handled correctly: I checked both values (`n=12,13`)
  independently and both give delta 6, so there is no hidden `K=0`
  exception, matching the Luna review's explicit statement to that effect.
- Covariance: the argument treats `K_j-K_i` as a fixed nonzero constant
  once `K0!=K1` is assumed; this is the correct use of the hypothesis and
  does not smuggle in anything about the generic locus.

## Verdict

**PASS.** I agree fully with the Luna Max review. Both the delta-invariant
mechanism and the integer arithmetic are independently confirmed by
different algorithms (Milnor-number/branch-count, `normal.lib`, and
brute-force integer enumeration) rather than by re-checking the notes'
own arithmetic by hand.

## Comparison with the Luna Max review

Same verdict, same scope. Luna's audit re-derived the away-corner capacity
`15+2-1-6=10` from the normalization sequence and confirmed the `K=0`/`K!=0`
corner cases directly from note 22; I instead independently computed the
delta invariants from the explicit local equations via two CAS algorithms,
and replaced the "if I0 were 6, I1 would be 18" spot-check with an
exhaustive integer enumeration. No disagreement; this is complementary
verification of the same claim by a different method, not a different
derivation of a different claim.

## Exact scope

Fixed packet-13 q=3, `ell=0`, `r=2`, `[2,2,1,1]` two-double-zero stratum,
`K0!=K1`, submersion, fixed 24-unit budget. This closes only the
"both `g6` equations and one designated `g7` equation are necessary"
implication for that stratum. It does not close generic `S!=1`, does not
classify `K0=K1` (handled by the companion node
`R30_Q3_TWO_TWO_ONE_ONE_KSAME_DELTA_CLOSURE`), does not prove the stronger
`9..15` range, and does not address other partitions/passports or
unrestricted JC2.
