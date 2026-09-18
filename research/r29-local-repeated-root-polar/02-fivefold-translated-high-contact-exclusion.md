# R29 note 02 — translated `[5,1]` high-contact exclusion

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_fivefold_translated_high_contact_exclusion.py`.

This closes the sole Hensel-contact branch left by note 01 and therefore
excludes the complete translated `[5,1]` opposite-face partition

```text
A0(u)=(u-alpha)^5(u-beta),   alpha != beta
```

inside the normalized smallest-source `q=3, ell=0` cell.

It does **not** close the other degree-six multiplicity partitions, `r>2`, the
`ell=1` passport, the immersed `g=1` endpoint, or unrestricted JC2.

## 1. Input from note 01

After all lower-contact strata have been excluded, note 01 reduces a putative
submersion to the dimensionless pair

```text
h(T,W)=
 -4A^2 T^2 W^3-4AD T^2 W^3+4A T^3 W^4
 -B T W+3B W^2+4B W+B
 +4D T^3 W^4-4D T^2 W^5
 -4T^4 W^5+4T^3 W^6+2T W^2 Y,

k(T,W)=
 -2A^3 T^2-A^2D T^2
 +6A^2 T^3 W-6A^2 T^2 W^2
 +4AD T^3 W-6AD T^2 W^2
 -6A T^4 W^2+8A T^3 W^3
 -B T+2B W+2B
 -3D T^4 W^2+8D T^3 W^3-5D T^2 W^4
 +4T^5 W^3-10T^4 W^4+6T^3 W^5
 -T^2Y+2T W Y,
```

under

```text
B D (A-1) != 0.
```

At `T=0`, the unique shared root is `W=-1`, with `h_W(0,-1)=-2B`, so there is
one Hensel branch

```text
W_*(T)=-1+w1 T+w2 T^2+...,
```

and note 01 proved

```text
I(F,G)=8+nu,
nu=ord_T k(T,W_*(T)).
```

The required opposite-infinity budget is `I=24`, hence a putative submersion
needs `nu=16`.

The point of this note is that one never reaches order 16:

```text
boxed: nu <= 6.
```

Consequently

```text
boxed: I(F,G) <= 14 < 24,
```

so the translated `[5,1]` partition is impossible.

## 2. First Hensel equations

Write

```text
k(T,W_*(T)) = K2 T^2 + K3 T^3 + K4 T^4 + ... .
```

The first two coefficients are

```text
K2=-E2/(4B),
K3=-E3/(4B),
```

with

```text
E2 = 8A^3B+4A^2BD+8A^2B+8ABD-B^2+4BD-4Y^2,

E3 = 8A^2B-32A^2Y+16AB-32ADY-B^2-4BY
     +8B-32DY-4Y^2.
```

Thus `nu>=16` implies in particular

```text
E2=E3=K4=K5=K6=0.                                   (1)
```

The checker constructs `W_*` recursively and obtains `K4,K5,K6` directly from
`h,k`; no precomputed Hensel formulas are imported.

## 3. The exceptional branch `A=-1` dies at `K5`

At `A=-1`, equations `E2=E3=0` become

```text
B^2+4Y^2=0,
4Y(B+8)=0.
```

Since `B!=0`, the first equation rules out `Y=0`, hence

```text
B=-8,
Y^2=-16.
```

Modulo `Y^2+16`, the next two Hensel equations reduce to

```text
K4 = (3/4)(4D+Y+8),
K5 = (1/4)(3DY+4D-Y+44).
```

If `K4=0`, then `D=-(Y+8)/4`, and the numerator of `K5` becomes

```text
48-8Y.
```

This is coprime to `Y^2+16`. Therefore no legal `A=-1` point satisfies even
`K2=...=K5=0`.

## 4. The branch `A!=-1`

Because `B!=0`, set

```text
y=Y/B.
```

Equation `E2=0` solves exactly for

```text
D = (-8A^3-8A^2+B(1+4y^2))/(4(A+1)^2).               (2)
```

After substituting (2), `E3=0` is

```text
8(A+1) S - B R = 0,                                  (3)
```

where

```text
S=4A^2 y+(A+1)^2,
R=4A y^2+4A y+A+32y^3+4y^2+12y+1.
```

There are two exact subbranches.

### 4a. Generic subbranch `R!=0`

Here (3) gives

```text
B=8(A+1)S/R.
```

Since `B!=0`, also `S!=0`. Substitute this and (2) into `K4,K5,K6`; after
clearing only the displayed legal denominators call the primitive numerators

```text
R4(A,y), R5(A,y), R6(A,y).
```

The exact elimination in the checker gives

```text
monic gcd_y(
  Res_A(R4,R5),
  Res_A(R4,R6)
)
=
 y^4 (2y+1)^4 (4y^2+1)^2 f6(y)^4,                   (4)
```

with

```text
f6(y)=1024y^6+512y^5+784y^4+288y^3
      +152y^2+40y+1.
```

Each factor in (4) is incompatible with the present legal branch:

```text
y=0       -> gcd_A(R4,R5,R6)=(A+1)^2,
y=-1/2    -> gcd_A(R4,R5,R6)=1,
4y^2+1=0  -> <R4,R5,R6,4y^2+1> contains A+1.
```

For the sextic factor, an exact Groebner reduction gives

```text
R^2 in <R4,R5,R6,f6>.
```

Hence every geometric common zero over `f6=0` has `R=0`, contradicting the
assumption of this subbranch. Thus `R!=0` has no solution of (1).

### 4b. Singular subbranch `R=0`

Equation (3), together with `A!=-1`, gives `S=0`. Necessarily `A!=0`, and

```text
y=-(A+1)^2/(4A^2).
```

Substituting this into `R=0` yields

```text
F(A)=A^6-14A^5-16A^4-16A^3-19A^2-10A-2=0.           (5)
```

Use (2) to eliminate `D` and substitute (5)'s parametrization into `K4,K5`.
Let `N4(A,B),N5(A,B)` be the primitive cleared numerators. Exact elimination
then gives

```text
gcd_A( Res_B(N4,N5), F(A) ) = 1.                    (6)
```

So the singular branch also has no point with `K4=K5=0`.

Combining 3, 4a and 4b proves that no legal parameter point can satisfy
`K2=...=K6=0`. Therefore `nu<=6`.

## 5. Consequence for the degree-six opposite face

Note 01 already removed every `[5,1]` stratum except the Hensel branch treated
here. Hence

```text
boxed:
A0(u)=(u-alpha)^5(u-beta), alpha!=beta,
can never supply the required opposite-infinity polar budget 24.
```

Together with the position-honest translated sixfold exclusion, the top two
degree-six multiplicity partitions are now closed:

```text
[6]   closed,
[5,1] closed.
```

The highest-value continuation is to reuse the same local budget/Hensel
accounting on `[4,2]` and `[4,1,1]`. Do not return to a generic degree-six
resultant first: localize at the multiplicity-four root, force the minimum
vanishing of the low source bands from the required local budget, and reduce
the remaining contact to the smallest Hensel system before eliminating.

Any exact survivor that still reaches local budget `24` should go immediately
to the R28 P-only generic-time/Newton-edge residue filter and then the
vertical-polar obstruction.

## 6. Evidence scope

**AUTHOR-PROOF:** reduction from note 01 to `nu=16`, the Hensel branch split,
the elementary `A=-1` contradiction, the `A!=-1` reduction (2)--(3), and the
logical use of the exact eliminations.

**EXACT-COMPUTATION-SCOPED:** reconstruction of `K2,...,K6`, factorization
(4), the three small-factor Groebner checks, the sextic `R^2` containment, and
the singular resultant gcd (6). All arithmetic is over `QQ` (with the
quadratic factor handled symbolically, not numerically).

Not established: `[4,2]`, `[4,1,1]` or lower partitions, `r>2`, `ell=1`, the
immersed `g=1` endpoint, unrestricted JC2, or a counterexample.
