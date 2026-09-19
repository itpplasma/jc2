# Cross-model independent review — R30_Q3_TWO_TWO_ONE_ONE_S1_RANKDROP_DELTA

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/28-q3-two-two-one-one-rankdrop-delta-closure.md
  sha256: 2ccb3e032b8c0af7c8126cad826879400e4d37e406bba76bad37365a3c772c9f
```

matches the Luna-recorded digest exactly. This node has **no dedicated
checker**: it is a proof bridge combining the already-reviewed
`R30_Q3_TWO_TWO_ONE_ONE_CONTACT_BUDGET` (notes 22/23) and
`R30_Q3_TWO_TWO_ONE_ONE_G56_RANKDROP` (note 27) results. Its graph `checker:`
field points to `check_q3_two-two-one-one_g56_rankdrop.py`, which I already
replayed byte-for-byte against the frozen transcript under the
`R30_Q3_TWO_TWO_ONE_ONE_G56_RANKDROP` review
(`review-20260919-sonnet-g56-rankdrop.md`); I do not repeat that replay here.

## Independent derivation (proof audit)

`review_20260919_sonnet_rankdrop_delta_closure.py` (this folder). Since this
node is pure mathematical bridging (no exact-computation payload of its
own), the independent work is auditing the two nontrivial logical/geometric
steps rather than replaying a script.

**(A) Is `{6,18}` really forced, not just consistent?** The note asserts
"at least one local contact is exactly 6" from note 27's exclusion of
simultaneous `g5=g6=0`, then "the budget forces the pair to be `{6,18}`". I
re-derived this from the plain *definition* of contact order (`I` = index
of the first `n != 4` with `g_n != 0`; `g4 = 0` always by the Euler identity
independently confirmed in the `R30_Q3_TWO_TWO_ONE_ONE_CONTACT_BUDGET`
review) rather than taking the note's phrasing on faith: `g6(rho) != 0`
given `g5(rho)=0` is *equivalent* to `I_rho=6` by definition, so "not both
`g6=0`" is equivalent to "`I_a=6` or `I_(a+1)=6`". I then enumerated, by
direct integer search, every pair `(I_a,I_(a+1))` with sum `24`, both
`>= 6`, and at least one equal to `6`: the unique unordered solution is
**`{6,18}`**. (Note: sum `24` forces this immediately once one value is
pinned to `6` — I confirmed both values are exactly forced, not merely
compatible with the "at least one is 6" statement.)

**(B) Is `delta(Y^2+s^I=0)=floor(I/2)` actually correct?** I re-derived this
from the classical *definition* of the delta invariant
(`dim_C(normalization ring/local ring)`), independent of the note's own
Morse-form assertion: for odd `I` (`Y^2=s^I` irreducible, a monomial curve
`(t^2,t^I)`), delta equals the gap count of the numerical semigroup
`<2,I>`, which I computed by brute-force enumeration and confirmed equals
`(I-1)/2` for `I=5,7,9`. For even `I` (the cases actually used: `4,6,18`),
`Y^2-s^I` factors into two smooth branches `y=\pm s^{I/2}` (each
`delta=0`), meeting with intersection multiplicity
`ord_s(2s^{I/2})=I/2`; branch-additivity gives total `delta=I/2`. Both
independently confirm `floor(I/2)` for every `I` used in the note
(`4,6,18`).

**(C) Capacity arithmetic.** `delta_high=floor(18/2)=9`; `delta_low` is
either `floor(4/2)=2` (`K_low != K_high`) or `floor(6/2)=3`
(`K_low = K_high`). Both `9+2=11` and `9+3=12` exceed the independently
re-derived capacity `10` (from the `R30_Q3_TWO_TWO_ONE_ONE_CONTACT_BUDGET`
review's Euler-characteristic re-derivation).

All three legs **PASS**; no gap found in either the combinatorial forcing
of `{6,18}` or the delta-invariant claim, which I re-derived from first
principles rather than merely re-stating.

## Verdict: PASS

Agreement with the Luna review: full agreement on the position-honest
setup (simple-root pivots `A0'(c),A0'(d)`, double-root pivots `B0'(a)=-b`,
`B0'(a+1)=b`), the `{6,18}` forcing, the shared-`K_high`-fiber Morse
analysis, and the exceeded-capacity conclusion in both the `K_low=K_high`
and `K_low!=K_high` cases. I go beyond the Luna review by independently
re-deriving both nontrivial claims ({6,18}-forcing and
`delta=floor(I/2)`) from first principles/definitions rather than auditing
the note's own stated logic, and by exhaustively enumerating the integer
solution space in (A) rather than trusting "the budget forces" as asserted.
No gap, illegal division, omitted stratum, or quantifier drift found. No
scoped-wording repair needed.

Exact scope confirmed unchanged: this closes only the `S=1` rank-drop chart
at the fixed `q=3, ell=0, r=2` packet-13 scope, separately at `a=0` and
`a=-1`, under the packet/submersion/leakage/24-unit-budget hypotheses
inherited from notes 22-24,27 (the last resting on the inherited
CONDITIONAL `R27_Q3_SMALLEST_POLAR_BUDGET`). It does **not** close the
generic `S!=1` saturation probe, other partitions, or unrestricted JC2.

## Lean scope comparison

No separate Lean file exists for this specific bridge combination; its two
algebraic ingredients are the ones already formalized and independently
verified under `R30_Q3_TWO_TWO_ONE_ONE_CONTACT_BUDGET`
(`JC2Formal/R30/Q3TwoTwoOneOneBudget.lean`, in particular
`two_double_zero_low_contact_impossible`, whose hypothesis pattern
`(iLow,iHigh) in {(2,22),(3,21),(5,19)}` with `iLow+iHigh=24` is exactly
the finite case list my part (A) reproduces by exhaustive search for the
complementary `{6,18}`-forcing question) and
`R30_Q3_TWO_TWO_ONE_ONE_G56_RANKDROP`
(`JC2Formal/R30/Q3TwoTwoOneOneRankDrop.lean`). No Lean theorem currently
states the `{6,18}`-specific delta contradiction itself (the `Y^2+s^I=0`
Morse/delta-invariant step is not formalized); this is consistent with the
project's anticipatory-formalization policy of formalizing arithmetic
consumers first. No scope inflation found.
