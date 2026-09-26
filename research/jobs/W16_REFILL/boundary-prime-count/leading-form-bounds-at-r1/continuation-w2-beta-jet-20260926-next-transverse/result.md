# Next transverse source-J row: residual `{2,3,5}`, `t=0`, `b_3 != 0`

Consumer: `W16_SCOPE_ASSEMBLY`. Outcome: a further exact necessary condition
for one unchanged source pair; the residual branch remains open. This is a
scoped continuation, not a full-source exclusion or W16 conclusion.

## Scope and immutable inputs

Use the exact dispatched job
`W16_REFILL/boundary-prime-count/leading-form-bounds-at-r1`. The current
endpoint calculation is
`continuation-w2-beta-jet-20260926/result.md`. The separate
`wave8-worker7-mixed-support-20260926/result.md`, with its independent Luna
review, excludes the full `t!=0` chart including `b_3,b_5!=0`; that argument
is not repeated here. The current independent review in
`review-independent-luna-20260926/review.md` concerns a different proposed
all-parameter route and does not certify this continuation.

Set `t=0`, `b=b_3!=0`, and retain `a=a_2`. On the actual unchanged source
`S=C[x,y]`, use the complete literal intersection presentation from the
previous endpoint calculation:

```text
H = x*y^3 + b^3 - 3*a*b*y,     B=x*H,
I = C[y,H,B],                  y^3*B=H*(H-p),
p = b^3-3*a*b*y.
```
The pair is still `P=F(y,H,B), Q=G(y,H,B)` with `F,G` polynomial arrays
representing members of this same intersection and
`J_(x,y)(P,Q)=kappa in C*`. No coefficient arrays are independently
chosen at the endpoint. No `q=1` recurrence or source/cover identification
is used.

## Second transverse derivative of the exact Jacobian

On the actual source line `y=0`, the endpoint data are

```text
(H,B)=(b^3,b^3*x),
(H_y,B_y)=(-3*a*b,-3*a*b*x),
(H_yy,B_yy)=(0,0),
(H_yyy,B_yyy)=(6*x,6*x^2).
```
For any `T(y,H,B)`, evaluate all right-hand sides below at
`(y,H,B)=(0,b^3,b^3*x)` and define the endpoint differential operator

```text
D = partial_y - 3*a*b*partial_H - 3*a*b*x*partial_B.
C0(T)=D T,
C1(T)=D^2 T,
C2(T)=D^3 T + 6*x*partial_H T + 6*x^2*partial_B T.
```
These are respectively `T_y`, `T_yy`, and `T_yyy` after composition with
the actual source coordinates, evaluated at fixed source `x`. In particular,
`C2` includes the nonzero third derivatives of `H` and `B`; omitting those
terms would not be the source transverse jet.

Set

```text
A0(T)=b^3*T_B,
A1(T)=partial_x C0(T),
A2(T)=partial_x C1(T),
```
where `partial_x` differentiates the endpoint expression, including its
`x`-dependence through `B=b^3*x` and through `D`. These are exactly
`T_x`, `T_xy`, and `T_xyy` on `y=0`: at general `y`, `T_x=y^3*T_H+H*T_B`,
so differentiating twice in `y` and then restricting yields the stated
identities.

The second derivative in `y` of the full exact source Jacobian is therefore
the following additional polynomial identity in `x`:

```text
A2(F)*C0(G) + 2*A1(F)*C1(G) + A0(F)*C2(G)
 - C2(F)*A0(G) - 2*C1(F)*A1(G) - C0(F)*A2(G) = 0.       (E2)
```
It follows by differentiating `P_x Q_y-P_y Q_x=kappa` twice in the same
source variable. Together with E0 and E1 in the preceding result, E2 retains
the complete same `F,G` arrays and the literal membership requirement
`F,G in I`; it does not create a free endpoint ansatz.

## Status and first unforced row

E2 is a necessary row, not a contradiction: the calculation here does not
eliminate the coefficient arrays of `F,G` subject simultaneously to the
relation `y^3 B=H(H-p)`, all literal membership conditions, E0, E1, and E2.
Thus the first unforced source-J coefficient after this continuation is the
third transverse derivative (the coefficient obtained by differentiating
`J_(x,y)(P,Q)` three times in `y` on `y=0`), coupled to the same membership
rows. The `t=0,b_3!=0` branch remains unresolved. No complete Keller source,
profile-wide exclusion, or W16 closure is claimed.
