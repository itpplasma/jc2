# R29 — Luna review of the `[3,2,1]` double-root partial reduction

19 September 2026. **PASS after two scoped repairs; not a `[3,2,1]`
closure.** JC2 remains **OPEN**. No dashboard files were edited.

## Frozen inputs

Base: `e0712a489bdf6733d3084a4d31cb834bc9b3fe07`.

```text
19-triple-two-one-double-root-partial.md
                                         f448e1fa8d8aa3a0dabf7509f28ca1ac432a3e0f0cf9f7a6a6441b39b8d8af0b
check_triple_root_3_2_1_double_root_partial.py
                                         87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73
check_triple_root_3_2_1_double_partial.py
                                         c32e0bc6e8e7eab4611b607e5ffee7dcf1c7a56992309cba74211d96cef3b2cf
03-four-two-exclusion.md                  5d7fc0f0efbc55fd7474477070f07ab8787c1bd13df84f3b0df7b92652a9df09
check_four_two_exclusion.py               6ef3c1f1c9743800f5f40adf38444d8c391146f310cba3544cf0c09781d0c49e
```

## First gaps and repairs

The original candidate stated only `h!=0,q!=0`. The `[3,2,1]` hypothesis also
requires `h+q=d-a!=0`; otherwise `d=a` and the nominal triple root is actually
quadruple, so the imported triple-root bound is inapplicable. The note and
checker now state this partition separation explicitly.

The allocation totals also require the remaining simple root to contribute
zero. The repaired checker verifies, without source translation,

```text
F(0,d)=A0'(d)=(h+q)^3*q^2 != 0,
G(0,d)=0,
```

so `F` is a local unit and `I_d=0` under the partition separations.

## Fresh evidence

Both checker names pass with the repaired packet:

```text
PASS R29 [3,2,1] position-honest double-root partial reduction
B=0: g2=2*C0, g3=d0=lambda; local contribution <=3
simple B-zero: g2=(4*C0*h^3*q+m^2)/(2*h^3*q)
double B-zero: g5=C1*b*(-C1+2*h^3*q)/(4*h^6*q^2)
double B-zero, C1=0: g6=-b^2/(2*h^3*q) != 0
OPEN: simple-zero chart and double-zero C1=2*h^3*q chart
partition separations: h*q*(h+q) != 0
simple root d: F(0,d)=A0'(d)=(h+q)^3*q^2 is a unit; I_d=0
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1] local chart only
```

The alias checker emits the same output. The exact packet-13 reconstruction
retains `c,h,q`, uses `F_t(0,0)=-2h^3q`, and divides only by the displayed
legal smooth-branch factor. The coefficient identities are therefore valid on
the stated simple-zero (`m!=0`) and double-zero (`b!=0`) charts with
`lambda!=0`; the exceptional `C1=2h^3q` branch is not divided away.

The reviewed dependencies also pass: the triple-root Newton/perfect-cube/
special-strata, corrected `A2=0`, generic `k7`, and `z=infinity` checkers;
the `[4,2]` double-root control; and the R27 smallest-q3 budget checker.

## Allocation verdict

The remaining simple root has `I_d=0`. For the quadratic band `B`, degree two
leaves the following closed allocations:

```text
B=0:                         I_a+I_c <= 14+3 = 17;
(ord_a B,ord_c B)=(0,0):    I_a+I_c <= 2+1  = 3;
(1,0):                       I_a+I_c <= 3+1  = 4;
(2,0):                       I_a+I_c <= 14+1 = 15.
```

All are below the imported R27 opposite-face requirement `24`. The nonzero
open allocations are exactly `(0,1)`, `(1,1)`, and `(0,2)`. The note proves
the `C1=0` subbranch of `(0,2)` with `I_c<=6`; the simple-zero chart and the
`C1=2h^3q` double-zero chart remain open. A uniform `I_c<=20` would close
those three because their triple-root bounds are respectively `2,3,2`.

**VERDICT: PASS for this partial reduction after the two repairs.** No
`[3,2,1]` closure is claimed. The review does not cover `[3,3]`, other
partitions or source cells, `r>2`, `ell=1`, the immersed endpoint, or JC2.
