# R29 note 01 — translated `[5,1]` local Newton reduction

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_fivefold_translated_newton_reduction.py`.

This note continues the R27-A smallest-source `q=3, ell=0` submersion
programme after the full translated sixfold partition was excluded. It treats
the full root-position dependence of the next partition

```text
A0(u)=(u-alpha)^5(u-beta),   alpha != beta,
```

without translating the source and therefore without using the false
translation covariance withdrawn in packets 14--15.

It does **not** yet exclude the whole `[5,1]` partition. It reduces every
possible submersion in that partition to one explicit four-parameter
high-contact problem on a single Hensel branch. All other local jet strata are
excluded by exact Newton-polygon calculations.

## 1. Local family at the actual multiplicity-five root

Write

```text
a=alpha,   d=beta-alpha != 0,   v=u-a.
```

Then

```text
A=A0=v^5(v-d)=v^6-d v^5.
```

In the complete packet-13 family put

```text
F=Psi_v,   G=4 Psi-s Psi_s.
```

A submersion in this `[5,1]` partition needs the unique repeated opposite-face
root to supply all `24` missing units of strict-transform polar intersection.

If `B0(a) != 0`, the equation `G=0` solves with `s=O(v^5)` and

```text
F=-5 d v^4+O(v^5),
```

so the local intersection is `4`. If `B0(a)=0` but `B0'(a)!=0`, then `F=0`
solves with `s=(5d/B0'(a))v^4+O(v^5)` and substitution in `G` gives a nonzero
multiple of `v^5`; the intersection is `5`. Hence a putative submersion must
have

```text
B0(a)=B0'(a)=0.
```

Since `deg B0<=2`,

```text
B0=b v^2.                                             (1)
```

Reparameterizing the three free coefficients of `C0` by `C0,C1,C2`, and
writing the local constant of `D0` as `D0`, the literal packet-13 relations
give

```text
Psi = A+sB+s^2 C+s^3 D+s^4 E,

A = v^6-d v^5,
B = b v^2,

C = C0+C1 v+C2 v^2
    -2a(a+d)v^3+2(a+d)v^4-2v^5,

D = D0-bv,

E = v^4-(2a+d)v^3+(3a^2+2ad)v^2
    +(-C2-2a^3-a^2d)v+(-C1+aC2+a^4).                 (2)
```

The change from the global packet-13 parameters is triangular:

```text
c2 = C2+38a^3+18a^2d,
c1 = C1-2aC2-24a^4-14a^3d,
c0 = C0-aC1+a^2C2+6a^5+4a^4d,
d0(global)=D0+ab.
```

Most importantly,

```text
lambda=b1+d0(global)=D0-ab != 0.                     (3)
```

Everything below is therefore at the actual repeated root and retains its
position `a` and separation `d`.

## 2. The entire `b=0` branch has intersection at most 12

If `b=0`, equation (3) gives `D0!=0`.

The local Newton polygons split into three cases.

### 2a. `C0 != 0`

The first weighted forms are

```text
F0=-5d v^4,
G0=-4d v^5+2C0 s^2.
```

The coprime `(5,2)` branch of `G0` sees order `8` in `F`; equivalently the
initial local algebra reduces to `(v^4,s^2)`. Thus

```text
I(F,G)=8.
```

### 2b. `C0=0`, `C1 != 0`

With weights `wt(v)=1, wt(s)=2`,

```text
F0=-5d v^4+C1 s^2,
G0=-4d v^5+2C1 s^2 v,
G0-2vF0=6d v^5.
```

Hence the initial algebra is equivalent to `(F0,v^5)` and has length `10`:

```text
I(F,G)=10.
```

### 2c. `C0=C1=0`

With weights `wt(v)=3, wt(s)=5`,

```text
F0=-5d v^4,
G0=-4d v^5+D0 s^3.
```

The initial algebra is `(v^4,s^3)`, so

```text
I(F,G)=12.
```

Therefore

```text
boxed: b=0 ==> I(F,G)<=12<24.                         (4)
```

The full translated `[5,1]` submersion, if it exists, lies in `b!=0`.

## 3. Generic `b!=0` strata are also too small

Assume `b!=0`.

If `C0!=0`, the Newton polygon of `G` has edges

```text
(0,5)--(1,2),    (1,2)--(2,0).
```

On the first branch,

```text
s=(4d/(3b))v^3+...,
F=-(7/3)d v^4+...,
```

giving contribution `4`. On the second,

```text
s=-(3b/(2C0))v^2+...,
F=-(3b^2/C0)v^3+...,
```

giving contribution `3`. Thus

```text
C0!=0 ==> I(F,G)=7.                                   (5)
```

Now set `C0=0`. Besides the same ramified contribution `4`, the remaining
first Newton edge has `v=ks` with

```text
q(k)=3b k^2+2C1 k+D0,
f(k)=2b k+C1.
```

The two linear branches have ordinary contribution `2` each unless a root of
`q` also kills `f`. Their exact resultant is

```text
Res_k(q,f)=-b(C1^2-4bD0).
```

Consequently

```text
C0=0, C1^2 != 4bD0 ==> I(F,G)=8,                     (6)
```

and a putative submersion must satisfy

```text
boxed: C0=0,   C1^2=4bD0.                             (7)
```

## 4. The zero-`C1` exceptional branch has intersection 10

Suppose (7) and `C1=0`. Then `D0=0`; by (3),

```text
lambda=-ab !=0,
```

so in particular `a!=0`.

Here `G` has the exact factor `v`. Since

```text
F(s,0)=-b s^3+O(s^4),
```

the component `v=0` contributes `3`.

For `G/v`, the first Newton edge gives again

```text
s=(4d/(3b))v^3+...,
F=-(7/3)d v^4+...,
```

so it contributes `4`. The second edge has

```text
v=s^2/3+...,
F=-(b/3)s^3+...,
```

and contributes `3`. Hence

```text
boxed: C1=D0=0 ==> I(F,G)=3+4+3=10.                  (8)
```

Thus any surviving `[5,1]` submersion has `C1!=0`.

## 5. The sole surviving branch is one Hensel-contact problem

Write

```text
C1=2b rho,    D0=b rho^2,    rho!=0.                 (9)
```

Then the two linear Newton roots are

```text
w=-rho/3,   w=-rho
```

after the blowup `v=s w`. The first is transverse and contributes `2`. The
ramified branch from the preceding edge contributes `4`.

After the blowup,

```text
F=s^2 K(s,w),   G=s^3 H(s,w).
```

Scale

```text
s=rho T,   w=rho W,
a=A rho^2, d=D rho^2, b=B rho^7, C2=Y rho^6.         (10)
```

The legal conditions become

```text
B!=0,   D!=0,   A!=1,                                (11)
```

because

```text
lambda=b(rho^2-a)=B rho^9(1-A).
```

After removing the nonzero factors `rho^8,rho^9`, respectively, the two
polynomials are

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
 -T^2Y+2T W Y.                                      (12)
```

At `T=0`,

```text
h(0,W)=B(W+1)(3W+1),
k(0,W)=2B(W+1).                                      (13)
```

The root `W=-1/3` is transverse because `k(0,-1/3)=4B/3`. At the only
shared root `W=-1`,

```text
h_W(0,-1)=-2B !=0,
```

so there is a unique Hensel branch

```text
W_*(T)=-1+O(T),   h(T,W_*(T))=0.
```

Let

```text
nu=ord_T k(T,W_*(T)).
```

Adding the ramified contribution `4`, the transverse linear contribution `2`,
and the factor `s^2` on the distinguished branch gives the exact reduction

```text
boxed: I(F,G)=8+nu.                                   (14)
```

Therefore the required opposite-infinity budget `I=24` forces

```text
boxed: nu=16                                         (15)
```

(and in particular `nu>=16` is necessary).

This is the main reduction of the note: the full translated `[5,1]` problem is
no longer a seven-parameter resultant-order problem. It is a four-parameter
high-contact problem for the explicit pair `(h,k)` under (11).

## 6. First two exact contact equations

Solving `h(T,W_*(T))=0` gives

```text
W_*(T)=-1+w1 T+w2 T^2+...,

w1=(B+2Y)/(2B),

w2=(16A^2B+16ABD+B^2+16BD-4Y^2)/(8B^2).
```

The first nonzero candidate coefficients of `k(T,W_*(T))` are

```text
[T^2] k = -E2/(4B),
[T^3] k = -E3/(4B),
```

where

```text
E2 =
 8A^3B+4A^2BD+8A^2B+8ABD-B^2+4BD-4Y^2,

E3 =
 8A^2B-32A^2Y+16AB-32ADY-B^2-4BY
 +8B-32DY-4Y^2.                                     (16)
```

Thus every putative `[5,1]` submersion satisfies

```text
boxed: E2=E3=0,   B D (A-1) != 0.                    (17)
```

No contradiction from (17) is claimed here.

## 7. Strategic consequence

The full sixfold partition is already excluded. This note removes all
low-contact translated `[5,1]` strata and isolates the only remaining one.

The highest-value next computation is now exact and small:

1. Hensel-expand the branch `h=0, W(0)=-1` through order `15`.
2. Let `E2,...,E15` be the numerators of the successive coefficients of
   `k(T,W_*(T))`.
3. Compute the saturation

```text
(E2,...,E15) : (B D (A-1))^infinity.
```

If it is the unit ideal, the entire translated `[5,1]` partition is excluded.
If it is nonempty, construct an exact point of the saturated variety, rebuild
the literal packet-13 source, and send it immediately to the R28 generic-time
and vertical-polar filters rather than returning to finite Keller rows.

After `[5,1]`, the same Newton accounting should be reused for `[4,2]` and
`[4,1,1]`; do not redo a full generic resultant unless the local contact
reduction fails.

## 8. Evidence scope

**AUTHOR-PROOF:** the local forcing of a double zero in `B0`, the
position-dependent reparameterization (1)--(3), the Newton intersection counts
(4)--(8), the blowup/Hensel reduction (9)--(15), and the implication (17).

**EXACT-COMPUTATION-SCOPED:** the companion checker reconstructs the local
bands directly from packet 13, verifies the Newton-edge leading coefficients,
the exceptional factorization, the dimensionless pair (12), and the Hensel
coefficients (16).

Not established: exclusion of the surviving high-contact variety, the lower
degree-six multiplicity partitions, `r>2`, the `ell=1` q=3 passport, the
immersed `g=1` endpoint, unrestricted JC2, or a counterexample.
