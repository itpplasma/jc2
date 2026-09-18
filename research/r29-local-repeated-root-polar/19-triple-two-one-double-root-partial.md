# R29 note 19 — `[3,2,1]` double-root partial reduction

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_2_1_double_root_partial.py` (alias:
`check_triple_root_3_2_1_double_partial.py`).

This records a bounded, position-honest reduction for the fixed packet-13
cell `q=3, ell=0, r=2`. It is **not** a `[3,2,1]` closure. The simple-zero
double-root chart and the exceptional double-zero chart below remain OPEN.

At the actual roots write

```text
h=c-a != 0,       q=d-c != 0,       t=u-c,
h+q=d-a != 0,     A=t^2(t+h)^3(t-q).
```

The third separation `h+q!=0` is part of the `[3,2,1]` partition
hypothesis: without it, `d=a` and the nominal triple root is actually
quadruple. It is a partition divisor, not an extra Hensel division.

The global packet-13 coefficient relations are retained, including the
absolute position `c`; no source translation is used. Since

```text
F=Psi_t,       F_t(0,0)=-2h^3q != 0,
```

there is one smooth local critical graph `t=t(s)` and the local contribution
is `ord_s G(s,t(s))`, with `G=4Psi-sPsi_s`.

## Exact first coefficients

For a simple or double zero of the global quadratic band, write

```text
B=m t+b t^2,
D=(d0-bc)-bt,
lambda=m+d0-2bc.
```

The partition separation is `h*q*(h+q)!=0`. The Hensel denominators below
use only `h*q`; the simple-zero and double-zero charts additionally require
`m!=0` and `b!=0`, respectively, together with `lambda!=0`.

For `B=0`, exact composition gives

```text
g2=2C0,       g3=d0=lambda.                          (1)
```

Thus `I_c<=3` when `lambda!=0`. Together with the reviewed triple-root
bound `I_a<=14`, the complete `B=0` `[3,2,1]` stratum is below budget:

```text
I_a+I_c <= 14+3=17 < 24.                             (2)
```

For a simple zero at the double root (`m!=0`),

```text
g2=(4C0 h^3q+m^2)/(2h^3q).                            (3)
```

So contact beyond order two forces `C0=-m^2/(4h^3q)`, but the later simple-zero
Hensel system is not solved here. This is the OPEN chart needed for allocations
`(0,1)` and `(1,1)`.

For a double zero (`m=0,b!=0`),

```text
g2=2C0,
g3=d0-bc,
g4=0.                                                 (4)
```

On `C0=0,d0=bc`,

```text
g5=C1*b*(-C1+2h^3q)/(4h^6q^2).                       (5)
```

The branch `C1=0` has

```text
g6=-b^2/(2h^3q) != 0,                                 (6)
```

and hence `I_c<=6`. The remaining branch `C1=2h^3q` is OPEN beginning with
the next coefficient `g6`; no factor is divided out there. On the forced
double-zero locus, `lambda=d0-2bc=-bc`, so legality additionally requires
`bc!=0`.

At the remaining simple root `u=d`, position-honest localization gives

```text
F(0,d)=A0'(d)=(h+q)^3 q^2 != 0,
G(0,d)=0,
```

under `q*(h+q)!=0`. Thus `F` is a unit there and `I_d=0`; the allocation
totals below are the complete opposite-face totals for this partition.

## Shared-band accounting and precise gap

The reviewed triple-root input gives `I_a=2` when `B(a)!=0`, `I_a=3` when
`B(a)=0,B'(a)!=0`, and `I_a<=14` when `B` has a double zero at `a`. The
established `B(c)!=0` double-root contribution is `1`. Hence allocations
`(ord_a B,ord_c B)=(0,0),(1,0),(2,0)` have totals at most `3,4,15` and are
closed below the required `24`.

The remaining nonzero-band allocations are `(0,1)`, `(1,1)`, and `(0,2)`.
A uniform double-root lemma `I_c<=20` would close all three. This note proves
only the `C1=0` part of `(0,2)`; no `[3,2,1]` closure is claimed.

Not established here: the simple-zero chart, the `C1=2h^3q` chart, `[3,3]`,
other partitions, other source cells, or unrestricted JC2.
