# R29 note 15 — triple-root `C1=D0=0` chart at infinity

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_z_infinity_chart.py`.

This note repairs one omitted projective tangent in R29 note 05. It is a local
chart repair only; it does not close any multiplicity-three partition.

## First invalid bridge

On the high-contact triple-root stratum of note 05, put `B=bv^2` and `C0=0`.
The chart `s=vz` has

```text
K0(z)=3f+2bz+C1 z^2,
H0(z)=4f+3bz+2C1 z^2+D0 z^3.
```

The assertion that no common finite root implies `I(F,G)=6` omits the
projective tangent `z=infinity`. A common point there occurs exactly when
`C1=D0=0`. This is a legal stratum only with `b!=0`, because the leakage
identity is then `lambda=D0-ab=-ab`.

## Exact chart repair

For `C1=D0=0`, the finite `F` branch has

```text
z=-3f/(2b),       H0(z)=-f/2 != 0,
```

and therefore contributes order `3`. Use the companion chart
`v=s^2 t`. Its leading forms are

```text
s^-3 F |_(s=0)=b(2t-1),
s^-5 G |_(s=0)=b t(3t-1).
```

The `F` branch is `t=1/2`, where the leading value of `G/s^5` is `b/4 !=0`,
so it contributes order `5`. Hence the exact local contribution on this
omitted legal stratum is

```text
I(F,G)=3+5=8.                                      (1)
```

Thus note 05’s `I=6` statement must be read as applying away from
`C1=D0=0`; the omitted stratum is still safely below the packet-13 budget
`24` and does not enter the finite common-tangent Hensel chain of notes 06--09.

As an exact witness, `(a,d,e,f,b,C2)=(1,0,0,1,1,0)` has `lambda=-1` and the
local resultant has order exactly `8` in `s`.

## Evidence scope

The branch count (1) is a local Newton-chart calculation from the literal
position-honest packet-13 family. The checker verifies the displayed leading
forms and the exact legal witness resultant. It makes no partition-level or
unrestricted JC2 claim.

Run:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_z_infinity_chart.py
```
