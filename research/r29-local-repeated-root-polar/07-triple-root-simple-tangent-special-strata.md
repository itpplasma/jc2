# R29 note 07 — special strata of the triple-root simple-tangent branch

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_triple_root_simple_tangent_special.py`.

This continues note 06 by returning to the still-open **simple shared tangent**
branch of note 05.  It does not yet close that branch uniformly.  It removes two
large exceptional strata exactly and reduces the remaining high-contact problem
to the genuinely generic region

```text
a != -1,    X != 0,
```

where

```text
X := 2 C2 + 4 e + 3.
```

On each removed stratum the local strict-transform polar contribution is at most
`12`, substantially below the packet-13 missing budget `24`.

## 1. Input and notation

Normalize the simple shared tangent as in note 05:

```text
f=w=1,
C1=-2b-3,
D0=b+2,
lambda=2+b(1-a),
b != -3.
```

With `s=vz`, write

```text
F=v^2 K(v,z),
G=v^3 H(v,z),
H(v,z_*(v))=0,
z_*(0)=1.
```

The shared tangent is simple because

```text
H_z(0,1)=-2(b+3) != 0.
```

Put

```text
K(v,z_*(v)) = k1 v+k2 v^2+k3 v^3+... .
```

Note 05 proved

```text
k1=0,
k2=-P2/[4(b+3)].
```

Hence, if

```text
nu=ord_v K(v,z_*(v)),
```

then the local intersection is

```text
I(F,G)=6+nu.                                          (1)
```

The high-contact branch begins with `P2=0`.

## 2. The absolute-position stratum a=-1

At `a=-1`, the coefficient of `d` in `P2` vanishes.  Introduce the adapted jet

```text
X=2C2+4e+3.
```

Then the first contact equation becomes exactly

```text
P2 = X^2+(b+1)(b+3)=0.                               (2)
```

The leakage condition is

```text
lambda=2(b+1) != 0,
```

so together with the simple-tangent condition we may divide by
`(b+1)(b+3)`.

Reducing the next Hensel coefficient modulo (2), `k3=0` is equivalent to

```text
X(b^2-4b-20)+4e(b+1)(b+3)=0.                         (3)
```

Thus

```text
e=-X(b^2-4b-20)/[4(b+1)(b+3)].                      (4)
```

After (2)--(4), the next coefficient is linear in `d`; its vanishing gives

```text
d = [16Xb^2+96Xb+144X
     +3b^4+40b^3+132b^2+16b-304]
    /[16(b+1)(b+3)^2].                               (5)
```

Work now in the quadratic algebra

```text
Q(b)[X]/(X^2+(b+1)(b+3)).                             (6)
```

The first four contact coefficients vanish by construction.  The next two are

```text
k5=-L5/[8(b+3)^5],
k6=-L6/[64(b+1)(b+3)^6],                             (7)
```

with

```text
L5 =
 -8Xb^5-91Xb^4-416Xb^3-892Xb^2-688Xb+160X
 +3b^6+106b^5+1135b^4+5696b^3+14948b^2+19920b+10656,

L6 =
 396Xb^7+7982Xb^6+62730Xb^5+239740Xb^4
 +424968Xb^3+139936Xb^2-531200Xb-507264X
 +235b^8+1043b^7-20946b^6-245366b^5
 -1164084b^4-2980008b^3-4244208b^2-3104320b-899648.
```

Exact characteristic-zero Groebner reduction gives

```text
GB(X^2+(b+1)(b+3), L5, L6; X,b) = {1}.               (8)
```

Therefore `k5` and `k6` cannot both vanish.  Hence

```text
boxed: a=-1 ==> nu<=6 ==> I(F,G)<=12.                 (9)
```

No legal simple-tangent high-contact escape occurs at the exceptional root
position where note 05 could not solve `P2` for `d`.

## 3. The adapted-jet stratum X=0 with a!=-1

Now assume `a!=-1` and set

```text
r=a+1 !=0,
X=0.
```

Then `C2=-2e-3/2`.  After solving `P2=0`, the equation `k3=0` collapses to

```text
b=-8r^2-1,                                            (10)
```

and `P2=0` gives

```text
d=2(r^2-3r+1)/r.                                     (11)
```

The two legal conditions become

```text
b+3=-2(2r-1)(2r+1) !=0,
lambda=r(8r^2-16r+1) !=0.                            (12)
```

On this stratum the first non-forced coefficient is

```text
k4 = 3 Q4(r)/[128(2r-1)(2r+1)],                     (13)

Q4(r)=320r^4+4016r^2-2176r+289.
```

If `Q4!=0`, then `nu=4`.  Suppose `Q4=0`.  The next coefficient is

```text
k5=-N5/[32(2r-1)^2(2r+1)^2],                         (14)
```

where

```text
N5=
 -8192er^2+4352er-578e
 +2816r^6+8192r^5+37376r^4-21888r^3
 -7140r^2+4960r-595.
```

Its `e` coefficient is

```text
-2(64r-17)^2.                                        (15)
```

Moreover

```text
Q4(17/64)=-1062075/262144 !=0.                       (16)
```

Thus on `Q4=0`, the equation `k5=0` uniquely determines

```text
e =
 (2r-1)(2r+1)(704r^4+2048r^3+9520r^2-4960r+595)
 /[2(64r-17)^2].                                     (17)
```

After (17), the numerator of `k6` is

```text
N13=
 1268776960r^13+3690987520r^12+26020413440r^11
 +48845291520r^10+85377224704r^9-17975148544r^8
 -293824638976r^7+283090128896r^6-58139675520r^5
 -43075917312r^4+30138317632r^3-8040057792r^2
 +1035224877r-53453440.
```

Exact Euclidean reduction gives

```text
gcd(Q4,N13)=1.                                       (18)
```

So `k4=k5=k6=0` is impossible.  Therefore

```text
boxed: a!=-1, X=0 ==> nu<=6 ==> I(F,G)<=12.           (19)
```

## 4. Remaining simple-tangent frontier

Notes 05--07 now partition the triple-root local problem as follows.

- repeated shared tangent / perfect cube: `I<=14` by note 06;
- simple shared tangent with `a=-1`: `I<=12` by (9);
- simple shared tangent with `a!=-1, X=0`: `I<=12` by (19);
- only the genuinely generic simple-tangent branch remains:

```text
a!=-1,
X!=0,
b!=-3,
lambda!=0.                                           (20)
```

On (20), `P2=0` solves linearly for `d`, and after the change
`X=2C2+4e+3`, the next equation `k3=0` is **linear in `e`**, with coefficient

```text
8X^2(a+1)(b+3).                                      (21)
```

Thus the remaining high-contact family is already reduced from the original
four free local jets to the three parameters `(a,b,X)` before the `k4`
condition is imposed.

This is the next exact target.  Compute the reduced `k4,k5,...` system on (20),
preferably using quotient/resultant elimination rather than expanding a generic
degree-six source resultant.  A uniform bound `nu<18` would close `[3,1,1,1]`;
a stronger bound below `16` would also materially constrain the coupled
`[3,3]` and `[3,2,1]` partitions.

## 5. Evidence scope

**AUTHOR-PROOF:** the branch splits, legal denominator checks, conversion from
the exact Hensel certificates to the bounds `I<=12`, and the reduction of the
remaining branch to `(a,b,X)`.

**EXACT-COMPUTATION-SCOPED:** equations (2)--(8), (10)--(18), and the linear
coefficient (21).  The companion checker reconstructs the local pair from the
literal note-05 family, derives the Hensel coefficients exactly, and verifies
the Groebner/gcd certificates over `QQ`.

Not established: a uniform bound on the generic simple-tangent branch (20),
complete exclusion of `[3,3]`, `[3,2,1]`, or `[3,1,1,1]`, the multiplicity-two
partitions, `r>2`, `ell=1`, the immersed `g=1` endpoint, unrestricted JC2, or a
counterexample.