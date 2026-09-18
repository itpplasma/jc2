# R29 note 06 — uniform bound on the triple-root perfect-cube branch

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_triple_root_perfect_cube_bound.py`.

This continues note 05 at its repeated-shared-tangent / perfect-cube branch.  The
point of the calculation is that the curve `R(a,e)=0` from note 05 is **not** a
new positive-dimensional escape.  After the second Newton step, every point of
that branch has local strict-transform polar contribution at most `14`.

This removes the whole repeated-tangent half of the multiplicity-three
frontier.  The simple-shared-tangent exceptional locus `P2=0` from note 05 is
still open.

## 1. Input from note 05

On the repeated shared tangent, use the legal local diagonal normalization
`f=w=1`.  Note 05 gives

```text
b=-3,   C1=3,   lambda=3a-1 != 0,
C2=-2e-3/2,
d=(4a^3+4a^2-1)/(2(a+1)^2),
a != -1,  a != 1/3.
```

After the shear `X=v-s` and the second Newton substitution

```text
X=s^2 T,
F=Psi_X=s^4 Fbar(s,T),
Gtilde=4Psi-s Psi_s|_X=s^6 Gbar(s,T),
```

write

```text
Fbar=f0+s f1+s^2 f2+...,
Gbar=g0+s g1+s^2 g2+....
```

The initial pair is exactly the note-05 pair

```text
f0=3T^2+2A2 T+B1,
g0=4T^3+2A2 T^2-2C6,
A2=(8e-3)/2,
```

with the displayed `B1,C6` of note 05.  If `f0,g0` are coprime the local
intersection is already `12`.  We therefore consider their common roots.

A useful exact identity is

```text
g0'(T)=2T(6T+8e-3).                                  (1)
```

Thus every common root lies in one of three geometrically distinct cases:

```text
(a) g0' != 0;
(b) T=0;
(c) L:=6T+8e-3=0.
```

## 2. Simple common root: at most two post-Newton orders

Assume `g0'(T)!=0`.  There is a unique Hensel branch

```text
T(s)=T+t1 s+t2 s^2+...
```

of `Gbar=0`.  Its first contact coefficient in `Fbar` is

```text
kappa1=f1-f0' g1/g0'.                                 (2)
```

The checker reconstructs `f1,g1` from the literal note-05 local family.  After
clearing only nonzero denominators, the numerator of (2) factors as

```text
3(a+1)(6T+8e-3) M(a,e,T),                             (3)
```

where

```text
M =
 8T^3 a^2 e+16T^3 a e+8T^3 e
 +12T^2 a^4+40T^2 a^3-12T^2 a^2 e+28T^2 a^2
 -24T^2 a e-6T^2 a-12T^2 e-10T^2
 -4T a^4-8T a^3+4T a^2 e+24T a^2
 +8T a e+44T a+4T e+20T
 -8a^2-12a-5.                                         (4)
```

Because we are in case (a), the prefactors in (3) are nonzero.  Hence contact
larger than one forces `M=0`.

The exact Groebner basis of

```text
(f0,g0,M)                                             (5)
```

over `QQ` is triangular: its first two elements are linear in `T` and `e`
and its last element is

```text
P12(a)=
 16384a^12-6144a^11-215552a^10-352768a^9
 +369024a^8+2088864a^7+3627064a^6+3771216a^5
 +2637344a^4+1266062a^3+403503a^2+77188a+6715.       (6)
```

Now compute the second Hensel coefficient.  With

```text
t1=-g1/g0',
t2=-(g2+g1' t1+(g0''/2)t1^2)/g0',
```

it is

```text
kappa2=f2+f1't1+(f0''/2)t1^2+f0't2.                  (7)
```

Reduce the cleared numerator of (7) by the Groebner basis (5).  Up to a
nonzero rational scalar the remainder is the degree-eleven polynomial

```text
N11(a)=
 -27917403861365871673344a^11
 +15958443110848721305600a^10
 +317196092826124098552832a^9
 +401216847179657108371200a^8
 -651199711481208804952704a^7
 -2552311088648908673278208a^6
 -3728621922678855498438992a^5
 -3285312572499628492939108a^4
 -1902488315127122233306582a^3
 -715474871693858602279629a^2
 -158831643221637067833772a
 -15697924606660377123825.                           (8)
```

Exact Euclidean reduction gives

```text
gcd(P12,N11)=1.                                       (9)
```

Therefore no simple common root can satisfy `kappa1=kappa2=0`.  Its added
second-Newton contact is at most two, and hence

```text
I(F,G)<=12+2=14                                       (10)
```

throughout case (a).

## 3. The `T=0` multiple-root case actually stops immediately

At `T=0`, the common-root equations are equivalent (for `a!=-1`) to

```text
e=(2a^3+2a^2-1)/(2(a+1)),
4a^2+6a+3=0.                                          (11)
```

Modulo the quadratic in (11), the checker gives

```text
f0'(0) != 0,
g1(0)  != 0.                                          (12)
```

More explicitly, after clearing the legal denominators their residues are
`-3a-4` and `-3`.  Hence `Fbar=0` is smooth and substitution into `Gbar`
has a nonzero linear `s` coefficient.  The added contact is exactly one:

```text
I(F,G)=13.                                            (13)
```

## 4. The `L=0` case is a double common tangent but still contributes only two

Now impose

```text
L=6T+8e-3=0.                                          (14)
```

together with `f0=g0=0`.  Exact Groebner elimination gives a triangular basis
whose last element is

```text
P9(a)=
 4096a^9+12288a^8+8256a^7-21056a^6-54192a^5
 -61008a^4-42999a^3-22461a^2-9189a-2303.             (15)
```

On this locus `f0'=g0'=0`; indeed the quadratic `f0` is a square at the common
root.  It is also the only common root: polynomial division shows that the
condition `f0 | g0` has the same eliminant (15).  The `T=0` quadratic (11) is
coprime to `P9`, so here `T!=0`.

Put `tau=T-T0`.  The weight-`(1,2)` initial forms in `(tau,s)` are

```text
3 tau^2 + f1(T0)s,
6T0 tau^2 + g1(T0)s.                                  (16)
```

Their determinant is controlled by

```text
J=g1(T0)-2T0 f1(T0).                                  (17)
```

Reducing its cleared numerator by the triangular basis leaves, up to a
nonzero rational scalar,

```text
J8(a)=
 1306624a^8+6676480a^7+7420864a^6-11226496a^5
 -32908240a^4-36098272a^3-22624825a^2
 -8847514a-940849.                                    (18)
```

Exact Euclidean reduction gives

```text
gcd(P9,J8)=1.                                         (19)
```

Thus the two weighted initial forms (16) are coprime.  Their weighted
intersection is `2*2/(1*2)=2`, so again

```text
I(F,G)=12+2=14.                                       (20)
```

## 5. Uniform conclusion

Combining the coprime case of note 05 with sections 2--4 gives

```text
boxed:
Every repeated-shared-tangent / perfect-cube triple-root stratum in the
complete packet-13 family has strict-transform polar contribution <=14.
```

In particular, a multiplicity-three root that is asked to absorb the full
missing opposite-infinity budget `24` cannot do so through the perfect-cube
branch.  For the `[3,1,1,1]` partition this completely eliminates the
repeated-tangent half of the only repeated root.

This is a local bound.  It does **not** yet exclude the simple-shared-tangent
exceptional locus `P2=0`, nor does it by itself exclude `[3,3]` or `[3,2,1]`.

## 6. Next highest-value calculation

Return to the simple-shared-tangent branch of note 05.  Substitute its linear
solution for `d` from `P2=0` (keeping `a=-1` separate), compute the next Hensel
coefficients, and seek a uniform contact bound below `24`.  Because the shared
tangent is unique there, one such bound immediately excludes `[3,1,1,1]`.
Only after that should the two-root coupling in `[3,3]` and the double-root
coupling in `[3,2,1]` be used.

## 7. Evidence scope

**AUTHOR-PROOF:** the second-Newton/Hensel interpretation, the three-way split
from (1), the conversion of the exact algebraic certificates into the local
intersection bounds, and the uniform conclusion.

**EXACT-COMPUTATION-SCOPED:** factorization (3)-(4), the triangular eliminants
(6),(15), the second Hensel numerator and remainder (8), the `T=0` residues,
the double-tangent determinant (18), and gcd certificates (9),(19).  The
checker reconstructs these from the literal note-05 local family over `QQ`.

Not established: exclusion of the simple-tangent `P2=0` locus; complete
exclusion of `[3,3]`, `[3,2,1]`, or `[3,1,1,1]`; the multiplicity-two
partitions; `r>2`; `ell=1`; the immersed `g=1` endpoint; unrestricted JC2; or
a counterexample.