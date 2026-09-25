# Nonpower diagonal: the next same-source Jacobian row

25 September 2026. Scope: conditional `q=2,e=1,beta=w^2`, `R=d` with even
`d>=4`, `G=gcd(d,R)>=3`, `rho` not a `d`th power, and exact source condition
`Z=0`. This packet derives the first row after the reviewed first-subleading
pair is eliminated and gives its exact polynomial kernel together with the
membership filter. It does not claim a full Keller-pair obstruction.

## Inputs and prior result

The exact inputs are the reviewed [q2 residual control](../../../W16/q2-weight-residual-control-20260925/result.md)
and its [independent review](../../../W16/q2-weight-residual-control-20260925/review-independent-luna-low/review.md),
the [two-boundary jet result](../two-boundary-jet-coupling/result.md), its
[review](../two-boundary-jet-coupling/review-independent-luna-current/review.md)
and [erratum](../two-boundary-jet-coupling/review-independent-luna-current/erratum-2026-09-25.md),
and the [exact source intersection/B2 adapter](../../../W16/strategy-astra-max-20260925/refresh-117ed607/q2-intersection-b2-bridge/result.md).
The first result proves `d Z' + (rho'/rho)Z=0`; the nonpower hypothesis
therefore gives `Z=0`, hence `B=lambda rho^(k-h) A`, where
`lambda=k*gamma/(h*alpha)`. No division by `A` or `B` is made. The reviewed
jet control is respected: its `L_1` is only a normalizer boundary, never an
original-source curve, and its two first jets alone give no incompatibility.

## Exact next row

Write the next coefficients of the same source arrays as

```text
P = a Y^p + A Y^(p-1) + C Y^(p-2) + ...,
Q = b Y^s + B Y^(s-1) + D Y^(s-2) + ...,
```
where `a=alpha*rho^h`, `b=gamma*rho^k`, `p=dh`, `s=dk`.
The coefficient of `Y^(p+s-3)` in `{P,Q}=P_X Q_Y-P_Y Q_X` is

```text
(s-2)a' D + s b C' - (p-2) C b'
    + (s-1) A' B - (p-1) A B' - p a D' = 0.       (J_2)
```

This follows by summing the three coefficient pairs with index sums
`(0,2),(1,1),(2,0)`. Since `p+s-3>0`, the constant Jacobian has zero
coefficient there. It is the first still-unconstrained row after the two
reviewed top equations.

Substituting the exact `Z=0` relation gives the complete polynomial kernel of
this row on the requested branch:

```text
K = (s-2)a'D - p a D' + s b C' - (p-2)b'C
    + lambda*rho^(k-h) * ((s-1) A'A - (p-1)A A')
    - (p-1)*lambda*(k-h)*rho^(k-h-1)*rho' * A^2 = 0.
```

Equivalently the combined `A'B` and `AB'` part is
`lambda[(s-p)rho^(k-h) A'A -(p-1)(k-h)rho^(k-h-1)rho'A^2]`.
These formulas are polynomial even when `k<h`: from `B=lambda rho^(k-h)A`
being a polynomial, the indicated products have no pole; use the original
uncombined formula at roots of `rho` to avoid interpreting a negative power
separately. The complete kernel for this row consists of polynomial
`A,B,C,D`, with that relation, satisfying `J_2` and the coefficientwise
membership filter below. This is a description of one row's kernel, not of
all lower Jacobian rows.

No exceptional stratum is divided away. In particular `A=B=0` is included;
then `J_2` reduces to its homogeneous linear equation in `C,D`, and `C=D=0`
is a member for every allowed `rho`.

## Exact weight-membership coupling

For each array `F=sum_{a,j} f_{a,j}X^aY^j`, define its weight polynomial
`c_n(z)=sum_{2a-j=n} f_{a,j}z^j`. Membership in the exact q=2 intersection
ring is equivalent to, independently for every integer weight `n`,

```text
c_n(-z)=(-1)^n c_n(z),
(z+1)^ceil(n/2) divides c_n(z) when n>0.
```
There is no extra condition for `n<=0`. Apply this test to the *whole* `P`
and `Q` arrays, not separately to monomials or to `A,B,C,D` in isolation:
for fixed `n`, their contributions from every Y-index with `2a-j=n` are
summed before divisibility is tested. Thus the exact remaining kernel is
precisely the solutions of `Z=0`, `J_2`, and these all-weight conditions,
with arbitrary multiplicities of roots of `rho`, and with zero arrays retained.
This couples the derived row to exact membership without imposing an
unlicensed root-by-root restriction on summands.

## Consequence and limit

This next row is a genuine additional same-source equation, but it does not
by itself furnish an obstruction: the admissible zero subcase `A=B=C=D=0`
satisfies it and the membership test is still a condition on later
coefficients of the full arrays. For general `A`, the row couples `C,D` to a
quadratic expression in `A`; the exact membership divisibility above must be
applied to full weight polynomials. No proof that this polynomial kernel is
empty, or that it forces a later forbidden weight, follows here. Accordingly
the first unresolved equation is the next coefficient `Y^(p+s-4)` and its
coupling to the remaining full-array membership constraints (including the
constant Jacobian row).

The independent two-boundary control remains only a first-jet countermodel;
its `L_1` is not an original-source curve. The B2 adapter is a ring/Poisson
identification and does not admit the chart or exclude arbitrary bracket-one
pairs. Source and cover fields are not identified. This packet makes no global
Keller, source-admission, or JC2 claim.
