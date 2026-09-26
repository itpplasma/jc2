# Terminal reduction of the first source lower row

Disposition: **genuine source-array narrowing; generic-q exclusion remains
open**. This is conditional on an unchanged Keller pair and an actually
admitted q>1 chart. It uses no chart-coordinate renaming.

After the reviewed source terminal shears, write

```text
P = a(x)y^p + A(x)y^(p-1) + ...,  Q = b(x)y^s + B(x)y^(s-1) + ...,
p=d*h, s=d*k, gcd(h,k)=1, h,k>=2,
a=alpha*rho^h, b=gamma*rho^k, alpha*gamma!=0.
```

The coefficient of `y^(p+s-2)` in `J_(x,y)(P,Q)=kappa` vanishes, giving

```text
(s-1)a'B + s A'b - p a B' - (p-1)A b' = 0.          (L)
```

Put `C=A/a`, `D=B/b` in `C(x)`, and `W=kC-hD`. Divide (L) by `ab`
and use `A'/a=C'+C*a'/a`, `B'/b=D'+D*b'/b`. The coefficient of `C` is
`s*a'/a-(p-1)*b'/b = k*rho'/rho`; the coefficient of `D` is
`(s-1)*a'/a-p*b'/b = -h*rho'/rho`. Since `s=dk`, `p=dh`, this gives

```text
s*C' - p*D' + (rho'/rho)*(k*C-h*D) = 0,
d*W' + (rho'/rho)*W = 0.
```

In an algebraic extension choose `z` with `z^d=rho`; then `(zW)'=0`, so
`zW=c0` for a constant `c0`. If `c0=0`, then `W=0`. If `c0!=0`,
then `z=c0/W` lies in `C(x)`, so `rho` is a d-th power in `C(x)` and,
since `rho` is polynomial, a d-th power in `C[x]` up to a nonzero scalar.
Therefore, whenever `rho` is not a d-th power, the next-to-leading source
coefficients obey

```text
k*A/(alpha*rho^h) = h*B/(gamma*rho^k).               (L0)
```

This relation is in the original source field. It is an additional necessary
condition on the same coefficient arrays, not a chart recurrence. The branch
`rho=theta^d` remains possible; the terminal invariant only gives
`gcd(d,deg rho)>=3`, which does not exclude that branch.

For an actual q>1 chart, (L0) must be combined on the same `P,Q` arrays with
all source membership rows

```text
H_(ell,F)(w) = sum_(j=ell)^D binom(j,ell) f_j(w^q)
               (-beta(w))^(j-ell) w^((q+e)(D-j)),
deg H_(ell,F) <= (q+e)D, F=P,Q, 0<=ell<=D,
```
and the exact determinant tower, whose lowest row is

```text
U_0' V_1 - U_1 V_0' = q*kappa*w^(-(e+1)),
U_ell=w^(-(q+e)deg_y(P))*H_(ell,P),
V_ell=w^(-(q+e)deg_y(Q))*H_(ell,Q).
```
The tower has zero right side in every higher c-row. Neither the reduction
of (L) nor (L0) controls the intervening source y-rows in the `H` mixtures,
and no incompatibility with the full tower is established here. In
particular this does not prove q=1 chart admission in the unchanged source
frame or eliminate any actual q>1 source.

**Precise block:** the remaining question is whether the two branches
`W=0` and `rho=theta^d` can each be excluded by the joint full H/J system
for at least one actual q>1 chart. The known terminal inequalities and beta
profile restrictions leave both branches arithmetically possible; they are
not full compatible-array witnesses. The other route would require an
independent theorem proving actual q=1 admission for this same unchanged
source frame. No such theorem is among the cited inputs.
