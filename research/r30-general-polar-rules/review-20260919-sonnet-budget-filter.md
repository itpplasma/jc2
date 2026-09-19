# Cross-model independent review — R30_Q3_TWO_TWO_ONE_ONE_CONTACT_BUDGET

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/22-q3-two-two-one-one-contact-budget.md
  sha256: 7b37b31b1ac89ccacfb26b6efe54fd154e60f4128be0de8bc4cadb0cce523066
research/r30-general-polar-rules/check_q3_two-two-one-one_budget_filter.py
  sha256: 5c49cb851fa9ad701a368ca0afcab1f3af2df698d58b0b3a65fc12d1faecd79b
```

Both hashes match the digests recorded in the Luna review
(`23-q3-two-two-one-one-contact-budget-luna-review.md`); no drift since that
review. Its two directly cited bridge inputs (`R27_Q3_SMALLEST_POLAR_BUDGET`,
`R30_Q3_TWO_TWO_TWO_ONE_ZERO_GENUS_DELTA`) are unchanged. Note that
`R27_Q3_SMALLEST_POLAR_BUDGET` (the 27/30/24 opposite-face budget and its
normalization bridge) is itself an inherited **CONDITIONAL** dependency,
reviewed only up to the stated zeroth-row/source normalization hypothesis
(`research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`);
this node's PASS is a filter conditional on that budget, not a closure of it.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-one-one_budget_filter.py`
→ **PASS** in 1.3s, output identical to the note's recorded transcript:

```text
PASS R30 q3 [2,2,1,1] position-honest contact-budget filter
simple A0 roots: no Psi_u branch at s=0; double-root contacts: 1/2/3/>=5
B0=0 closes below 24; one double-root zero forces I=23, delta>=11>10
two double-root zeros force both g5=0 via shared-fiber delta bridge
scope: literal [2,2,1,1], packet/submersion/budget assumptions retained
```

## Independent derivation

`review_20260919_sonnet_budget_filter.py` (this folder) re-derives the note's
three load-bearing claims by methods and code independent of the checker.

**(A) `g4=0` as a pure Euler identity.** For a *symbolic* `Psi=sum_{k=0}^4
s^k*F_k(u)` with `F_k` left as undetermined functions (no packet structure at
all), `4*Psi-s*Psi_s = sum_k (4-k)*s^k*F_k(u)` identically, so the `s^4`
coefficient vanishes for *any* packet with this quasi-homogeneous shape. This
shows `g4=0` is not an artifact of the double-root local expansion but a
structural consequence of writing `Psi` as a degree-4-in-`s` polynomial fed
into the fixed operator `4*Psi-s*Psi_s` — a fact the note states but does not
isolate this way.

**(B) `g1,g2,g3` by independent series reversion.** For 4 random rational
instances of `(aa,hh,cc,dd,b0,b1,b2,c0,c1,c2,d0)`, I solve
`Psi_u(s,rho+t)=0` for `t(s)=t1*s+t2*s^2+t3*s^3` by my own order-by-order
elimination (`sp.series` + `sp.solve` at each order, not the checker's
recursive `branch[]`/`known{}` machinery), substitute into
`G=4*Psi-s*Psi_s`, and expand `G(s,rho+t(s))` to order `s^4`. Comparing
against the closed forms `g1=3p`, `g2=2*J2`, `g3=J3` (rewriting the note's
`z*q^3/(4*w^5)` term as the manifestly rational
`A0'''(rho)*q^3/(48*w2^3)`, using `2*w*zeta=A0'''(rho)/6` so no actual square
root of `w2=A0''(rho)/2` is ever needed): **PASS, 4/4 trials**, exact
rational equality at every order, `g4=0` confirmed independently in each.

**(C) Capacity bound `10` re-derived from Euler characteristics.** Using
`chi(O_C)=1-p_a` and `chi(O_Chat)=R-sum(g_i)` for the normalization
`Chat -> C`, the exact sequence gives
`delta_total = p_a+R-1-sum(g_i)`, hence (since `sum(g_i)>=0`)
`sum_{p!=corner} delta_p <= p_a+R-1-delta_corner`; at
`(p_a,R,delta_corner)=(15,2,6)` this is exactly `10`. I re-verified this as a
symbolic identity in `(p_a,R,delta_corner,sum_g)` before substituting, so it
is not merely re-typing the note's arithmetic. I also re-checked the
two-double-zero row arithmetic `(I_low,I_high,delta_low,delta_high) in
{(2,22,1,11),(3,21,1,10),(5,19,2,9)}`, all exceeding capacity 10.

All three independent checks **PASS**.

## Verdict: PASS

Agreement with the Luna review: full agreement on the double-root contact
alternatives `1,2,3,5,>=6`, the exhaustiveness of the four `B0`
zero-distribution strata, the one-zero-stratum exclusion (`I=23` forces
`delta=11>10`), and the two-zero-stratum low-contact exclusion forcing
`I_a,I_(a+h)>=6` with sum `24`. I used a genuinely different derivation route
for the local jet (direct series reversion instead of the note's recursive
substitution) and an independent Euler-characteristic derivation of the
capacity-10 bound rather than re-tracing the note's own bookkeeping; both
reproduce the note's numbers exactly. No gap, illegal division, omitted
stratum, or quantifier drift found. No scoped-wording repair needed.

Exact scope confirmed unchanged: this is a contact-budget *filter* under the
literal packet-13, root-separation, submersion, `lambda!=0`, and fixed
24-unit-budget hypotheses (the last inherited CONDITIONAL from
`R27_Q3_SMALLEST_POLAR_BUDGET`). It excludes `B0=0`, both-nonzero, and the
one-double-zero strata, and forces `I_a,I_(a+h)>=6` in the two-double-zero
stratum, but does **not** close that stratum, other partitions/passports, or
unrestricted JC2, matching the note's stated boundary and the graph record.

## Lean scope comparison

`JC2Formal/R30/Q3TwoTwoOneOneBudget.lean` (`one_double_zero_impossible`,
`two_double_zero_low_contact_impossible`) formalizes only the pure
integer/delta arithmetic consumer: given the balance identity
`arithmeticGenus+componentCount = genusSum+cornerDelta+awayDelta+1`,
`componentCount<=componentCap`, and the contact-to-delta implications as
hypotheses, it derives `False` from the budget rows. The numeric constants in
`JC2Formal/R29/GenusDeltaBudget.lean` (`arithmeticGenus=15`, `cornerDelta=6`,
`componentCap=2`, `awayDeltaCap=10`, `oppositePolarBudget=24`) match the
note's `(4,6)`-fiber/genus-15/corner-delta-6/capacity-10/budget-24 numbers
exactly, consistent with my independent re-derivation in (C). The Lean file
is honestly narrower than the note in exactly the documented way: the packet
reconstruction, local Hensel alternatives (`g1..g4`), compactified-fiber
construction, and submersion-based horizontal-component pivots all remain
explicit hypotheses rather than derived Lean lemmas. No scope inflation
found.
