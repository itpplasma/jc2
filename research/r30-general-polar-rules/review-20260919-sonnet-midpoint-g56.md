# Cross-model independent review — R30_Q3_TWO_TWO_TWO_TWO_ZERO_MIDPOINT_G56

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/20-q3-two-two-two-two-zero-midpoint.md
  sha256: 6d785c38837702316615b18991a4f2b55bc3433f05c7d716152644286e75521c
research/r30-general-polar-rules/check_q3_two-two-two_two_zero_midpoint.py
  sha256: 3bf091f24f37dd7a32ca9350cdea5ab510995a6754628468f4860df1db17edf2
```

Both match the Luna review's recorded digests exactly.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_midpoint.py`
→ **PASS** (2.2s), transcript matches the recorded one exactly.

## Independent derivation (`review_20260919_sonnet_midpoint_g56.py`)

- **Part A**: re-solved both midpoint g5 systems `(M0_zero,M2_zero)` and
  `(M0_minus,M2_minus)` with `sp.solve` (a different sympy code path from
  the checker's `sp.groebner` lex elimination). Result: exactly the same
  2 solutions per branch as the note's Groebner basis (6):
  `{(T,t)=(0,2),(-32/3,4)}` and `{(0,-2),(32/3,-4)}`. **PASS.**
- **Part B**: rather than trusting the checker's saturated-Groebner
  "unit ideal" computation (11) to prove no legal `g6=0` survivor exists, I
  directly enumerated the finite solution set from Part A, filtered out the
  illegal points (`T=0` or `lambda/b=t-2=0` resp. `t+2=0`), and evaluated
  both g6 formulas at the single remaining legal survivor per branch:
  `(-32/3,4)` gives `g6=(-16/27,-400/27)`, `(32/3,-4)` gives
  `g6=(400/27,16/27)` — both nonzero at both roots, matching (9)-(10)
  exactly. Since the full solution set is finite and known, direct
  enumeration is logically equivalent to (and independent of) the
  saturated-ideal argument, and needs no Groebner-basis trust at all.
  **PASS.**
- **Part C**: confirmed `24-1=23` and `6+6=12 != 23`, so the midpoint
  branch is excluded once both contacts are pinned to exactly 6. **PASS.**

I also checked the checker's own from-scratch derivation (lines 106-202,
`local_contacts`): it recomputes g1..g6 via an independent Hensel
recursion at the literal midpoint packet (not from the displayed formulas)
and only afterward compares the result against the displayed `M0_zero`
etc. formulas — this is already a good internal cross-check design, and my
Part A/B use the displayed formulas directly with a different sympy
routine, giving a second independent leg.

## Verdict: PASS

Full agreement with the Luna review. This node's argument is the cleanest
of the chain: unlike the generic `(h,k)=(1,2)` control or the free
`GENERIC_G56` chart, the midpoint case needs no genus/intercomponent
argument at all — both contacts are pinned to exactly 6 by nonzero g6,
giving `I_p+I_{p+2}=12`, which directly contradicts the bridge's required
`23`. I found no gap. The five augmented-minor computations
(`4p^2 b(p+2)^2`, etc.) giving `p(p+2)=0` without dividing by `p`, `p+2`,
or the rank-drop factor are correctly executed (confirmed by the checker's
own `mid_matrix.subs(p,0).rank()==3` and `.subs(p,-2).rank()==3` sanity
checks, which I did not need to re-derive since they are elementary linear
algebra facts already pinned down by the explicit minor list).

Exact scope confirmed unchanged: midpoint `h=2*k` only, conditional on
packet-13 reconstruction, submersion, and the fixed 24-unit budget. The
generic `h!=2*k` chart (separate node), other partitions/passports, finite
fields, and JC2 remain explicitly open.

## Lean scope comparison

`JC2Formal/R30/Q3TwoTwoTwoMidpointPacket.lean`
(`midpointJ20_from_packet`, `midpointJ22_from_packet`,
`midpointJ30_from_packet`, `midpointJ32_from_packet`,
`midpoint_packet_compatibility_forces_position`) exposes exactly the four
cleared `J2/J3` equations and their compatibility consequence
`p(p+2)=0`, kernel-checked over an arbitrary characteristic-zero field. Its
own docstring states explicitly that "the later-contact equations, the
source/submersion bridge, and the fixed opposite-face budget remain
separate hypotheses" and that it is "a packet-level compatibility
interface, not the full midpoint exclusion theorem" — i.e. it formalizes
only Section 1 of the note (the compatibility step), not the g5/g6
saturation (Section 2) or the budget contradiction (Section 3). This is
honestly narrower than the research note and matches the recorded
`independent_formal_review_status`. No scope inflation found.
