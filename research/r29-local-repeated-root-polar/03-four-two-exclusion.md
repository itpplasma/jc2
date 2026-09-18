# R29 note 03 — reusable multiplicity-four reduction and complete `[4,2]` exclusion

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_four_two_exclusion.py`.

This continues the packet-13 opposite-infinity polar programme after the complete
`[6]` and `[5,1]` exclusions.  The point is twofold:

1. derive one position-honest local normal form at an arbitrary multiplicity-four
   root, reusable for both `[4,2]` and `[4,1,1]`;
2. use the extra double-root geometry in `[4,2]` to close that partition
   completely.

No source translation is used.

## 1. Literal local family at a fourfold root

Let the multiplicity-four root of the packet-13 opposite face be `u=a`, put
`v=u-a`, and write

```text
A0=v^4(v^2+d v+e),   e!=0.                            (1)
```

Thus the quadratic cofactor contains the other two roots.  The complete
packet-13 coefficient relations, localized at the actual root, give

```text
Psi=A+sB+s^2 C+s^3 D+s^4 E,

A=v^4(v^2+d v+e),
B=b v^2,

C=C0+C1 v+C2 v^2
  +(-2a^2+2ad-2e)v^3 +(2a-2d)v^4-2v^5,

D=D0-bv,

E=(-C1+aC2+a^4-a^2e)
  +(-C2-2a^3+a^2d)v
  +(3a^2-2ad+e)v^2+(-2a+d)v^3+v^4.                  (2)
```

Here `B=bv^2` is forced as soon as one asks for more than the low generic
intersection: if `B0(a)!=0` the local polar intersection is `3), and if
`B0(a)=0`, `B0'(a)!=0` it is `4`.  Since `deg B0<=2`, the only possible
high-contact stratum is the displayed double zero.

The terminal leakage scalar remains

```text
lambda=D0-a b !=0.                                   (3)
```

The strict-transform polars are

```text
F=Psi_v,   G=4Psi-sPsi_s.                            (4)
```

## 2. The branch b=0 is uniformly too small

If `b=0`, (3) gives `D0!=0`.

- If `C0!=0`, weights `wt(v)=1, wt(s)=2` give initial ideal
  `(v^3, 4e v^4+2C0 s^2)`, hence `I(F,G)=6`.
- If `C0=0, C1!=0`, the two Newton edges contribute `6` and `2`,
  hence `I(F,G)=8`.
- If `C0=C1=0`, the edge `4e v^4+D0 s^3` is coprime of type `(4,3)`;
  `F` has order `9` on its parametrization, hence `I(F,G)=9`.

Therefore every multiplicity-four root with `b=0` contributes at most `9`.
At a separate double root the same `b=0, D0!=0` Newton calculation contributes
at most `3`.  Consequently the `[4,2]` partition has total extra
opposite-infinity contribution at most `12<24` in the `b=0` branch.

## 3. Uniform b!=0 Hensel reduction

Assume `b!=0`.  Put

```text
s=v^2 z,qquad F=v^3 K(v,z),qquad G=v^4 H(v,z).
```

At `v=0`,

```text
K(0,z)=2(bz+2e),
H(0,z)=4e+3bz+2C0 z^2.                              (5)
```

If `C0!=b^2/(4e)`, these initial forms have no common root, and the two
finite Newton branches give

```text
I(F,G)=6.                                            (6)
```

Thus every branch capable of carrying the missing polar budget must satisfy

```text
C0=b^2/(4e).                                         (7)
```

Then

```text
H(0,z)=(bz+2e)(bz+4e)/(2e).                          (8)
```

The root `z=-4e/b` is transverse to `K).  At the shared root
`z0=-2e/b`, `H_z(0,z0)!=0`, so there is a unique Hensel branch
`z_*(v)=z0+O(v)`.  If

```text
nu=ord_v K(v,z_*(v)),
```

then the two local branches give the exact formula

```text
I(F,G)=6+nu.                                         (9)
```

The first contact equations are especially small.  Successive vanishing gives

```text
C1 = -b^2 d/(4e^2),                                  (10)

C2 = 2D0 e/b + b^2(d^2-e)/(4e^3),                   (11)
```

and the next independent equation is

```text
8D0 d e^4+8a^2 b e^4-8ab d e^4
-b^3 d^3+2b^3 d e=0.                                (12)
```

The following coefficient is `(4d/e)` times (12).  If `d=0`, (12) forces
`a=0`, and the next contact coefficient is nonzero; hence high contact has
`d!=0`.  Solving (12) for `D0` and taking the next coefficient reduces the
general fourfold problem to one further explicit polynomial equation.  This is
the reusable starting point for `[4,1,1]`.

## 4. Specialize to [4,2]

For `[4,2]` the quadratic cofactor is a square, so

```text
d^2=4e,qquad d!=0.                                  (13)
```

Write

```text
d=rho^2,quad e=rho^4/4,quad
a=A rho^2,quad b=B rho^7,qquad B!=0.
```

After (10)--(12),

```text
C1=-4B^2 rho^8,
C2=-(A^2-A-40B^2)rho^6/2,
D0=-B(A^2-A-16B^2)rho^9.                            (14)
```

The leakage condition (3) becomes

```text
B(A^2-16B^2)!=0.                                     (15)
```

At the second, double root, `B0` is nonzero because `B0=bv^2` and the roots
are distinct.  Hence its strict-transform polar intersection is exactly `1`.
Packet 13 requires total extra opposite-infinity contribution `24`, so the
fourfold root would have to contribute `23`.  By (9),

```text
nu=17.                                               (16)
```

## 5. Exact elimination of the high-contact branch

Set `rho=1` after the nonzero scaling above and form the exact dimensionless
`K,H` from (2), (7), (14).  The Hensel expansion at the shared root
`z=-1/(2B)` has its first four contact coefficients zero by construction.
The fifth is

```text
-[P5(A,B)]/(16B^4),
```

where

```text
P5=A^4+32A^2B^2+32AB^2-4096B^4+12B^2.              (17)
```

Thus (16) forces `P5=0`.

Now compute

```text
R(v)=Res_z(K,H).
```

The finite shared branch contributes the Hensel contact; the third `z`-root is
the nonlocal branch at infinity and contributes a fixed nonnegative valuation.
Therefore `nu>=17` forces, in particular, the coefficients of `v^11` and
`v^12` in `R` to vanish.

Modulo `P5`, the exact `v^11` coefficient is

```text
-512 B^8 Q11,
```

with

```text
Q11=
74A^3-1760A^2B^2+15A^2-3424AB^2+6A
+141312B^4+164B^2.                                   (18)
```

Let `R12=[v^12]R`.  Exact characteristic-zero Groebner reduction gives

```text
Groebner(P5,Q11,R12; A,B) = {A, B^2}.                (19)
```

Hence every common zero has `B=0`, contradicting (14).  The legal high-contact
branch is empty.

Combining the `b=0` bound, the generic `b!=0` bound, and (19) proves

```text
boxed:
A0 has multiplicity partition [4,2]
  ==> the packet-13 q=3 source has an affine critical point.
```

Thus the complete translated `[4,2]` partition is excluded.

## 6. Consequence and next frontier

The degree-six opposite-face list now has

```text
[6]   closed,
[5,1] closed,
[4,2] closed.
```

The next target is `[4,1,1]`.  It uses exactly the same local normal form
(1)--(12), but now

```text
d^2-4e !=0.
```

There is no second repeated root, so the fourfold root itself must contribute
all `24`, equivalently `nu=18`.  The correct next computation is therefore
the saturated Hensel elimination of (10)--(12) plus the subsequent contact
coefficients on the legal locus

```text
b*e*(d^2-4e)*(D0-ab) !=0.
```

This is strictly smaller than another generic degree-six resultant and should
be attacked before multiplicity-three partitions.

## 7. Evidence scope

**AUTHOR-PROOF:** the position-honest local family, the Newton bounds for
`b=0`, the weight-`(1,2)` reduction, the formula `I=6+nu`, the double-root
contribution `1`, and the reduction of a `[4,2]` submersion to (16).

**EXACT-COMPUTATION-SCOPED:** equations (10)--(12), the dimensionless
specialization (14), the Hensel coefficient (17), the resultant remainder
(18), and the Groebner certificate (19).  The companion checker reconstructs
the packet-13 local family and recomputes these identities over `QQ`.

Not established: `[4,1,1]` or lower multiplicity partitions, `r>2`,
`ell=1`, the immersed `g=1` endpoint, unrestricted JC2, or a counterexample.
