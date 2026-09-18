# R29 note 16 — position-honest `[3,1,1,1]` budget accounting

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_1_1_1_accounting.py`.

This note closes only the fixed normalized packet-13 cell
`q=3, ell=0, r=2` for the opposite-face partition `[3,1,1,1]`, using the
reviewed R29 multiplicity-three local bundle. It does not address `[3,3]`,
`[3,2,1]`, another source cell, or unrestricted JC2.

## Scope and established input

The literal opposite-face polynomial has degree six and, on this partition,
can be written at its actual root positions as

```text
A0(u)=(u-a)^3 (u-p)(u-q)(u-r),
```

with `a,p,q,r` pairwise distinct. The packet-13 strict-transform source has

```text
Psi(s,u)=A0(u)+s B0(u)+s^2 C0(u)+s^3 D0(u)+s^4 E0(u),
F=Psi_u,
G=4 Psi-s Psi_s.
```

The reviewed local R29 bundle gives the following complete bound at the actual
triple root `u=a` (all strata, including the projective tangent chart):

```text
repeated shared tangent / perfect cube:     I_a <= 14,
simple tangent, a=-1 or X=0:                I_a <= 12,
simple tangent, A2=0:                       I_a <= 12,
simple tangent, legal A2!=0:                I_a <= 13,
C1=D0=0 projective tangent chart:           I_a = 8.
```

The first line is R29 note 06; the middle lines are notes 07 and 09 together
with the reviewed generic `k7` filter; the last line is note 15. These are
used here as an already-reviewed local input. This note checks the remaining
partition-level bridge: the three simple roots contribute no opposite-infinity
strict-transform units.

## Simple-root accounting without source translation

At a simple root, for example `u=p`, position-honest localization uses
`v=u-p` but does not translate the source family. At the point `(s,v)=(0,0)`:

```text
F(0,p)=A0'(p)=(p-a)^3(p-q)(p-r) != 0,
G(0,p)=4A0(p)=0.
```

Thus `F` is a unit in the local ring at `(s,v)=(0,0)`. Consequently the local
intersection ideal `(F,G)` is the unit ideal and the strict-transform polar
contribution at `p` is exactly zero. The same calculation gives zero at `q`
and at `r`:

```text
I_p=I_q=I_r=0.                                      (1)
```

This is an exact local statement; it does not assume translation covariance,
generic coefficients, or a finite-field specialization. The checker rebuilds
the complete packet-13 coefficient relations symbolically and verifies the
three displayed derivatives over `Q[a,p,q,r]`.

## Budget consequence

The fixed normalized smallest `q=3, ell=0, r=2` polar budget requires `24`
additional strict-transform units at the opposite infinity point. For
`[3,1,1,1]`, (1) leaves only the triple-root contribution. Therefore

```text
I_a+I_p+I_q+I_r <= 14+0+0+0 = 14 < 24.             (2)
```

So no source in this exact partition can absorb the required opposite-infinity
budget. This closes `[3,1,1,1]` only at the stated fixed packet-13 scope.

## Evidence status and nonclaims

The simple-root identity and (2) are **AUTHOR-PROOF**, with the symbolic
position-honest replay in the companion checker. The bound `I_a<=14` is an
imported reviewed R29 local result, not reproved by this checker.

Not established here: `[3,3]`, `[3,2,1]`, any multiplicity-two partition,
`r>2`, `ell=1`, the immersed endpoint, arbitrary opposite-face degree,
the full submersion-coupled JC2 claim, or unrestricted JC2.

Run:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_3_1_1_1_accounting.py
```
