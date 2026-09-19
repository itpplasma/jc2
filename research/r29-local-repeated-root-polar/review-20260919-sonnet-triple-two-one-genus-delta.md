# Cross-model independent review — R29_Q3_TRIPLE_TWO_ONE_GENUS_DELTA_CANDIDATE

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r29-local-repeated-root-polar/36-triple-two-one-genus-delta-candidate.md
  sha256: b6effa0f5a73c9f2bd1825b58989336776824b206f884b364a914c637a2b0956
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_genus_delta_candidate.py
  sha256: 7eac4486b1662bb71418ad9f960f6ace1021ba871a2eb082513fbe6cae532502
```

Both match the Luna review's frozen digests exactly; no drift.

## Replay

`timeout 300 python3 check_triple_root_3_2_1_genus_delta_candidate.py` →
**PASS** in 0.9s, output identical to the recorded transcript (bidegree
`(4,6)`, corner `H_VV=2`, corner value `-K*x^12+lambda*x^13+O(x^14)`, delta
6 with branch counts 2/1, position-honest node identities exact).

## Independent derivation (`review_20260919_sonnet_triple_two_one_genus_delta.py`)

This node, like its r30 analogue, mixes checked algebra with unformalized
but standard singularity theory. I re-derived every part independently,
using different code paths from the checker throughout (`sp.series`/
`sp.solve` instead of `compose_truncated`, a fresh Taylor expansion instead
of the checker's `Poly(...).terms()` calls, and first-principles
derivations for the parts the checker does not touch algebraically at all).

- **Corner algebra.** Rebuilt `H(X,V)`, confirmed `H(X,X^2)` matches the
  claimed formula, confirmed `ord_X(H_V` on the parabola`)>=8` (actual: 8),
  and `H_VV(0,0)=2` — all via direct substitution/differentiation, not the
  checker's truncated-composition helper. **PASS.**
- **Corner delta, both cases, from scratch.** `K!=0`: `Y^2=X^12=(Y-X^6)
  (Y+X^6)`, two smooth branches meeting to order `ord_X(2X^6)=6` — computed
  directly, not via the checker's Groebner `split_ideal`. `K=0`: `Y^2=X^13`,
  a cusp; delta via the Sylvester-Frobenius formula `(p-1)(q-1)/2` for
  coprime semigroup generators `(2,13)` gives 6, cross-checked by a fresh
  brute-force gap count (also 6) — independent of the checker's semigroup
  set-builder. **PASS, both methods agree.**
- **Arithmetic genus, from cohomology.** Verified `p_a=15` via
  `chi(O_C)=chi(O)-chi(O(-4,-6))=1-15=-14`, i.e. `h^1(O_C)=15` given
  `h^0(O_C)=1`. I explicitly checked the crux point the note's phrase
  "including reducible fibers" depends on: `h^0(O_C)=1` (genuine scheme
  connectedness, not just an assumption) follows from
  `H^1(O_{P1xP1}(-4,-6))=0` by Künneth (both cross terms vanish because one
  factor is `H^0` of a negative-degree line bundle on `P1`), independent of
  whether `C_K` is irreducible. This underlies the normalization identity
  `15=sum g_i+sum delta_p-R+1` used later, regardless of `R`.
- **A crux point checked carefully: reducedness of `f_K` despite `A0`
  having repeated roots at `s=0`.** `A0=(u-a)^3(u-c)^2(u-d)` has repeated
  roots, so `f_K(0,u)=A0(u)` is *not* squarefree as a one-variable
  polynomial — this does **not** imply `f_K` has a repeated *factor* as a
  bivariate polynomial (a curve can have singular points in a fiber without
  being non-reduced there; that is exactly the premise of the later local
  branch analysis at `a` and `c`). The actual argument is: submersion makes
  `P-K` squarefree in `(x,u)` directly (a repeated factor would force both
  partials to vanish along an infinite affine locus); the substitution
  `x^4 f_K(1/x,u)=P(x,u)-K` transfers this squarefreeness to `f_K` on
  `s!=0`; and `f_K(0,u)=A0(u)!=0` rules out an extra factor of `s` itself
  (the only way squarefreeness could fail exactly at `s=0` without already
  contradicting the `x!=0` computation). I worked through this chain by
  hand and found it sound; it is the same logical structure as "Localization
  and the absence of an `s` factor" in the note, stated more explicitly here.
- **Horizontal-component exclusion and shared node, fresh symbols.**
  Independently verified: `A0'(d)=(h+q)^3q^2!=0`; `A0'(c)=A0'(a)=A0''(a)=0`
  (double/triple root); `B0'(c)=m`; `B0(a)=h(bh-m)` (nonzero exactly when
  `m!=bh`, ruling out `a` as horizontal directly, no submersion needed);
  `B0'(a)=m-2bh`, which equals `-m!=0` on `m=bh` (submersion argument
  applies there instead). Rebuilt the quadratic part of `f_K` at `(0,a)` on
  `m=bh` from a fresh Taylor expansion (not reusing `local_at_a` from the
  checker): confirmed it equals exactly `s*(-bh*v+C(a)*s)`, an ordinary
  node since the `v`-coefficient `-bh!=0`. **All PASS.**
- **Numeric eta(X) replay, independent Newton solver, fresh random
  instances.** At 3 random rational parameter tuples (seed 20260919, not
  the note's two fixed prime tuples) and both `K=0` and `K!=0`, solved
  `H_V=0` order-by-order with `sp.solve` (not `compose_truncated`) through
  order 13 and confirmed `eta(X)=H(X,V_*(X))=-K*X^12+lambda*X^13+O(X^14)`
  exactly in every case: **6/6 matches.**

## Verdict: PASS

Full agreement with the Luna review; no unsupported bridge found. Every
algebraic identity and every singularity-theory step was independently
re-derived by a different method (different code paths, a brute-force
cross-check of the Sylvester-Frobenius delta formula, and an explicit
cohomological justification of connectedness that neither the note, the
checker, nor the Luna review states in this much detail, though it is
implicit in "including reducible fibers"). The reducedness-transfer
subtlety above was the item I checked most carefully, since a fiber with
repeated affine roots secretly harboring a non-reduced component would
invalidate the whole genus computation; I found no such gap.

## Exact scope

Unchanged: conditional on the packet-13 source reconstruction, the affine
submersion hypothesis, and the imported 24-unit opposite-face polar budget.
**The budget enters explicitly and only in Section 5** ("Under submersion
the 24-unit budget requires `I_a+I_c=24`"): this is the inherited
`R27_Q3_SMALLEST_POLAR_BUDGET` result, status **CONDITIONAL**
(`research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`,
itself independently audited in
`research/r24-common-prefix/audit-20260919-sonnet-polar-budget.md`). Every
other section (bidegree/genus, corner delta, component bound, contact-to-
delta identity) is unconditional exact algebra/standard singularity theory
at this fixed cell and does not depend on the budget. This candidate
excludes only the two remaining simple-zero `[3,2,1]` allocations
`(0,1),(1,1)`; it does not by itself close `[3,2,1]`, other partitions,
other cells, or unrestricted JC2.

## Comparison with the Luna review

No disagreement; same conclusions on every numbered step. Luna's review is
organized as a 6-point sequential bridge audit reusing the checker's own
verified identities as anchors; mine is a from-scratch parallel derivation
using different tools at each step (series/solve instead of
compose_truncated, brute-force gap counts instead of Groebner ideals, an
explicit cohomological connectedness argument neither review states
explicitly but which is required for the genus formula to apply to a
possibly-reducible curve). Both reviews independently flag the same crux
items: the "no horizontal component" argument at all three points, and the
budget-to-delta contradiction arithmetic (`I_c>=22` and `I_c>=21`
respectively, both exceeding the cap of 10 once the ordinary node's delta 1
is added on the shared allocation).

## Lean scope comparison

`JC2Formal/R29/GenusDeltaBudget.lean` is a **pure arithmetic consumer**:
`arithmeticGenus:=15`, `cornerDelta:=6`, `componentCap:=2`,
`awayDeltaCap:=10`, `oppositePolarBudget:=24` are recorded as plain `Nat`
definitions matching the note's `p_a=15`, `delta_infinity=6`, `R<=2`,
`sum delta_p<=10`, and `I_a+I_c=24` exactly. Crucially, `oppositePolarBudget`
is **not** asserted unconditionally usable: every theorem that needs it
(`complementary_ic_ge_22`, `shared_ic_ge_21`, and the two
`*_allocation_impossible` theorems) takes `h_budget : ia+ic=oppositePolarBudget`
as an explicit **hypothesis**, so any concrete instantiation must separately
supply a proof tracing back to the CONDITIONAL `R27_Q3_SMALLEST_POLAR_BUDGET`
result — the Lean file does not silently bake in the budget as an
unconditional fact. Likewise `h_balance`, `h_contact_to_delta` (the
`floor(I_c/2)` identity, equation (9) of the note), `h_deltaC_le`/
`h_local_le` (that the specific local deltas are part of the bounded sum),
and `h_node` (the ordinary-node delta 1) are all hypotheses, not proved
facts — matching the module's own docstring that it "does not prove
compactification, normalization, component counting, or contact-to-delta
statements." I checked the arithmetic itself (`awayDelta_le_ten`,
`complementary_ic_ge_22`, `shared_ic_ge_21`, and the two contradiction
theorems) by hand: all are correct `omega`-checkable consequences of the
stated hypotheses and match the note's Section 5 arithmetic exactly
(`22<=ic` from `ia=2, ia+ic=24`; `21<=ic` from `ia=3`; `11<=deltaC` and
`awayDelta<=10` giving a contradiction when `deltaC<=awayDelta`; similarly
`10<=deltaC` plus `nodeDelta=1` against the same cap). No scope inflation:
the Lean file is strictly narrower than the research note, exactly as its
docstring claims.
