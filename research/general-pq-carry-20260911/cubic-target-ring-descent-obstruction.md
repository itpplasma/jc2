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
