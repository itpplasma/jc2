# R27 note 15 — exclude the `[5,1]` opposite-face stratum

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_q3_fivefold_plus_simple_opposite_face.py`.

## Working scope

**FULL-SCOPE GOAL.** Prove unrestricted JC2 or construct a genuine
characteristic-zero polynomial Keller nonautomorphism.

**ESTABLISHED FACTS USED HERE.** In the complete normalized smallest simple
`q=3, ell=0` source cell `(u,v;r)=(2,3;2)`, note 13 gives the full source family,
a fixed gradient-polar contribution `27` at the q=3 infinity point, and a base
contribution `30` at the opposite infinity point. Hence a critical-point-free
source must contribute exactly `24` more units from the strict transforms at
the opposite point. Note 14 excludes the `[6]` root partition.

**FIRST OPEN STEP.** Exclude or realize the next most singular proper partition
of the degree-six opposite face,

```text
[5,1].
```

**FAILURE CRITERION.** An exact parameter choice with nonzero q=3 residual
scalar and opposite strict-transform polar intersection at least `24` would
refute this exclusion and must be handed to the R28 generic-time filter.

## 1. Legal normalization of the `[5,1]` face

Start from note 13:

```text
Psi(s,u)=A0+s B0+s^2 C0+s^3 D0+s^4 E0,
P=x^4 Psi(1/x,y).
```

If `A0` has one root of multiplicity five and one distinct simple root,
translate the repeated root to zero. As in note 14, this source translation
preserves the literal rectangle and does not change the zeroth/first q=3
rows. Then

```text
A0=u^5(u-a),   a != 0.
```

Over `C`, choose a square root of `a` and make the diagonal source scaling

```text
u=a v,
s=a^(1/2) sigma,
Psi_new(sigma,v)=a^(-6) Psi(a^(1/2) sigma, a v).
```

This is an invertible affine-linear source change together with a nonzero
scalar target change, so submersion and existence of a polynomial Keller mate
are preserved. The note-13 family is preserved in form, with transformed
parameters

```text
b0' = a^(-11/2)b0,
b1' = a^(-9/2)b1,
b2' = a^(-7/2)b2,
c0' = a^(-5)c0,
c1' = a^(-4)c1,
c2' = a^(-3)c2,
d0' = a^(-9/2)d0.
```

In particular

```text
lambda'=b1'+d0'=a^(-9/2)(b1+d0),
```

so the nonzero q=3 residual condition is unchanged. We may therefore assume

```text
A0=u^5(u-1).                                      (1)
```

The complete family specializes to

```text
B=b0+b1 u+b2 u^2,
C=c0+c1 u+c2 u^2+2u^4-2u^5,
D=d0-b2 u,
E=u^4-u^3-c2 u-c1,                                (2)

Psi=A+sB+s^2C+s^3D+s^4E,
lambda=b1+d0 != 0.                                (3)
```

At the opposite infinity point the strict-transform gradient polars are

```text
F=Psi_u,
G=4 Psi-s Psi_s.                                  (4)
```

At `s=0`, the only common root of `F` and `G` is the fivefold root `u=0`;
the simple root `u=1` is not common because `A'(1)=1`. Thus a submersion would
force

```text
I_(0,0)(F,G)=24,
```

equivalently

```text
ord_s Res_u(F,G) >= 24.                            (5)
```

## 2. Two local coefficients are forced to vanish without CAS

Suppose first that `b0!=0`. Then

```text
G_s(0,0)=3b0 != 0,
```

so `G=0` solves analytically/formally as `s=phi(u)` with

```text
phi(u)=4/(3b0) u^5+O(u^6).
```

Since

```text
A'(u)=-5u^4+O(u^5),
```

substitution into `F` gives

```text
F(u,phi(u))=-5u^4+O(u^5).
```

Hence the local intersection is exactly `4`, contradicting (5). Therefore

```text
b0=0.                                               (6)
```

Now suppose `b1!=0`. Then `F_s(0,0)=b1`, so `F=0` solves as

```text
s=psi(u)=5/b1 u^4+O(u^5).
```

Using `B=b1u+O(u^2)`,

```text
G(u,psi(u))
 = -4u^5+3(5/b1 u^4)(b1u)+O(u^6)
 = 11u^5+O(u^6).
```

Thus the local intersection is exactly `5`, again contradicting (5). Hence

```text
b1=0,
```

and from (3)

```text
lambda=d0 != 0.                                    (7)
```

This part is purely local and does not use the exact checker.

## 3. Reduced resultant after `b0=b1=0`

Let

```text
R(s)=Res_u(F,G)=sum r_k s^k.
```

Exact elimination from (1)-(4), now with `b0=b1=0`, gives

```text
r7 = -10976 b2^5 c0.                                (8)
```

### 3a. Branch `b2=0`

With `b2=0`, the first useful coefficients are

```text
r8  = -200000 c0^4,
r10 |_(c0=0) = 5184 c1^5,
r12 |_(c0=c1=0) = -12500 d0^4.                     (9)
```

Condition (5) successively forces `c0=c1=0`, but the final expression in (9)
is nonzero by (7). Therefore the branch `b2=0` is impossible.

### 3b. Branch `b2!=0`

Equation (8) gives `c0=0`. The next coefficient is

```text
r8 |_(c0=0)
  = -1372 b2^4 (4 b2 d0-c1^2).                     (10)
```

Hence

```text
c1^2=4 b2 d0.                                       (11)
```

Because `b2 d0!=0`, also `c1!=0`.

Substitute (11). The vanishing of `r10,r11,r12` is a weighted-homogeneous
system in `(c1,c2,d0)` with weights

```text
wt(c1)=6,  wt(c2)=4,  wt(d0)=7.
```

Since `d0!=0`, choose `tau` with `tau^7=d0` and write

```text
c1=tau^6 X,
c2=tau^4 Y.
```

After removing nonzero monomial/scalar factors, the first three equations are

```text
E10 = X^7+256 X Y^2-512,                             (12)

E11 = 625 X^11+1232 X^8-6664 X^7 Y
    +160000 X^5 Y^2-320000 X^4-87808 X^3
    +315392 X^2 Y^2-301056 X Y^3
    +71680 X-5017600 Y,                              (13)
```

and `E12=0`, where `E12` is reconstructed verbatim by the companion checker
from `r12` after the same substitutions.

Exact lexicographic elimination of `(E10,E11)` gives a univariate necessary
factor

```text
G21(X)=X^21+1536X^14+65536X^7
       -1048576X^5+4194304X^3-536870912.             (14)
```

Reducing `E12` by the same exact Groebner basis gives a nonzero scalar times

```text
H20(X)=X^20-2X^19+8X^18-16X^17+64X^16-128X^15
       +960X^14+512X^13-1024X^12+4096X^11
       -8192X^10+32768X^9-65536X^8+32768X^7
       -458752X^6+393216X^5-4718592X^4
       +9437184X^3-33554432X^2+67108864X
       -406847488.                                   (15)
```

The exact Euclidean gcd is

```text
gcd(G21,H20)=1.                                      (16)
```

Therefore (12)-(13) and `E12=0` have no common complex solution. This
contradicts (5) in the `b2!=0` branch.

## 4. Conclusion

Both branches are impossible. Hence

```text
boxed:
lambda!=0 and mult(A0)=[5,1]
  ==> P has an affine critical point.
```

So the `[5,1]` opposite-face partition cannot occur for a component of a
Keller map in the complete normalized smallest `q=3, ell=0` source cell.

Together with notes 13-14, the remaining opposite degree-six multiplicity
partitions are

```text
[4,2], [4,1,1], [3,3], [3,2,1], [3,1,1,1],
[2,2,2], [2,2,1,1], [2,1,1,1,1].
```

The next highest-value target is a **local multiplicity-four bound** reusable
for both `[4,2]` and `[4,1,1]`, rather than another full 13-parameter global
resultant. If multiplicity four cannot supply enough strict-transform polar
intersection even after coupling to the other repeated roots, two partitions
close at once. Any partition attaining the full `24` must be sent immediately
to the R28 Newton-edge time-residue filter.

## 5. Evidence scope

**AUTHOR-PROOF:** the legal `[5,1]` normalization, the local deductions
`b0=b1=0`, the reduction of the submersion condition to (5), the branch split,
and the weighted normalization used in the final elimination.

**EXACT-COMPUTATION-SCOPED:** coefficients (8)-(10), reconstruction of
`E10,E11,E12`, the Groebner elimination (14)-(15), and the exact gcd (16).
The checker starts from the literal specialized family (1)-(4); it does not
assume the displayed elimination equations independently.

Not established: the eight remaining proper multiplicity partitions, `r>2`,
the `ell=1` q=3 passport, the immersed `g=1` endpoint, unrestricted JC2, or a
counterexample.
