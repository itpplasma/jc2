# R29 note 16 — generic triple-root simple-tangent `k7` filter

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED over
characteristic zero.** JC2 remains **OPEN**.

Companion checker: `check_triple_root_generic_k7.py`.

## Scope and established facts

This note continues R29 notes 08 and 09 on the position-honest packet-13
triple-root family. The only branch considered here is the generic
simple-shared-tangent chart

```text
r=a+1,  c=b+3,  Y=X/c,
r*c*Y != 0,
lambda=c*(2-r)+3*r-4 != 0,
A2 != 0.
```

Notes 07--08 have already imposed `P2=0` and `k3=0`, and define the exact
Hensel branch `z_*(v)` by `H(v,z_*(v))=0`, `z_*(0)=1`. If

```text
K(v,z_*(v)) = k1*v+k2*v^2+k3*v^3+...,
```

then `k1=k2=k3=0` and `I(F,G)=6+ord_v K`. Note 08 reduces the fourth,
fifth, and sixth contact equations to a finite candidate set only after
pseudo-division by `A2`; this note keeps the original numerators and tests the
next contact directly.

The separate projective tangent `z=infinity`, namely `C1=D0=0`, is not hidden
in this finite-tangent normalization: the companion z-infinity repair gives
it the position-honest bound `I(F,G)=8`. The present note starts only after
that chart split.

## Literal extension through `k7`

The checker reconstructs the local family from note 08, over the exact
rational function field `Q(r,c,Y)`, and extends the same Hensel recursion one
order. The denominator audit is

```text
den(k4)=64*Y^2*c*r^2,
den(k5)=32*Y^4*c^2*r^3,
den(k6)=512*Y^6*c^3*r^4,
den(k7)=512*Y^8*c^4*r^5.
```

All displayed factors are nonzero on the stated chart. After primitive
normalization, the original contact numerators have fingerprints

```text
N4: total degree 10,  52 terms, degrees (c,r,Y)=(2,6,6),
N5: total degree 15, 170 terms, degrees (c,r,Y)=(3,9,9),
N6: total degree 20, 376 terms, degrees (c,r,Y)=(4,12,12),
N7: total degree 25, 706 terms, degrees (c,r,Y)=(5,15,15).
```

Here `N4` is the same primitive fourth-contact numerator as the `P4` of note
08. No pseudo-remainder is substituted into the `A2=0` branch.

## Exact characteristic-zero legal saturation

Introduce an auxiliary variable `q` and impose the expanded inverse equation

```text
q*r*c*Y*lambda*A2 - 1 = 0.                            (1)
```

The companion checker sends the four original equations

```text
N4=N5=N6=N7=0                                         (2)
```

together with (1) to `msolve` over characteristic zero. The exact output is

```text
[-1]:
```

Thus the augmented system has no solution in the algebraic closure of `Q`.
Equivalently, no point of the legal `A2!=0` chart reaches
`k4=k5=k6=k7=0`. Since `k1=k2=k3=0`, the generic chart has `ord_v K<=7` and
therefore

```text
I(F,G) <= 13 < 24.
```

This is a fixed packet-13, fixed triple-root chart certificate. It does not
use finite-field inference or a dimension count.

## Repair audit for the omitted `Y^2+1` projection factor

The corrected note-09 projection gcd contains an extra factor `Y^2+1`. This
factor belongs to the separate `A2=0` curve audit, not the saturated generic
calculation above. The exact identities in `Q[Y]/(Y^2+1)` are

```text
A2 = 12*r^2,
A1 = 32,                 S = -8*Y       (at r=0),
P4 = 32*(c-2),
N5 = -256*Y*(c-2),
N6 = -2560*(c-8)*(c-2),
lambda = 2*(c-2).                                  (3)
```

Hence `A2=0` forces `r=0`, already outside the legal coordinate chart. If
one continues formally to the projected point, `P4=N5=N6=0` forces `c=2`,
where `A1=32` is nonzero but `lambda=0`; it is exactly a leakage-zero point,
not a legal survivor. The companion audit checker verifies these identities
and the characteristic-zero `r` saturation independently.

## Evidence boundary

**AUTHOR-PROOF:** the contact-order implication and the legality of clearing
the displayed denominators; the interpretation of (1)--(2) as the stated
finite chart; and the conversion to the local bound `I<=13`.

**EXACT-COMPUTATION-SCOPED:** literal reconstruction through `k7`, all
fingerprints and denominators, the characteristic-zero `msolve` replay, and
the `Y^2+1` identities. Fresh independent review is required before any
dashboard promotion.

Not established: the `A2=0` curve beyond the separately audited factor,
complete exclusion of `[3,3]`, `[3,2,1]`, or `[3,1,1,1]` as global partitions,
other multiplicity partitions, `r>2`, `ell=1`, the immersed endpoint,
unrestricted JC2, or a counterexample.

Run:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_generic_k7.py
```
