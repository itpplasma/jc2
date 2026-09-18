# R29 note 05 — position-honest multiplicity-three Newton reduction

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_triple_root_newton_reduction.py`.

This continues the packet-13 opposite-infinity polar programme after the uniform
multiplicity-four exclusion.  The aim is not to hide the remaining triple-root
problem in a generic resultant.  We derive the exact local normal form at an
actual triple root, split all low-contact cases, and reduce every high-contact
triple root to two small exceptional systems.

The result already removes the generic part of each of `[3,3]`, `[3,2,1]`, and
`[3,1,1,1]`.  It does **not** yet exclude those partitions.

## 1. Literal local family at an actual triple root

Let the repeated root be `u=a`, put `v=u-a`, and write

```text
A0=v^3(v^3+d v^2+e v+f),             f != 0.          (1)
```

Start from the complete packet-13 family, without translating the source.  If

```text
B=B0+B1 v+b v^2
```

is the local expansion of the packet-13 quadratic `B0(u)`, then solving only
for the three free low coefficients of the packet-13 `C0(u)` gives

```text
C=C0+C1 v+C2 v^2
  +(-2a^2+2ad-2e)v^3 +(2a-2d)v^4-2v^5,               (2)

E=(-C1+aC2+a^4-a^2e+2af)
  +(-C2-2a^3+a^2d-f)v
  +(3a^2-2ad+e)v^2+(-2a+d)v^3+v^4.                   (3)
```

The global leakage scalar is still `lambda=b1+d0`.  On the only potentially
high-contact stratum below, `B0=B1=0`, hence the global quadratic is
`b(u-a)^2` and the local cubic-band coefficient is

```text
D=lambda+a b-bv.                                      (4)
```

Thus no source translation has been used; the absolute root position `a`
remains in (2)--(4).

Put

```text
Psi=A+sB+s^2 C+s^3 D+s^4 E,
F=Psi_v,
G=4Psi-s Psi_s.                                       (5)
```

## 2. All low-contact triple-root strata

The first three cases are immediate from the initial forms.

* `B0 != 0`: `G` has a nonzero linear `s` term, and the smooth `G=0`
  branch meets `F` with order `2`.  Hence `I(F,G)=2`.
* `B0=0`, `B1 != 0`: `F` has the nonzero linear term `B1 s`; substituting
  its smooth branch into `G` gives order `3`.  Hence `I(F,G)=3`.
* `B0=B1=0`, `C0 != 0`: the degree-two initial forms are

  ```text
  3f v^2+2bsv+C1s^2,      2C0s^2,
  ```

  and are coprime because `f!=0`.  Hence `I(F,G)=4`.

Therefore every triple root capable of carrying a substantial part of the
missing packet-13 polar budget must satisfy

```text
B0=B1=C0=0.                                           (6)
```

From now on impose (6).  Blow up with `s=vz`:

```text
F=v^2 K(v,z),       G=v^3 H(v,z).                     (7)
```

The exceptional polynomials are exactly

```text
K0(z)=3f+2bz+C1 z^2,
H0(z)=4f+3bz+2C1 z^2+(lambda+ab)z^3.                 (8)
```

If they have no common **finite** root and `(C1,D0)!=(0,0)`, the finite
`s=vz` chart contributes `I(F,G)=6`.  The projective tangent `z=infinity`
is an omitted boundary of this chart: when `C1=D0=0` it contributes an
additional branch, and the position-honest companion calculation gives
`I(F,G)=8` (note `15-triple-root-z-infinity-chart.md`).  Thus the finite
common-tangent chain below applies after this chart split; the omitted stratum
is still safely below the packet-13 budget.

## 3. Exact common-tangent parameterization

Let `z=w` be a common root.  Since `f!=0`, `w!=0`.  Solving the two equations
in (8) gives

```text
C1=(-2bw-3f)/w^2,
D0:=lambda+ab=(bw+2f)/w^3.                            (9)
```

At that root

```text
K0'(w)=H0'(w)=-2(bw+3f)/w.                            (10)
```

Hence there are exactly two geometric cases:

```text
simple shared tangent:    bw+3f != 0,
repeated shared tangent:  bw+3f = 0.                  (11)
```

The second case is not just a multiple root of one polar: (9)--(11) give

```text
b=-3f/w,
C1=3f/w^2,
D0=-f/w^3,                                            (12)
```

so the complete cubic initial form of `Psi` is a perfect cube.

## 4. Simple shared tangent: one explicit contact equation

For local intersection computations only, use invertible diagonal local
coordinate scalings and multiplication by a unit to normalize `f=w=1`.
This is not a translation of the source.  Then

```text
C1=-2b-3,
D0=b+2,
lambda=2+b(1-a),
b != -3.                                               (13)
```

The shared tangent is unique.  Indeed the second root of `K0` is
`-3/(2b+3)` when finite, and substitution in `H0` gives
`-4(b+3)^3/(2b+3)^3`; the linear exceptional case is the same conclusion.

Let `z_*(v)` be the Hensel branch of `H=0` through `z=1`, and write

```text
K(v,z_*(v))=k1 v+k2 v^2+... .                         (14)
```

Exact implicit differentiation gives the first useful surprise:

```text
k1=0                                                   (15)
```

identically.  The next coefficient is

```text
k2=-P2/[4(b+3)],                                      (16)
```

where

```text
P2 =
 4C2^2+16C2 e+12C2
 +8a^3b+24a^3
 -4a^2bd+8a^2b-12a^2d+24a^2
 -8abd-24ad
 +b^2-4bd+4b-12d
 +16e^2+24e+12.                                       (17)
```

Thus the generic simple-tangent branch has `I(F,G)=8`.  Any branch with
larger contact must lie on `P2=0`.  Moreover

```text
[d]P2=-4(a+1)^2(b+3).                                 (18)
```

Since `b+3!=0`, for `a!=-1` equation `P2=0` solves **linearly** for `d`:

```text
d = [4C2^2+16C2e+12C2
     +8a^3b+24a^3+8a^2b+24a^2
     +b^2+4b+16e^2+24e+12]
    /[4(a+1)^2(b+3)].                                 (19)
```

The special position `a=-1` is retained as the explicit residual equation
obtained from (17); no division by `a+1` is made there.

So the simple-tangent high-contact problem has already lost one full parameter
before any large elimination is attempted.

## 5. Repeated tangent: perfect-cube Newton staircase

Again normalize `f=w=1`.  Equations (12) become

```text
b=-3,   C1=3,   D0=-1,   lambda=3a-1 != 0.            (20)
```

Set

```text
X=v-s.
```

If `Gtilde=4Psi-s(Psi_s)|_X`, then

```text
G = Gtilde+sF,
```

so `(F,G)=(F,Gtilde)` and the local intersection is unchanged.  The cubic
part is exactly `X^3`.  The relevant next coefficients are

```text
A1=[X s^3]Psi = 2C2+4e+3,                             (21)

p5=[s^5]Psi
   =-C2-2a^3+a^2d-2a^2+2ad+d-2e-1.                  (22)
```

### 5a. `A1 != 0`

With weights `wt(X)=3`, `wt(s)=2`,

```text
in(F)=3X^2+A1 s^3,
in(Gtilde)=4X^3+A1 Xs^3.
```

They have no common weighted-projective zero.  Their weighted degrees are
`6` and `9`, so

```text
I(F,G)=6*9/(3*2)=9.                                  (23)
```

### 5b. `A1=0`, `p5 != 0`

Now

```text
C2=-2e-3/2.                                           (24)
```

With weights `wt(X)=2`, `wt(s)=1`, `F` has weighted degree `4` and
`Gtilde` has initial term `-p5 s^5`.  The initial forms are coprime, hence

```text
I(F,G)=4*5/2=10.                                     (25)
```

### 5c. `A1=p5=0`

At `a=-1`, the right side of (22) after (24) is `1/2`, so this branch has
`a!=-1`.  Solving `p5=0` gives

```text
d=(4a^3+4a^2-1)/(2(a+1)^2).                          (26)
```

The next weight-`(2,1)` initial system, after `X=s^2 T`, is

```text
f0(T)=3T^2+2A2 T+B1,
g0(T)=4T^3+2A2 T^2-2C6,                              (27)
```

with

```text
A2=(8e-3)/2,
B1=2(2a^3+2a^2-2ae-2e-1)/(a+1),
C6=-(a^3-a^2-ae-3a-e-2)/(a+1).                       (28)
```

If these are coprime, the weighted intersection is

```text
I(F,G)=4*6/2=12.                                     (29)
```

Their exact resultant is

```text
Res_T(f0,g0)=2 R(a,e)/(a+1)^3,                        (30)
```

where

```text
R =
512a^9+1536a^8
-512a^7e^2-576a^7e+1302a^7
-1536a^6e^2-2880a^6e-742a^6
+512a^5e^3-1344a^5e^2-5508a^5e-1239a^5
+2560a^4e^3+576a^4e^2-4500a^4e+1149a^4
+4992a^3e^3+1582a^3e^2-243a^3e+2742a^3
+4736a^2e^3+554a^2e^2+2223a^2e+1563a^2
+2176ae^3-374ae^2+1467ae+117a
+384e^3-242e^2+297e-136.                             (31)
```

Therefore a repeated-tangent triple root can have local contribution greater
than `12` **only** on the explicit plane curve

```text
R(a,e)=0,     a!=-1,     a!=1/3.                     (32)
```

The last inequality is the leakage condition `lambda!=0` from (20).

## 6. What this achieves

Every triple-root stratum in the complete packet-13 family is now in one of
these classes:

```text
I=2,3,4,6                    low/generic contact;
I=8                          generic simple shared tangent;
I=9 or 10 or 12              generic perfect-cube staircase;
P2=0                          exceptional simple-tangent locus;
R(a,e)=0                      exceptional perfect-cube locus.             (33)
```

Thus `[3,3]`, `[3,2,1]`, and `[3,1,1,1]` no longer require a generic
multi-parameter degree-six resultant.  Any survivor capable of supplying the
missing opposite-infinity budget must lie in the two explicit exceptional
systems in (33), together with the corresponding cofactor multiplicity
constraints of its partition.

This is a reduction, not yet a partition exclusion.

## 7. Next highest-value calculation

Attack the two exceptional systems rather than restart from the full source:

1. **perfect-cube branch:** impose `R(a,e)=0`, keep a common root `T` of
   `(f0,g0)`, and compute the first post-Newton contact determinant.  Split
   simple and multiple `T` roots before eliminating.  The target is a uniform
   upper bound `<22`, which would already be enough for the `[3,3]` branch
   when the other triple root is generic, and `<24` closes `[3,1,1,1]`;
2. **simple-tangent branch:** substitute (19) (plus the separate `a=-1`
   branch) and compute the next two Hensel coefficients.  Saturate only by
   `f*(b+3)*lambda` and the relevant partition discriminants.

Use the global fact `deg B0<=2` simultaneously: two distinct triple roots
cannot both satisfy `B0=B1=0` unless `B0` is identically zero.  This should
make `[3,3]` cheaper than two independent local eliminations.

## 8. Evidence scope

**AUTHOR-PROOF:** the local packet-13 crosswalk, low-contact intersection
numbers, blowup formula, common-tangent split, weighted Newton intersection
arguments, and the reduction of the three multiplicity-three partitions to
the exceptional loci.

**EXACT-COMPUTATION-SCOPED:** formulas (2)--(4), (8)--(10), the simple Hensel
identities (15)--(18), the perfect-cube shear coefficients, (26)--(31), and
the resultant factorization.  The checker reconstructs these from the literal
packet-13 local family over `QQ`; it does not use floating-point roots.

Not established: emptiness of `P2=0` or `R=0`, any complete
multiplicity-three partition exclusion, the multiplicity-two partitions,
`r>2`, `ell=1`, the immersed `g=1` endpoint, unrestricted JC2, or a
counterexample.
