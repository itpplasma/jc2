# R29 — Luna review of the `[3,2,1]` exceptional double-zero staircase

19 September 2026. **PASS after two scoped bookkeeping repairs; not a full
`[3,2,1]` closure.** JC2 remains **OPEN**. No dashboard files were edited.

## Frozen inputs

Base: `1b20e368dd0dbfb196261e04318f8a3f2f859d12`.

```text
21-triple-two-one-double-exceptional-staircase.md
                                         8fa39293318f909ad96f2e1244215a731973070e90b58904732baac799b3e0eb
check_triple_root_3_2_1_double_exceptional.py
                                         5db8c6c6be2475ebfc61a23b7367dff15c5b496de89ae57ef0aff7b043bb8048
19-triple-two-one-double-root-partial.md f448e1fa8d8aa3a0dabf7509f28ca1ac432a3e0f0cf9f7a6a6441b39b8d8af0b
check_triple_root_3_2_1_double_root_partial.py
                                         87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73
```

## Scoped repairs

The note now states the inherited partition separation `h+q=d-a!=0`; without
it the nominal triple root collides with the simple root and the stratum is
`[4,2]`. It also explicitly carries the remaining simple-root contribution:

```text
F(0,d)=A0'(d)=(h+q)^3*q^2 != 0,  I_d=0.
```

These are bookkeeping repairs only; the staircase algebra is unchanged.

## Fresh checker evidence

```text
PASS R29 [3,2,1] C1=2*h^3*q exceptional staircase
g6=P6/(2*h^3*q); g7 solves C2 uniquely
P6-reduced g8/g9 force l8=l9=0
P6-reduced g10 leaves Q coprime to the l8,l9 quotient
legal exceptional double-zero contribution: I_c <= 10
simple root d: F(0,d)=A0'(d)=(h+q)^3*q^2 is a unit; I_d=0
with triple root B(a)!=0: coupled total <= 12 < 24
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1] chart only
```

The checker reuses note 19's literal position-honest packet family and smooth
`F=0` graph, with only the legal smooth denominator `-2h^3q`. On the forced
double-zero locus, `b!=0`, `h*q!=0`, and `lambda=d0-2bc=-bc!=0`; hence `c!=0`
is legal as well. The displayed `g6` and `g7` formulas are exact, and `g7=0`
solves `C2` with coefficient `-2h^3q`, so no illegal division is made.

After `P6=0`, the numerators of `g8,g9` reduce in `b` to legal nonzero factors
times `L8,L9`; with `x=c/h`, `y=q/h`, this gives `l8=l9=0`. Their exact
lexicographic quotient has generators

```text
(2x+y^2-y-3)/2,
y*(3y^2-7y+3)/3.
```

The `g10` reduction has legal prefactor
`96*c^2*h^11*q^3*(2c-3h+q)`. The last factor cannot vanish on `P6=0` because
then `P6=-b^2`; the residual `Q` reduces to `-6y^2+3y-1`, coprime to
`3y^2-7y+3` (resultant `159`). Thus no legal simultaneous `g6,...,g10`
vanishing remains, and `I_c<=10`.

At the triple root `B(a)=b h^2!=0`, and the repaired separation keeps it a
true triple root, so the reviewed local rule gives `I_a=2`; the simple root has
`I_d=0`. Therefore the full exceptional allocation contributes at most

```text
I_a+I_c+I_d <= 2+10+0 = 12 < 24.
```

**VERDICT: PASS for this exceptional double-zero chart.** The simple-zero
double-root chart, other `[3,2,1]` allocations, other cells/partitions,
`r>2`, `ell=1`, the immersed endpoint, and unrestricted JC2 remain open.
