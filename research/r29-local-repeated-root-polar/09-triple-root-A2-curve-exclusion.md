# R29 note 09 — exclusion of the degenerate `A2=0` triple-root curve

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_triple_root_A2_curve_exclusion.py`.

This continues note 08 on the generic simple-shared-tangent triple-root branch.  We keep
its coordinates

```text
r=a+1,   c=b+3,   Y=X/c,
```

and the legal conditions

```text
r*c*Y != 0,
lambda = c(2-r)+3r-4 != 0.
```

After the already-forced equations `P2=k3=0`, note 08 writes the fourth Hensel
contact numerator as

```text
P4 = A2 c^2 + A1 c + S^2,
```

where

```text
A2 = alpha r^2 + beta r + gamma,
alpha=(Y-1)^2 (Y^4-6Y^3+5Y^2+4),

S=-Y^3 r+16Y r^3-32Y r^2+13Y r-8Y-16r^3+4r.
```

Note 08 proved that on `A2=0`, legality (`r!=0`) prevents `A1=S=0`.
Consequently every point of the high-contact branch `A2=P4=0` satisfies

```text
c=-S^2/A1.                                             (1)
```

The warning in note 08 is important: its generic pseudo-remainders were obtained
only after multiplying by powers of `A2`, and therefore cannot be specialized to
`A2=0`.  The calculation below instead starts from the **original exact Hensel
numerators** `N5,N6` reconstructed before that pseudo-division.

## 1. Direct restriction of `k5,k6` to the curve

Let `m_j=deg_c N_j` (`m_5=3`, `m_6=4`) and clear only the legal denominator
`A1` from (1):

```text
M_j(r,Y)
 = A1^m_j N_j(r,-S^2/A1,Y)
 = sum_i n_(j,i)(r,Y) (-S^2)^i A1^(m_j-i).             (2)
```

Thus `M_j=0` is exactly the original equation `k_j=0` on the branch (1); no
note-08 pseudo-remainder is being specialized.

Pseudo-reduce (2) only with respect to the **curve equation** `A2=0`, in the
variable `r` over `Q[Y]`:

```text
R5 = p5(Y) r + q5(Y),
R6 = p6(Y) r + q6(Y).                                  (3)
```

The use of pseudo-remainders here is harmless after splitting the zeros of the
leading coefficient `alpha`, which we do below.

For a common zero of `R5,R6,A2` with `alpha!=0`, two necessary univariate
conditions are

```text
Phi5 = Res_r(A2,R5)=0,
Delta56 = p5 q6-p6 q5=0.                               (4)
```

Exact characteristic-zero gcd gives

```text
gcd(Phi5,Delta56)
 = Y^34 (Y-1)^56 (Y^2+1) Q4(Y)^20 P16(Y)^2             (5)
```

up to a nonzero rational scalar, where

```text
Q4(Y)=Y^4-6Y^3+5Y^2+4,

P16(Y)=
 Y^16-14Y^15+42Y^14+210Y^13-1613Y^12+5092Y^11
 -4156Y^10-45516Y^9+294487Y^8-158390Y^7
 +934026Y^6-237350Y^5+980389Y^4-205408Y^3
 +348040Y^2-79520Y+4688.                               (6)
```

`P16` is irreducible over `Q`, is coprime to `alpha`, and the coefficient `p5`
is invertible modulo `P16`.  Hence on the only candidate left by (5) away from
`alpha=0` and the illegal value `Y=0`, equation `R5=0` determines

```text
r = -q5/p5  in Q[Y]/(P16).                             (7)
```

Substitution of (7) gives the exact identities

```text
A2=0,
S=0,
A1 != 0                                                (8)
```

in the degree-16 field.  Equation (1) therefore forces

```text
c=0,                                                   (9)
```

contradicting the legal simple-tangent branch `c=b+3!=0`.  Thus there is no
legal common zero of `k5,k6` on the `alpha!=0` part of `A2=0` on the `P16`
component.

## 2. The omitted `Y^2+1` factor

The corrected gcd has one additional factor that is not part of `alpha`.  It
must be checked separately rather than absorbed into the generic `P16` case.
The exact audit in note 14 reduces the original coefficient `A2` modulo
`Y^2+1` to

```text
A2 = 12 r^2 mod (Y^2+1).
```

Hence `A2=0` on this factor forces `r=0`, contradicting the legal chart
condition `r!=0`.  Equivalently, the saturated characteristic-zero system

```text
Y^2+1=0,  A2=0,  q*r-1=0
```

has Groebner basis `[1]`.  See
`14-triple-root-A2-y2plus1-audit.md` and its checker.

## 3. The leading-coefficient special values

After the `Y^2+1` factor is removed, the remaining values are the zeros of

```text
alpha=(Y-1)^2 Q4(Y).
```

They are small enough to inspect without any generic division.

* At `Y=1`, the full curve coefficient is

  ```text
  A2=32,
  ```

  so `A2=0` has no point.

* `Q4` is irreducible over `Q`.  In `Q[Y]/(Q4)`, `A2=0` is linear in `r` and
  gives

  ```text
  r = Y^3/4 - 5Y^2/4 - 1.                              (10)
  ```

  Direct substitution of (10) and (1) into the **original** `N5` has nonzero
  remainder modulo `Q4` (the checker verifies its gcd with `Q4` is one).
  Therefore `k5` cannot vanish at any root of `Q4`.

This exhausts `alpha=0`.  The value `Y=0` is already excluded by the legal
coordinate change and in any event belongs outside the generic branch.

## 4. Uniform local consequence

On the note-08 degenerate branch we already have `k1=k2=k3=k4=0`.  Sections 1--2
prove that a legal point cannot also satisfy both

```text
k5=0,   k6=0.
```

Therefore

```text
nu <= 6,
I(F,G)=6+nu <= 12.                                    (11)
```

So the entire `A2=0` exceptional curve of note 08 is eliminated as a
high-contact escape.  In particular it cannot carry the packet-13 missing polar
budget `24` for `[3,1,1,1]`.

The sole remaining generic simple-tangent triple-root problem is now the
**zero-dimensional `A2!=0` candidate set** of note 08 cut out after `k6` by its
coprime degree-30 and degree-34 plane equations.  The next highest-value step is
to evaluate the first new original Hensel coefficient on that finite quotient
algebra (with separate treatment of any vanishing linear-remainder coefficient).
A uniform `nu<18` closes `[3,1,1,1]`; a bound below `16` also materially
constrains `[3,3]` and `[3,2,1]`.

## 5. Evidence scope

**AUTHOR-PROOF:** the direct restriction (2), the branch split by `alpha`, the
logic from (4)--(9), and the conversion to `I<=12`.

**EXACT-COMPUTATION-SCOPED:** reconstruction of the original `N5,N6`, the
corrected factorization (5), the exact `Y^2+1` audit, irreducibility/coprimality
checks for `P16`, identities (8), and the direct quartic-field calculation
(10) with nonvanishing `N5`.  The checker uses exact `QQ` arithmetic only and
imports note 08 solely to reconstruct the pre-pseudo-division Hensel numerators.

Not established: emptiness of the finite `A2!=0` candidate set, complete
exclusion of `[3,3]`, `[3,2,1]`, or `[3,1,1,1]`, any multiplicity-two
partition, `r>2`, `ell=1`, the immersed `g=1` endpoint, unrestricted JC2, or a
counterexample.
