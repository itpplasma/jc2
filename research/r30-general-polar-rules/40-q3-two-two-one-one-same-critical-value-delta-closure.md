# R30 note 40 — q=3 `[2,2,1,1]` same-critical-value delta closure

19 September 2026. **AUTHOR-PROOF candidate; independent Luna review
required.** This is the complementary geometric closure to note 38.

## Statement

In the literal packet-13 q=3, `ell=0`, `r=2` `[2,2,1,1]` two-double-zero
stratum, assume the reviewed fixed-budget hypotheses

```text
I0 + I1 = 24,       I0 >= 6,       I1 >= 6,
```

and suppose the two marked branches have the same order-four resonant value,
`K0=K1=K`. The reviewed note-22 compactification facts give arithmetic genus
15, corner delta 6, at most two global components, no horizontal component,
and away-corner delta capacity 10 for the fiber

```text
f_K(s,u)=Psi(s,u)-K*s^4.
```

Both marked branches lie on this same fiber. The Euler identity and parameter
Morse splitting give local deltas

```text
delta_0=floor(I0/2),       delta_1=floor(I1/2).
```

For integer contacts with sum 24 and each at least 6,

```text
floor(I0/2)+floor(I1/2) >= 11 > 10.
```

The two finite points are distinct because the two double roots are distinct.
Thus the same-critical-value stratum is impossible under the fixed packet
hypotheses. No later-contact CAS or stronger `9..15` range is needed.

## Scope and nonclaims

This uses the reviewed note-22 literal compactification and submersion facts;
it is not a uniform native theorem. Together with note 29 (`S=1`) and note 38
(`S != 1`, `K0 != K1`), it supplies the fixed normalized q=3,
`[2,2,1,1]` partition closure at the stated packet-13 scope. Other
partitions/passports, source cells, rank data outside this profile, and
unrestricted JC2 remain open.

Verification:

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_same_critical_value_delta.py
```
