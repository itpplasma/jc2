# R27 note 15 — exclude the centered `[5,1]` opposite-face stratum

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
the opposite point. Note 14 excludes only the literal centered sixfold slice
`A0=u^6`; it does not exclude translated sixfold roots.

**EXACT SLICE TREATED HERE.** Assume the multiplicity-five root of the opposite
face is already at the normalized opposite origin:

```text
A0=u^5(u-a),   a != 0.
```

This is a proper slice of the `[5,1]` partition. No source translation is used.
A translation `y -> y+alpha` does not preserve note 13's normalized coefficient
relations or its q=3 transverse rows, so the result below must not be promoted
to an arbitrary translated `[5,1]` face without an additional covariance or
direct alpha-dependent argument.

**FAILURE CRITERION.** An exact parameter choice in this centered slice with
nonzero q=3 residual scalar and opposite strict-transform polar intersection at
least `24` would refute this exclusion and must be handed to the R28
generic-time filter.

## 1. Legal scaling inside the centered `[5,1]` slice

Start from note 13:

```text
Psi(s,u)=A0+s B0+s^2 C0+s^3 D0+s^4 E0,
P=x^4 Psi(1/x,y).
```

With the repeated root already at `u=0`, write

```text
A0=u^5(u-a),   a != 0.
```

Over `C`, choose a square root of `a` and make the diagonal source scaling

```text
u=a v,
s=a^(1/2) sigma,
Psi_new(sigma,v)=a^(-6) Psi(a^(1/2) sigma, a v).
```

This is an invertible diagonal source change together with a nonzero scalar
target change. Direct substitution preserves the note-13 family form, with
transformed parameters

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

so the nonzero q=3 residual condition is unchanged. Within this centered slice
we may therefore assume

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

Both branches are impossible. Hence, for the literal centered slice,

```text
boxed:
lambda!=0 and A0=u^5(u-a), a!=0
  ==> P has an affine critical point.
```

So a `[5,1]` opposite face whose multiplicity-five root is already at the
normalized opposite origin cannot occur for a Keller component in the complete
smallest `q=3, ell=0` source cell.

This does **not** exclude the full translated `[5,1]` partition. The same
translation defect identified in note 14 applies: moving an arbitrary repeated
root to `u=0` changes the normalized coefficient relations and can reintroduce
lower toric rows.

The highest-value continuation is therefore to handle root position honestly:
either derive a covariance/re-normalization law for the note-13 family under
source translations, or compute the first strict-transform resultant
coefficients directly for `A0=(u-alpha)^5(u-beta)` and show that the required
order `24` is impossible for all `alpha!=beta`. The translated `[6]` family
`A0=(u-alpha)^6`, `alpha!=0`, is the simplest control for that calculation.

## 5. Evidence scope

**AUTHOR-PROOF:** the centered `[5,1]` scaling, the local deductions
`b0=b1=0`, the reduction of the submersion condition to (5), the branch split,
and the weighted normalization used in the final elimination.

**EXACT-COMPUTATION-SCOPED:** coefficients (8)-(10), reconstruction of
`E10,E11,E12`, the Groebner elimination (14)-(15), and the exact gcd (16).
The checker starts from the literal specialized centered family (1)-(4); it
does not assume the displayed elimination equations independently.

Not established: translated `[5,1]` faces, translated sixfold faces, the other
degree-six multiplicity partitions, `r>2`, the `ell=1` q=3 passport, the
immersed `g=1` endpoint, unrestricted JC2, or a counterexample.
