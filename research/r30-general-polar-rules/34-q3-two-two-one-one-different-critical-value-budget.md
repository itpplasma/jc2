# R30 note 34 — q=3 `[2,2,1,1]` different-critical-value contact bound

19 September 2026. **AUTHOR-PROOF candidate; independent Luna review
required.** This is a conditional geometric bridge, not a closure of the
generic `S != 1` chart.

## Statement

Work in the literal packet-13 q=3, `ell=0`, `r=2` `[2,2,1,1]` profile,
under the position-honest hypotheses and the fixed opposite-face budget

```text
I0 + I1 = 24,       I0 >= 6,       I1 >= 6.
```

Assume the two marked double-root branches have distinct order-four
resonant critical values, `K0 != K1`, and assume the reviewed packet
compactification facts from note 22: every relevant fiber has arithmetic
genus 15, corner delta 6, at most two global components, no horizontal
component, and therefore away-corner delta capacity 10.

The budget and `I0,I1 >= 6` hypotheses put us in note 22's exhaustive
both-double-zero stratum `B0=beta*(u-a)*(u-a-h)`, `beta != 0`; thus the
no-horizontal pivots and component bound used here are the reviewed facts for
that literal stratum, not an assumption about the excluded `B0` distributions.

Then each marked contact satisfies

```text
I0 <= 17,       I1 <= 17,
```

and hence the budget forces

```text
I0 >= 7,       I1 >= 7.
```

Consequently both `g6` equations are necessary. Since the sum is 24, at
least one contact is at least 12, so at least one of the two branches also
has `g7 = 0`. This is the only later-contact necessity claimed here; the
stronger `9 <= I_i <= 15` range remains open.

## Fiber calculation

Choose the fiber through branch `i`, namely

```text
f_i(s,u) = Psi(s,u) - K_i*s^4.
```

The branch `i` has `I_i >= 6`, so the Euler identity and parameter Morse
splitting give a local singularity with delta
`floor(I_i/2)`. At the other marked branch `j`, the distinct resonant value
gives

```text
f_i(s,u_j(s)) = (K_j-K_i)*s^4 + O(s^5),
```

with a nonzero leading coefficient. The same Morse splitting therefore gives
the local form `Y^2 + unit*s^4`, whose delta is 2. These two points are away
from the common infinity corner, so

```text
floor(I_i/2) + 2 <= 10.
```

Thus `I_i <= 17`. If one contact were 6, the other would be 18, which is
forbidden; the lower bound `I_i >= 6` from note 22 therefore improves to 7
at both roots. The elementary integer sum then gives `max(I0,I1) >= 12`,
which supplies the stated one-branch `g7` necessity.

## Scope and nonclaims

The argument depends on the reviewed compactification/no-horizontal-
component facts and on the fixed packet-13 budget. It does not prove those
facts for arbitrary native sources, does not classify the `K0=K1` stratum,
does not close generic `S != 1`, and does not address other partitions,
passports, or unrestricted JC2. The next exact system may use both `g6`
equations and one designated `g7` equation, while retaining all legal
rank-drop and degree-drop strata.

Verification:

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_different_critical_value_budget.py
```
