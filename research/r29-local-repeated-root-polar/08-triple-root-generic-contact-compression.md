# R29 note 08 — generic triple-root simple-tangent contact compression

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_triple_root_generic_contact_compression.py`.

This continues note 07 on the only remaining multiplicity-three local branch:

```text
a != -1,   X != 0,   b != -3,   lambda != 0,
X=2 C2+4 e+3.
```

The purpose is not to expand another generic degree-six resultant.  After the
already-forced equations `P2=0` and `k3=0`, the surviving Hensel system admits a
much smaller exact normalization.  The fourth contact equation is quadratic in
one parameter.  Away from the vanishing of its leading coefficient, the fifth
and sixth contact equations reduce the whole generic branch to a zero-dimensional
set in two variables.  The exceptional leading-coefficient locus is one explicit
quadratic curve and is therefore the next direct target.

A crucial scope point is retained throughout: pseudo-reduction by the fourth
contact equation is used **only where its leading coefficient is nonzero**.
The exceptional leading-coefficient branch must be recomputed directly and is
not declared solved by a specialization of the generic pseudo-remainder.

## 1. Adapted generic coordinates

Set

```text
r=a+1,
c=b+3,
Y=X/c.
```

The live branch has

```text
r c Y != 0,
lambda = c(2-r)+3r-4 != 0.                            (1)
```

In these coordinates the two equations already forced by note 07 simplify
substantially.  `P2=0` gives

```text
d=(Y^2 c+c+8r^3-16r^2+8r-2)/(4r^2),                  (2)
```

and the next contact equation `k3=0` gives

```text
e=(4Y^3c+Y^3r-Y^2cr+2Ycr+4Yc
   +16Yr^3-32Yr^2+13Yr-8Y-cr-8r^3+2r)/(8Y^2r).       (3)
```

Thus every generic high-contact branch is already a three-parameter family
`(r,c,Y)` before `k4`.

## 2. The fourth contact equation is quadratic in c

Reconstruct the normalized local pair `(K,H)` of notes 05 and 07, substitute
(2)--(3), and let

```text
K(v,z_*(v)) = k4 v^4+k5 v^5+k6 v^6+...,
H(v,z_*(v)) = 0,
z_*(0)=1.
```

The checker derives the Hensel series over the exact rational function field
`Q(r,c,Y)`; no numerical root is used.

After removing the nonzero denominator of `k4`, its primitive numerator is

```text
P4=A2 c^2+A1 c+S^2.                                   (4)
```

The coefficient needed for the branch split is

```text
A2=
 (Y-1)^2 (Y^4-6Y^3+5Y^2+4) r^2
 +16Y(Y-1)(Y^2+1) r
 +16Y^2(Y^2+1),                                       (5)
```

while

```text
S=-Y^3r+16Yr^3-32Yr^2+13Yr-8Y-16r^3+4r.             (6)
```

`A1` is the exact coefficient of `c` in (4), reconstructed by the checker; it
has only 17 monomials, so no large hidden resultant is being introduced.

Two useful exact checks are

```text
disc_r(A2)
 = -64 Y^4 (Y-1)^2 (Y^2+1)(Y^2-6Y+1),                (7)
```

and

```text
GB(A2,A1,S;Y,r)
 = {128Y+343r^3-104r^2-64r, r^4}.                    (8)
```

Hence on the legal locus `r!=0`, a solution of `P4=0` with `A2=0` necessarily
has `A1!=0`; otherwise `P4=0` would also force `S=0`, contradicting (8).
Therefore the exceptional branch is already reduced to

```text
A2(r,Y)=0,
c=-S(r,Y)^2/A1(r,Y).                                 (9)
```

It is one explicit algebraic curve, not a three-parameter family.

## 3. Generic branch A2 != 0

Now assume

```text
A2 != 0.                                              (10)
```

Let `N5,N6` be primitive polynomial numerators of the exact Hensel coefficients
`k5,k6` after (2)--(3).  Pseudo-divide them by the quadratic `P4` in the
variable `c`.  Because (10) holds, vanishing modulo `P4` is equivalent to
vanishing of the resulting degree-one remainders.

The checker obtains

```text
prem_c(N5,P4)=m5(r,Y) [L c+S^2 T],
prem_c(N6,P4)=m6(r,Y) [M c+S^2 U],                   (11)
```

where `m5,m6` are explicit nonzero monomials on (1).  Here `L,M,T,U` are
polynomials in `(r,Y)` reconstructed directly from the Hensel coefficients.

Eliminate `c` from `P4` and the first remainder, and eliminate `c` between the
two remainders.  Up to nonzero monomials on (1), the two resulting plane
polynomials factor exactly as

```text
A2^2 F30(r,Y),
A2^2 H34(r,Y),                                        (12)
```

where

```text
totaldeg(F30)=30,   #terms(F30)=284,
totaldeg(H34)=34,   #terms(H34)=348.                  (13)
```

Most importantly, exact characteristic-zero polynomial gcd gives

```text
gcd(F30,H34)=1 in Q[r,Y].                             (14)
```

Consequently every legal solution of

```text
k4=k5=k6=0,
A2!=0                                                 (15)
```

projects to the finite affine intersection

```text
F30=H34=0.                                            (16)
```

For each such `(r,Y)`, equation `P4=0` leaves at most two values of `c`.
Thus the formerly three-dimensional generic simple-tangent high-contact locus
is **zero-dimensional after the sixth contact coefficient**.

This is a dimension reduction, not an exclusion: (14) proves that there is no
positive-dimensional component, not that (16) is empty.

## 4. Why the A2=0 branch is kept separate

The remainders in (11) are pseudo-remainders.  Their defining identities
multiply `N5,N6` by powers of the leading coefficient `A2`.  Therefore one may
not specialize (11)--(12) to `A2=0` and infer that later contact equations vanish
there.  Such an inference would be exactly the kind of specialization error the
repository evidence rules forbid.

The correct next calculation is instead to substitute (9) into the **original**
Hensel coefficients and reduce directly on the curve `A2=0`.  Equation (7)
shows that this curve is only quadratic in `r`, so this direct computation is
substantially smaller than the pre-note-08 three-parameter system.

## 5. Consequence for the multiplicity-three programme

Together with notes 05--07, multiplicity three is now partitioned as follows.

```text
repeated tangent/perfect cube:              I <= 14,
simple tangent a=-1 or X=0:                 I <= 12,
generic simple tangent, A2!=0:              finite candidate set after k6,
generic simple tangent, A2=0:               one explicit quadratic curve (9).
```

The highest-value continuation is the last line: compute the first genuinely
new contact coefficient directly on `A2=0` with (9), splitting only the finite
special values where the coefficient of `r^2` in (5) vanishes.  If that curve
is eliminated, return to the zero-dimensional generic set (16) and test the
next contact coefficient in its quotient algebra.  A uniform `nu<18` closes
`[3,1,1,1]`; a bound below `16` materially constrains `[3,3]` and `[3,2,1]`.

## 6. Evidence scope

**AUTHOR-PROOF:** the legal coordinate change `(a,b,X)->(r,c,Y)`, formulas
(2)--(3), the branch split at `A2`, the logical use of pseudo-remainders only
under (10), the zero-dimensional conclusion from (14), and the specialization
warning in section 4.

**EXACT-COMPUTATION-SCOPED:** reconstruction of the Hensel coefficients through
`k6`, the quadratic form (4)--(6), discriminant (7), Groebner certificate (8),
pseudo-remainder structure (11), factorization (12)--(13), and gcd certificate
(14).  All arithmetic is over `QQ` or an exact rational-function field.

Not established: emptiness of the finite set (16), exclusion of the curve
`A2=0`, complete exclusion of `[3,3]`, `[3,2,1]` or `[3,1,1,1]`, the
multiplicity-two partitions, `r>2`, `ell=1`, the immersed `g=1` endpoint,
unrestricted JC2, or a counterexample.
