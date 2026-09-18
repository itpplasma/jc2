# R29 note 04 — uniform multiplicity-four opposite-face exclusion

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_uniform_fourfold_exclusion.py`.

This strengthens note 03.  The square-cofactor relation used there is not
needed: **every** multiplicity-four root in the complete packet-13 smallest
`q=3, ell=0, r=2` source family has strict-transform polar contribution at
most `14`.  Consequently both degree-six partitions `[4,2]` and `[4,1,1]`
are excluded at once.

## 1. Position-honest fourfold local family

At a multiplicity-four root `u=a`, put `v=u-a` and write

```text
A0=v^4(v^2+d v+e),   e!=0.
```

The literal packet-13 relations give exactly the local family recorded in note
03:

```text
Psi=A+sB+s^2 C+s^3 D+s^4 E,
A=v^4(v^2+d v+e),
B=b v^2,
C=C0+C1 v+C2 v^2
  +(-2a^2+2ad-2e)v^3 +(2a-2d)v^4-2v^5,
D=D0-bv,
E=(-C1+aC2+a^4-a^2e)
  +(-C2-2a^3+a^2d)v
  +(3a^2-2ad+e)v^2+(-2a+d)v^3+v^4.
```

As in note 03, low contact is already harmless: `B0(a)!=0` gives local
intersection `3`, `B0(a)=0,B0'(a)!=0` gives `4`, the branch `b=0` gives at
most `9`, and for `b!=0` the weight-`(1,2)` blowup

```text
s=v^2 z,   F=Psi_v=v^3 K,   G=4Psi-sPsi_s=v^4 H
```

has

```text
K(0,z)=2(bz+2e),
H(0,z)=4e+3bz+2C0 z^2.
```

High contact therefore forces

```text
C0=b^2/(4e).
```

At the unique shared root `z0=-2e/b`, let `z_*(v)` be the Hensel branch of
`H=0` and

```text
nu=ord_v K(v,z_*(v)).
```

The exact local intersection formula remains

```text
I(F,G)=6+nu.                                           (1)
```

The first contact equations are those of note 03:

```text
C1=-b^2 d/(4e^2),                                     (2)
C2=2D0 e/b+b^2(d^2-e)/(4e^3),                        (3)
8D0 d e^4+8a^2 b e^4-8ab d e^4-b^3d^3+2b^3de=0.    (4)
```

The next coefficient is `(4d/e)` times (4).

## 2. The d=0 branch stops at contact five

If `d=0`, equation (4) forces `a=0`.  Substituting (2)--(3) into the exact
Hensel branch, the first four coefficients of `K(v,z_*(v))` vanish and the
fifth cleared coefficient is

```text
16 b^3 e^4 !=0.
```

Thus

```text
d=0  ==>  nu=5,  I(F,G)=11.                          (5)
```

No further exceptional subbranch exists.

## 3. d!=0: dimensionless contact system

For `d!=0`, use the weighted scaling of note 03 and set `d=1`.  Equivalently
one may work with the rational invariants

```text
A=a/d,   E=e/d^2,   T=b^2/d^7.
```

Here `T E !=0`.  Solving (4) gives

```text
D0=-A^2 B+A B+B^3(1-2E)/(8E^4),
```

with `T=B^2`, while (2)--(3) determine `C1,C2`.  Let `F_n(A,T,E)` be the
primitive numerator of the coefficient of `v^n` in the resulting
`K(v,z_*(v))`.  The checker reconstructs the Hensel branch from `H`, rather
than importing these polynomials.

The coefficients through order four vanish identically.  A contact of order at
least nine would therefore require

```text
F5=F6=F7=F8=0.                                       (6)
```

We now show that (6) has no point with `T E !=0`.

### 3a. A=0

After dividing only the legal powers of `T`, exact Groebner reduction gives

```text
GB(F5/T, F6/T, F7/T^2; T,E) = {T, E^5}.              (7)
```

Hence there is no solution with `T E !=0`.

### 3b. A!=0

Eliminate `T` pairwise.  The exact resultants have the form

```text
Res_T(F5,F6) = -16384 A^3 E^16 G56,
Res_T(F5,F7) =  131072 A^6 E^24 G57,
Res_T(F5,F8) = -4194304 A^4 E^24 G58.
```

For `A E !=0`, a common solution of (6) therefore gives
`G56=G57=G58=0`.  Eliminating `A` and taking the monic gcd gives the compact
certificate

```text
gcd_E(Res_A(G56,G57), Res_A(G56,G58))
  = E^12(E-1).                                        (8)
```

Since `E!=0`, necessarily `E=1`.  At `E=1`, however,

```text
GB(F5,F6,F7,F8; A,T)
 = {(8A^3+T)/8, A T, T^2}.                            (9)
```

Thus `T=0`, again contradicting the legal branch.

Equations (7)--(9) prove

```text
boxed:  b!=0, e!=0  ==>  nu<=8,
```

and therefore, by (1),

```text
boxed: every multiplicity-four root contributes at most 14.}  (10)
```

This bound is independent of the quadratic cofactor discriminant and of the
leakage scalar; it is stronger than the partition-specific computation in note
03.

## 4. Degree-six consequences

For `[4,1,1]` the two remaining roots are simple, hence they contribute no
additional strict-transform intersection on the exceptional divisor.  Equation
(10) gives total extra opposite-infinity contribution at most `14<24`.

For `[4,2]`, the separate double root has `B0!=0` when `b!=0`, hence contributes
exactly one; together with (10) the total is at most `15<24` (and the `b=0`
branch was already bounded in note 03).

Thus

```text
boxed:
[4,2] and [4,1,1] are both impossible for a critical-point-free
packet-13 q=3 source.
```

The `[4,2]` conclusion independently subsumes note 03's square-specific
elimination.

## 5. Next frontier

The degree-six opposite-face list now has

```text
[6]       closed,
[5,1]     closed,
[4,2]     closed,
[4,1,1]   closed.
```

The next uniform target is multiplicity three.  Derive one position-honest
local polar bound at a triple root and apply it simultaneously to `[3,3]`,
`[3,2,1]`, and `[3,1,1,1]`.  Only after all multiplicity-three partitions are
closed should the multiplicity-two partitions be attacked.

## 6. Evidence scope

**AUTHOR-PROOF:** the use of note 03's local family and Newton reduction, the
split `d=0`/`d!=0`, the implication from the contact certificates to the bound
`I<=14`, and the partition accounting.

**EXACT-COMPUTATION-SCOPED:** the fifth-contact coefficient in the `d=0`
branch, reconstruction of `F5,...,F8`, the Groebner certificates (7),(9), the
pairwise resultant factorizations and the elimination gcd (8).  All arithmetic
is exact over `QQ`; the checker re-derives the Hensel coefficients from the
literal local family.

Not established: multiplicity-three or multiplicity-two partitions, `r>2`,
`ell=1`, the immersed `g=1` endpoint, unrestricted JC2, or a counterexample.
