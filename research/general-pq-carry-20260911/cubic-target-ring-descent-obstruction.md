# Cubic target-ring descent: the conductor obstruction

13 September 2026. **REFUTED ROUTE / reusable hostile control.** The
conductor-normalization mechanism gives exact ramification data for the
surviving cubic source, but it does not attach the source projection to the
target ring. Original unrestricted JC2 remains OPEN.

## Working packet

Write

```text
R = x*(y^3+A*y+B) - c*y + C,       c != 0,
S = C[x,R],
M = S[P,Q],
U = C[P,Q],
L = C(x,y).
```

The established cubic results give

```text
M/S is finite,       Frac(M)=L,
J_(x,y)(P,Q)=kappa != 0,
C(R,P,Q)=L.
```

They do **not** give `M` finite over `U`, `R in U`, or even
`R in Frac(U)`. These are different ring and target-infinity assertions.

## Exact finite-cover data

For `x != 0`, the source equation is

```text
F/x = y^3 + (A-c/x)*y + (B+(C-R)/x),
```

and the order-different generator is `3*y^2+A-c/x`. Its discriminant is

```text
x^3*Disc_y(F/x) = -4*(A*x-c)^3 - 27*x*(B*x+C-R)^2.
```

At the reciprocal chart `w=1/y`, the equation is

```text
(R-C-B*x)*w^3 + (c-A*x)*w^2 - x = 0.
```

In the triple-root stratum, after translating `R` and `C`,

```text
x = w^2*(c+R*w),
J_(R,w)(P,Q) = -kappa*w.
```

Thus the Keller Jacobian records the finite-cover different, including the
zero/discriminant and `x=0` boundary charts. This still concerns the finite
order over `S`, not the target order `U`.

## Stronger exact obstruction: the target order is not finite

Let `v` be the valuation of `C(R,w)` at `w=0`, normalized by `v(w)=1`.
The reciprocal identity gives

```text
x = w^2*(c+(R-C)*w)/(1+A*w^2+B*w^3),
v(x)=2,       v(R)=0,       v(y)=-1.
```

The valuation ring contains `C[x,R]`. Since `P,Q` are integral over that
ring and a valuation ring is integrally closed,

```text
v(P),v(Q) >= 0,
C[P,Q,R] subset V_v,
y notin V_v.
```

Therefore `C[x,y]` is **not integral**, hence not finite, over
`C[P,Q,R]`. This is a theorem under the actual cubic source hypotheses, not
just the normalized hostile model. It proves that the quasi-finite
unramified birational surface map supplied by `dP,dQ` cannot be upgraded to a
finite or proper map by this route; the omitted `w=0` divisor is real.

This nonfiniteness is not itself a JC2 contradiction. It closes only the
finite-target-order option; a P1 proof still needs target-infinity control,
direct original-plane descent, or a one-divisor regularity theorem.

## Boundary valuations do not reach the affine Kummer divisor

The detector requires nonnegative order at a generic divisor `E_0` over the
affine curve `P=0` in the Kummer cover `Y^p=P`. Source-infinity divisors are
different DVRs. Their closures may meet `E_0` in codimension two, but endpoint
orders and intersection data do not transfer generic valuation inequalities.

The exact auxiliary control is

```text
P=u*v-1,       Y^p=P,       D_P(Y)=1/(p*Y^(p-1)),
f=D_P^K(Y).
```

With `v_{E_0}(Y)=1`, direct differentiation gives

```text
v_{E_0}(f)=1-p*K < 0.
```

At each of the two transverse boundary attachments of the closure of `P=0`
in `P^1 x P^1`, the corresponding order is `p*K-1>0`. Thus both endpoint
orders pass while the affine Kummer divisor still carries the pole required
by the detector. This is not a Keller pair; it is a reusable control against
the valuation-transfer inference.

The exact missing implication is therefore

```text
nonnegative source-boundary/end-point orders
    => v_{E_0}(D_P^K(V)) >= 0.
```

It remains unsupported for the actual cubic source.

## Astra max review: affine-modification route also balances

The following reviewed surface packages the cubic source without identifying
it with the target plane. Set

```text
u=x*y,       z=x*y^2,       h=x*y^3-c*y,
N=C[x,u,z,h].
```

Its defining relations are

```text
x*z=u^2,
x*h=u*(z-c),
u*h=z*(z-c),
R=h+A*u+B*x+C.
```

The displayed relations vanish under the source parametrization, and the
boundary strata are smooth for `c != 0`. The reviewed affine-modification
calculation has two boundary curves

```text
F={x=u=z=0},       E={x=u=0,z=c},
div_N(x)=F+2*E,     Cl(N)=Z[E],     K_N ~ E.
```

The reciprocal determinant gives the same canonical class for the pulled-back
Keller two-form:

```text
div_N(dP wedge dQ)=E.
```

Thus the class identities balance exactly. Factoriality of `C[P,Q]` does not
force `E` to disappear: pullbacks of target divisors may have additional
components whose classes balance it. This closes the affine-modification
class-group shortcut at the stated reviewed scope; it does not exclude the
surviving squarefree/triple cubic or prove JC2.

## Higher marked support: an exact survivor

In the cubic hatted chart, with `m=(X,W)`,

```text
Rhat = W^3+A*X^2*W+B*X^3-c*X*W+C*X^2,
in_m(Rhat)=X*(C*X-c*W),
Rhat^p in m^(2p),       Rhat^q in m^(2q).
```

Hence the two required marked ideals do not remove the cubic defect. The
`r=-p` Magnus mode starts at `w^(-n)` with `n=3p`; it contributes to none of
the source rows `F_1,...,F_(n-1)` or to the polynomial part. Varying its free
coefficient `a_(-p)` therefore leaves the higher marked tests unchanged,
although it changes `rho=a_(-p)` in `R_p`.

The exact missing containment remains

```text
I_canonical + I_degree + I_mark^P + I_mark^Q
    => S_force=0 or genuine plane degree loss.
```

No such universal containment is proved. This is a retained-mode control,
not a tuple-level proof of emptiness and not a JC2 counterexample.

## First unsupported implication

Let `Mtilde` be the normalization of `M` in `L`, with conductor

```text
cond(Mtilde/M) = {z : z*Mtilde subset M}.
```

The different and conductor control only

```text
S subset M subset Mtilde
```

and the finite morphism over `S`. They do not control

```text
U subset M.
```

Therefore the following implications are unsupported:

```text
regularity in Mtilde  =>  R in C[P,Q],
M/S finite           =>  R in Frac(C[P,Q]),
```

and target properness cannot be invoked until one proves `M` finite over `U`
or an equivalent target-infinity statement. This is a change of target ring,
not a missing normalization detail.

## Minimal hostile normalized model

Set

```text
s=w,       t=R*w,       U0=C[s,t] subset C[R,w].
```

Then

```text
C(s,t)=C(R,w),       R=t/s notin U0,
J_(R,w)(s,t)=-w.
```

The divisor `s=0` collapses to codimension two. This is not an original
polynomial Keller pair: its Jacobian is not constant and it lacks the source
membership hypotheses. It is retained only to block the abstract inference
from same-field normalization/conductor data to target-ring membership.

## Consequence

The conductor route is closed at its first bridge. A successful P1 proof must
add one of the following genuinely new inputs:

```text
M finite over U (or target properness),
R in Frac(U) plus nonnegative target-infinity orders, or
a direct original-plane degree reduction/valuation regularity theorem.
```

No one follows from the current cubic field identity, integrality over
`C[x,R]`, or the constant Jacobian alone.
