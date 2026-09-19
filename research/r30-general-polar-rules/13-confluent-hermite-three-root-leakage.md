# R30 note 13 — confluent-Hermite left nullspaces and a three-root leakage test

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** The R30
generalization programme and JC2 remain **OPEN**. Companion checker:
`check_three_root_confluent_hermite.py`.

This note gives the finite compatibility statement behind the two-root
relation in note 10, tests the first three-root degree-two model, and records
the first-contact split for the literal q=3 `[2,2,2]` support. It is not a
uniform contact-capacity theorem.

## 1. Confluent evaluation and its exact left nullspace

Let `alpha_i` be distinct roots, with prescribed normalized jets
`v_(i,j)=R^(j)(alpha_i)/j!` for `0<=j<mu_i`. Put

```text
L=sum_i mu_i,
V[(i,j),k] = binomial(k,j)*alpha_i^(k-j),   0<=k<L,
```

where the entry is zero when `k<j`. Thus `V` evaluates a polynomial in the
monomial basis `1,u,...,u^(L-1)` at the confluent nodes. Its determinant is

```text
det(V)=product_{i<ell}(alpha_ell-alpha_i)^(mu_i*mu_ell).       (1)
```

The distinct-root hypothesis makes this a unit. For a native band `R` of
degree at most `d`, let `E_d` be the first `d+1` columns of `V`. The data
vector `v` is realizable by such an `R` exactly when

```text
ell_q(v):=e_q^T V^(-1) v = 0,       q=d+1,...,L-1.              (2)
```

Indeed `z_q^T=e_q^T V^(-1)` is a left-null vector of `E_d` for every such
`q`, and these vectors form a basis of its left nullspace. Equivalently, in
the Newton-Hermite basis obtained by repeating each `alpha_i` `mu_i` times,
the quantities in (2) are the confluent divided differences of orders above
`d`. The determinant/Cramer form is valid without choosing an ordering beyond
the displayed row order.

For two smooth roots (`mu_1=mu_2=2`) and a quadratic band, (2) has one
condition. With `c=a+h`, it is

```text
2*(R(a)-R(c)) + h*(R'(a)+R'(c)) = 0.                 (3)
```

For three smooth roots and a quadratic band, there are three conditions.
At roots `0,1,2`, with data ordered as
`(R(0),R'(0),R(1),R'(1),R(2),R'(2))`, a left-null basis is

```text
(2,1,-2,1,0,0),
(3,2,-4,0,1,0),
(4,3,-4,0,0,1).                                   (4)
```

This is a rank statement with an exact failure criterion: if roots collide,
the determinant in (1) is not a unit; if `d>=L-1`, there is no compatibility
condition; and if some jet order is not actually demanded, it must be removed
from the confluent data rather than divided away.

## 2. Smallest three-root degree-two model

Take

```text
W=u*(u-1)*(u-2),
A=W^2,
B=W,
C=C0+C1*u+C2*u^2,
Psi=A+s*B+s^2*C+s^3*lambda,
G=6*Psi-s*Psi_s.                                   (5)
```

The roots are smooth double roots of `A`; `W'(0)=2`, `W'(1)=-1`, and
`W'(2)=2` are units. At a root write
`W(alpha+x)=w1*x+w2*x^2+...`. Direct Hensel extraction gives

```text
g1=0,
g2=4*(C(alpha)-1/4),
g3=3*(lambda-C'(alpha)/(2*w1)).                     (6)
```

Thus `g2=g3=0` at all three roots demands the six quadratic-band Hermite data

```text
C(alpha)=1/4,
C'(alpha)=2*lambda*W'(alpha).                       (7)
```

The unique degree-`<6` Hermite interpolant is

```text
H(u)=1/4+2*lambda*W(u),                              (8)
```

whose degree-three coefficient is `2*lambda`. Applying the three displayed
left-null rows in (4) to (7) gives

```text
(2*lambda,8*lambda,16*lambda).                      (9)
```

These values use the displayed row basis (4), rather than the particular
`e_q^T V^(-1)` basis in (2); the basis change does not affect the
compatibility conclusion.

Consequently the degree-two `C` band cannot satisfy all six lower contacts
on `lambda!=0`. The leakage survives as a nonzero first forbidden Hermite
coefficient. This is the three-root analogue of note 11, but it is a finite
model: it uses `M=6`, `B=W`, and a prescribed `s^3` band.

The exact failure strata are visible. At `lambda=0`, the data reduce to the
constant polynomial `C=1/4`; with a degree-three `C`, (8) is realizable; and
when roots collide, the smooth confluent chart itself fails. With only two
roots and a degree-two band, the corresponding four Hermite data are
interpolable by a quadratic, so this model gives no obstruction. No division
by `lambda` is used in deriving (6)--(9).

## 3. Literal q=3 lower multiplicity-two support

For the packet-13 `[2,2,2]` support, write the three distinct roots as the
roots of `W` and `A0=W^2`. The literal native bands have the shape

```text
Psi=A0+s*B0+s^2*C0+s^3*D0+s^4*E0,
B0=b0+b1*u+b2*u^2,
D0=d0-b2*u,
lambda=b1+d0,
G=4*Psi-s*Psi_s.                                   (10)
```

At every smooth double root the first local coefficient is

```text
g1=3*B0(alpha).                                      (11)
```

If `B0` is nonzero, a quadratic cannot vanish at all three distinct roots:
the value Vandermonde determinant is
`(beta-alpha)*(gamma-alpha)*(gamma-beta)`, a unit on the support locus.
Therefore at least one branch has a nonzero `g1` coefficient. If `B0=0`,
then `D0=d0=lambda`, and the third local coefficient is

```text
g3=d0=lambda.                                        (12)
```

Hence the simultaneous lower-contact system
`g1=g2=g3=0` at all three smooth roots is empty on the literal legal locus
`lambda!=0`: the nonzero quadratic case has a first-contact unit, while the
zero quadratic case has the leakage unit at the third contact. This is a
position-independent first-contact split, not a total polar-budget bound.
The final checker treats the displayed packet-13 band relations as its input
slice and verifies their local consequence; it does not rebuild the full
`C0/E0` coefficient relations from the general degree-six source.

## Scope and nonclaims

The checker proves the determinant/left-nullspace identities over exact
rational functions, the displayed three-root model, and the q=3 first-contact
split. The toy model is not a source-to-normal-form reconstruction. The q=3
statement treats only three distinct smooth double roots and the simultaneous
first three contacts; it does not bound the sum of later local intersections,
other multiplicity partitions, or the global polar budget. No generic-dimension
or finite-field inference, unrestricted Hermite theorem, Keller exclusion, or
JC2 conclusion is claimed.

## Verification

```text
python3 research/r30-general-polar-rules/check_three_root_confluent_hermite.py
```
