# R27 note 18 — exclude the full translated `[5,1]` opposite-face partition

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_q3_five_one_hensel_saturation.py`.

## Working scope

This note finishes the next opposite-face partition in the complete normalized
smallest simple `q=3, ell=0` source cell `(u,v;r)=(2,3;2)`.

Packet 13 gives the complete source family and the projective polar budget:
a submersion must obtain exactly `24` strict-transform intersection units at
the opposite infinity point. R29 note 01 reduces the full translated
`[5,1]` partition

```text
A0(u)=(u-alpha)^5(u-beta),   alpha!=beta
```

without translating the source. Note 17 independently excludes the branch in
which the forced quadratic band `B0` vanishes identically. The only remaining
branch is the high-contact Hensel branch isolated by R29.

The result here is that this branch is also impossible.

## 1. The R29 reduction

At the multiplicity-five root, high polar contact first forces

```text
B0=b(u-alpha)^2.
```

The branches with `b=0`, nonzero local `C0`, nonresonant `C1,D0`, or
`C1=D0=0` have intersection at most `12`; see R29 note 01 and note 17.

In the sole surviving case write

```text
C1=2b rho,   D0=b rho^2,   rho!=0.
```

After the exact blowup/scaling of R29,

```text
s=rho T,   w=rho W,
alpha=A rho^2,   beta-alpha=D rho^2,
b=B rho^7,   C2=Y rho^6,
```

the legal conditions are

```text
B!=0,   D!=0,   A!=1.                                (1)
```

The distinguished branch is the unique Hensel solution

```text
W_*(T)=-1+O(T),qquad h(T,W_*(T))=0,
```

for

```text
h =
 -4A^2 T^2 W^3-4AD T^2 W^3+4A T^3 W^4
 -B T W+3B W^2+4B W+B
 +4D T^3 W^4-4D T^2 W^5
 -4T^4 W^5+4T^3 W^6+2T W^2 Y,

k =
 -2A^3 T^2-A^2D T^2
 +6A^2 T^3 W-6A^2 T^2 W^2
 +4AD T^3 W-6AD T^2 W^2
 -6A T^4 W^2+8A T^3 W^3
 -B T+2B W+2B
 -3D T^4 W^2+8D T^3 W^3-5D T^2 W^4
 +4T^5 W^3-10T^4 W^4+6T^3 W^5
 -T^2Y+2T W Y.                                      (2)
```

R29 proves that the total local intersection is

```text
I=8+nu,qquad
nu=ord_T k(T,W_*(T)).                                (3)
```

Therefore a submersion would require

```text
nu=16.                                               (4)
```

In particular all coefficients from `T^2` through `T^6` must vanish.

## 2. Five contact equations are already enough

Write

```text
k(T,W_*(T)) = sum_(j>=2) K_j T^j.
```

For `j=2,...,6`, let `E_j` be the primitive numerator of `K_j` after
clearing the powers of `B` introduced by the Hensel recursion. These are
polynomials in

```text
Q[A,B,D,Y].
```

The first two agree with R29 note 01:

```text
E2 =
 8A^3B+4A^2BD+8A^2B+8ABD-B^2+4BD-4Y^2,

E3 =
 8A^2B-32A^2Y+16AB-32ADY-B^2-4BY
 +8B-32DY-4Y^2.                                     (5)
```

The exact checker reconstructs `E4,E5,E6` directly from (2), rather than
copying long expanded expressions into this note.

Let

```text
I5=(E2,E3,E4,E5,E6) subset Q[A,B,D,Y].
```

Exact Gröbner reduction over `Q` gives the decisive certificate

```text
boxed:
  (B D (A-1))^3 in I5.                               (6)
```

The lower powers are not needed. Equation (6) says that every common complex
zero of the first five contact equations lies on

```text
B D (A-1)=0.
```

But this is precisely the complement of the legal Hensel locus (1).

Hence no legal point can satisfy even the contact conditions through order
`T^6`, much less the order-`16` requirement (4).

## 3. Conclusion

The high-contact branch is empty. Together with the low-contact reductions of
R29 note 01 / note 17,

```text
boxed:
lambda!=0 and
A0=(u-alpha)^5(u-beta), alpha!=beta
  ==> P has an affine critical point.
```

Thus the **entire translated `[5,1]` opposite-face partition is excluded** in
the complete normalized smallest `q=3, ell=0` source cell.

The opposite degree-six partitions still to be analyzed are

```text
[4,2], [4,1,1],
[3,3], [3,2,1], [3,1,1,1],
[2,2,2], [2,2,1,1], [2,1,1,1,1].
```

The next highest-value theorem is a reusable multiplicity-four local bound for
`[4,2]` and `[4,1,1]`, rather than another global 13-parameter resultant.

## 4. Evidence scope

**AUTHOR-PROOF:** the consumption of the R29 Hensel reduction, the implication
from the polar budget to (4), and the algebraic conclusion from (6).

**EXACT-COMPUTATION-SCOPED:** the companion checker reconstructs
`W_*(T)` recursively from (2), reconstructs the primitive contact equations
`E2,...,E6`, computes their exact Gröbner basis over `Q`, and verifies
directly that the normal form of `(BD(A-1))^3` is zero.

No finite-field computation is consumed as proof.

Not established: the eight remaining proper degree-six multiplicity
partitions, `r>2`, the `ell=1` q=3 residual profile, the immersed `g=1`
endpoint, unrestricted JC2, or a counterexample.
