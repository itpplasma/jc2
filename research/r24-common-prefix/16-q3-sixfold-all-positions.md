# R27 note 16 — exclude every sixfold opposite-face root

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker: `check_q3_sixfold_all_positions.py`.

## Working scope

**FULL-SCOPE GOAL.** Prove unrestricted JC2 or construct a genuine
characteristic-zero polynomial Keller nonautomorphism.

**ESTABLISHED FACTS USED HERE.** In the complete normalized smallest
`q=3, ell=0` source cell `(u,v;r)=(2,3;2)`, note 13 gives the complete
source family and the projective polar budget. A critical-point-free source
must contribute exactly `24` units of strict-transform polar intersection at
the opposite infinity point. Note 14 excludes only the centered slice
`A0=u^6`.

**OPEN STEP CLOSED HERE.** Exclude the full sixfold partition

```text
A0=(u-alpha)^6
```

for arbitrary `alpha in C`, without translating the source.

## 1. Local packet-13 form at the sixfold root

Put

```text
w=u-alpha.
```

Write the complete note-13 family as

```text
Psi=A+sB+s^2 C+s^3 D+s^4 E.
```

If `A0=(u-alpha)^6`, direct substitution of the note-13 coefficient
relations gives, in the local coordinate `w`,

```text
A=w^6,

C=C0+C1 w+C2 w^2-2 alpha^2 w^3+2 alpha w^4-2w^5,

E=(-C1+alpha C2+alpha^4)
  +(-C2-2alpha^3)w+3alpha^2 w^2-2alpha w^3+w^4.       (1)
```

The global quadratic/linear pair is

```text
B=b0+b1 u+b2 u^2,
D=d0-b2 u,
lambda=b1+d0 !=0.                                    (2)
```

At the opposite point the strict gradient polars are

```text
F=Psi_w,
G=4Psi-s Psi_s.                                      (3)
```

A submersion requires

```text
I_(s,w)=(F,G)=24.                                    (4)
```

## 2. High intersection forces a double zero of B

Let

```text
B=beta0+beta1 w+b w^2.
```

If `beta0!=0`, then `G_s(0,0)=3beta0`; solving `G=0` for `s`
and substituting into `F` gives

```text
I(F,G)=5.
```

If `beta0=0` but `beta1!=0`, then `F_s(0,0)=beta1); solving
`F=0` for `s) gives

```text
s=-(6/beta1)w^5+O(w^6),
G=-14 w^6+O(w^7),
```

and therefore

```text
I(F,G)=6.
```

Both contradict (4). Hence

```text
B=b w^2.                                             (5)
```

There are now two cases.

## 3. Case b!=0: distinguished polar branch

The noncentral polar branch coming from

```text
6w^4+2bs=0
```

has intersection contribution exactly `6`: on that branch the leading
coefficient of `G` is `-5w^6`.

The remaining polar branch is unique after the scaling `w=s z`. If its
contribution were large enough for (4), its first two coefficients force

```text
C0=0,
D0=C1^2/(4b),                                        (6)
```

where `D=D0-bw`.

Normalize `b=1` locally as follows. Choose `rho in C^*` with
`rho^7=b^2), put

```text
w=rho W,
s=(rho^4/b) S,
Psi_new=rho^(-6) Psi.
```

This is an invertible local change and preserves intersection multiplicity.
The local form (1) is preserved, with rescaled parameters. Write the rescaled
root position again as `a`, and put

```text
x=C1,  y=C2.
```

After (6), the central equation `F=0`, divided by `S^2` and evaluated at
`W=S z`, is

```text
0 = x+2z
  +S(2yz-1)
  +S^2(-2a^3-6a^2z^2-y)
  +S^3(6a^2z+8az^3+6z^5)
  +S^4(-6az^2-10z^4)
  +4S^5z^3.                                          (7)
```

Its derivative with respect to `z` at `S=0` is `2`, so it has one
formal/analytic solution

```text
z(S)=-x/2+O(S).
```

Along this branch write

```text
G(S,Sz(S))=S^3 sum_(j>=0) gamma_j S^j.               (8)
```

The conditions in (6) make `gamma_0=gamma_1=0`. Exact implicit expansion
of (7) gives, up to harmless nonzero scalar factors,

```text
P2 = -4a^3x-a^2x^3+x^2y^2+1,

P3 = 64a^3xy+64a^3+48a^2x^3y-8ax^4-x^6
     -16x^2y^3+16y,

P4 = 32a^6+48a^5x^2+18a^4x^4-32a^3xy^2
     -48a^2x^3y^2+24a^2x+16ax^4y+8ax^3
     +3x^6y+x^5+8x^2y^4,

P5 = -64a^6y-288a^5x^2y-180a^4x^4y+64a^4x^3
     +60a^3x^5+64a^3xy^3+9a^2x^7+160a^2x^3y^3
     -48a^2xy-32a^2-80ax^4y^2-48ax^3y
     -21x^6y^2-10x^5y+x^4-16x^2y^5.                 (9)
```

Here `Pj=0` is necessary for `gamma_j=0` for `j=2,3,4,5`
(the omitted factor in `P4` is `3`).

The exact Groebner basis over `Q` satisfies

```text
<P2,P3,P4,P5> = <1> in Q[a,x,y].                     (10)
```

Thus the central branch cannot even reach the order required by (4). This
excludes the complete `b!=0` branch for every root position `alpha).

## 4. Case b=0: the root position is forced to zero

Equation (5) now gives `B=0` globally. Hence

```text
lambda=d0=D0 !=0.                                    (11)
```

If `C0!=0`, Newton substitution in (3) gives
`I(F,G)=10). If `C0=0` but `C1!=0`, the first edge is
`6w^5+s^2C1=0) and gives

```text
I(F,G)=12.
```

Therefore (4) forces

```text
C0=C1=0.                                             (12)
```

With (12), exact elimination is only a three-parameter calculation
`(alpha,C2,d0)`. The strict-transform resultant
`R(s)=Res_w(F,G)` has

```text
[s^15]R = 64 d0 (4C2^3+27d0^2)^2,                   (13)

[s^16]R = 13824 alpha^4 C2^3 d0^2.                  (14)
```

Condition (4) makes both coefficients vanish. Since `d0!=0), (13) gives

```text
C2!=0,
4C2^3+27d0^2=0.
```

Then (14) forces

```text
alpha=0.                                             (15)
```

At `alpha=0` the exact note-14 calculation applies. Its next surviving
coefficient is

```text
[s^18]R
 =256 C2(2C2^6+21C2^3d0^2+81d0^4),
```

which becomes `7776 C2 d0^4!=0` under (13). Contradiction.

Thus the `b=0` branch is impossible for every `alpha) as well.

## 5. Conclusion

Both cases give

```text
boxed:
lambda!=0 and A0=(u-alpha)^6
  ==> P has an affine critical point
```

for every `alpha in C`.

Therefore the full sixfold opposite-face partition is excluded in the
complete normalized smallest `q=3, ell=0` source cell. This repairs the
scope limitation of note 14 without using source translation covariance.

The highest-value continuation is now the full `[5,1]` partition. The same
local first-band argument forces a double zero of `B` at its multiplicity-five
root. One may then retain the root position directly, as above, rather than
centering the source.

## 6. Evidence scope

**AUTHOR-PROOF:** the local first-band deductions, the reduction to the
distinguished central branch, the exact local scaling, and the `b=0`
reduction to `alpha=0).

**EXACT-COMPUTATION-SCOPED:** the four universal polynomials (9), the unit
Groebner basis (10), and the exact resultant coefficients (13)-(14), replayed
from the literal local packet-13 family by the companion checker.

Not established: the full translated `[5,1]` partition, the remaining
degree-six multiplicity partitions, `r>2`, the `ell=1` q=3 residual
multiplicity profile, the immersed `g=1` endpoint, unrestricted JC2, or a
counterexample.
