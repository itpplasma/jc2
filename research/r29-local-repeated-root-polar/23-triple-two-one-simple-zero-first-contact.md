# R29 note 23 — `[3,2,1]` simple-zero first-contact reduction

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_2_1_simple_zero_first_contact.py`.

This note gives only the first exact Hensel/contact reduction in the
`ord_c B=1` chart of the fixed packet-13 cell `q=3, ell=0, r=2`. It is not a
`[3,2,1]` closure and does not claim a local bound after the `g_5` pivot.

## Position-honest chart

At the actual roots use

```text
h=c-a != 0,       q=d-c != 0,       h+q=d-a != 0,
t=u-c,
A=t^2(t+h)^3(t-q).
```

The third separation `h+q!=0` belongs to the `[3,2,1]` partition: otherwise
the nominal triple root collides with `d` and the stratum is `[4,2]`. It is
not a Hensel denominator. At the double root take the simple-zero quadratic
band

```text
B=m t+b t^2,      m!=0,
D=(d0-bc)-bt,
lambda=m+d0-2bc.
```

The absolute position `c` is retained. The literal packet-13 `C` and `E`
relations are reconstructed from the global source, as in note 19. With
`F=Psi_t` and `G=4Psi-sPsi_s`,

```text
F_t(0,0)=-2h^3q,
```

so the local critical graph `t=t(s)` is unique after localization at `h q`.
The legal chart is

```text
h*q*(h+q)*m*lambda != 0.
```

No division by `lambda` or `h+q` is made below.

## First exact contacts

Write `G(s,t(s)) = sum g_n s^n`. Literal exact composition gives

```text
g1 = 0,
g2 = (4*C0*h^3*q+m^2)/(2*h^3*q),
g4 = 0,
```

and

```text
g3 = -N3/(8*h^7*q^3),
N3 = -4*C1*h^4*m*q^2 + 8*b*c*h^7*q^3
     -2*b*h*m^2*q - 8*d0*h^7*q^3 - h*m^3 + 3*m^3*q.
```

Therefore contact through order three forces, using only the already-legal
`h*q` localization,

```text
C0 = -m^2/(4*h^3*q),
d0 = -C1*m/(2*h^3*q) + b*c - b*m^2/(4*h^6*q^2)
     -m^3/(8*h^6*q^3) + 3*m^3/(8*h^7*q^2).
```

The leakage condition is retained, not inverted away. On this forced locus it
is

```text
lambda = m-b*c-C1*m/(2*h^3*q)-b*m^2/(4*h^6*q^2)
         -m^3/(8*h^6*q^3)+3*m^3/(8*h^7*q^2) != 0.
```

After substituting the displayed `d0`, the next coefficient has the exact
form

```text
g5 = (K5*C2 + R5_0)/(128*h^15*q^7),
K5 = 16*h^5*m*q^3*H5,
H5 = -4*C1*h^4*q^2 - 4*b*h*m*q + 4*h^7*q^3
     -3*h*m^2 + 9*m^2*q.
```

Here `R5_0` is the exact numerator at `C2=0` after the same `d0`
substitution; the companion checker constructs and verifies its expanded
polynomial directly from the literal packet-13 family. Thus this notation is
not a numerical or finite-field abbreviation.

This gives the first position-honest pivot split:

* If `H5!=0`, then `K5!=0` because `h*q*m!=0`, and `g5=0` uniquely fixes
  `C2=-R5_0/K5`. This division is made only on the explicitly stated
  `H5!=0` subchart.
* If `H5=0`, no `C2` division is legal; order-five contact additionally
  requires the separate exact equation `R5_0=0`. This exceptional branch is
  open here.

For the shared-band allocation `(ord_a B,ord_c B)=(1,1)`,

```text
B(a)=h*(b*h-m),
```

so `m=b*h` (and then `b!=0`). The pivot specializes to

```text
H5 = h^2*(-4*C1*h^2*q^2 - 3*b^2*h + 5*b^2*q + 4*h^5*q^3).
```

Since `h!=0`, the parenthesized factor is the equivalent shared-band pivot.
For `(ord_a B,ord_c B)=(0,1)`, the complementary condition is `m!=b*h`;
the generic formulas above remain unchanged.

## What this closes and what remains

At the other simple root,

```text
F(0,d)=A0'(d)=(h+q)^3*q^2 != 0,
```

so `I_d=0`. The reviewed triple-root local rule gives `I_a=2` when
`m!=b*h` and `I_a=3` when `m=b*h`. Consequently the first-contact data give
the following finite reductions:

```text
g2 != 0                         => I_c=2,
g2=0, g3 != 0                   => I_c=3,
g2=g3=0, g5 != 0                => I_c=5,
g2=g3=g5=0                      => I_c>=6, later contacts OPEN.
```

The corresponding coupled totals are at most `5,6,7/8`, respectively, all
below the required affine budget `24`. The unresolved locus consists of the
forced `C0,d0` equations together with `g5=0`, split by `H5!=0` versus
`H5=0`; no local bound or characteristic-zero saturation is asserted there.

Evidence is exact-computation-scoped over `Q` for the displayed finite
coefficients and the checker’s literal reconstruction. No finite-field
inference, generic-dimension argument, source translation, or unrestricted
JC2 conclusion is used. Other partitions, source cells, the later
`H5!=0` contacts, and the `H5=0` exceptional branch remain outside scope.
