# The d=4 prefix has no one-row repair

**Fixed-slice certificate only.** For the exact control through `n=w+1=7`
from `support-cut-continuation-20260925`, the still-free coefficient `b_8`
cannot repair both the `J[t^7]` row and the next power-support row. This
certifies failure of that chosen prefix under its fixed lower coefficients;
it does not exclude other controls or the full `[3,1]` branch.

## Exact elimination

Use the input's fixed parameters `d=4,h=2,k=3`, `p=8,q=12,w=6`,
`rho=(s^3(s-1))^2`, `a_8=rho^2`, and its exact coefficients `U,V` at
orders 7. Leave `b_8` arbitrary. The relevant two polynomials in `b_8` are

```text
J_7 = 8*b_8 + U' - 8*rho^2,
W_8 = 2*(s+1)*b_8 + 2*V - 3*s^2*rho^2.
```

The Jacobian equation `J_7=0` uniquely forces

```text
b_8=rho^2-U'/8.
```

Substitution into the power-support row gives the exact eliminated
polynomial

```text
W_8=(2*(s+1)-3*s^2)*rho^2-(s+1)*U'/4+2*V.
```

Here `deg(rho^2)=16`, so the first term has unique degree-18 contribution
`-3*s^2*rho^2`. The other pieces have degrees at most 17, 11, and 12:
`deg((s+1)*rho^2)=17`, `deg((s+1)*U')<=11` because `deg(U)=11`, and
`deg(V)=12`. Its leading coefficient is nonzero; hence `W_8 != 0` for the
forced `b_8`. Equivalently the two equations have no common solution in
`C[s]` on this fixed slice. This is the exact elimination, with no Groebner
cutoff and no restriction on `b_8` beyond the two rows being solved.

## Boundary

The elimination does not vary the earlier free parameters used to select
the `n<=7` control, and does not solve for another same-array prefix.
It also does not establish that every legal continuation reaches this
prefix. The full endpoint and literal membership rows in the input control
remain as stated, but its Jacobian already ceases to be constant at `t^7`
and its power difference fails at `t^8`; it is not a full pair.

The next genuine test is a parameterized same-array elimination before
fixing the earlier coefficients, or a uniform implication from the full
R/J/H system. The fixed-slice certificate supplies no such implication.
It is a scoped failure of this repair attempt, not a whole-branch no-go.

## Reproduction and provenance

This result is a direct substitution and degree argument using
`research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/support-cut-continuation-20260925/result.md`.
The same `J_7,W_8` formulas are independently recorded in
`research/jobs/W16_REFILL/c2-tail-intersection/uniform-tail-descent-test/result.md`;
this packet isolates them as the exact fixed-slice eliminant requested by
this capsule. No new executable verifier or independent review was run.
The source/cover distinction, same pair, and `kappa!=0` hypotheses are not
extended beyond that finite control.
