# Source lower row versus the actual generic-q Jacobian row

Disposition: **scoped narrowing**. This records the first forced lower source
identity and sharpens its comparison with the actual chart determinant. It
proves neither a q>1 exclusion nor actual q=1 admission.

## First forced lower source identity

Fix the unchanged source pair and frame from the reviewed terminal adapter.
After its lawful target shears, write

```text
P=a(x)y^p+A(x)y^(p-1)+...,   Q=b(x)y^s+B(x)y^(s-1)+...,
p=d*h, s=d*k, gcd(h,k)=1, h,k>=2,
a=alpha*rho^h, b=gamma*rho^k.
```

Since `J_(x,y)(P,Q)=kappa` and `p+s-2>0`, its coefficient of
`y^(p+s-2)` must vanish:

```text
(s-1)a'B + s A'b - p a B' - (p-1)A b' = 0.       (L)
```

This is the first lower row forced in the original source coordinates. The
accepted terminal reduction of (L) is the already established relation
`W'=-(rho'/(d*rho))*W`, for `W=k*A/a-h*B/b`, and its dichotomy `W=0` or
`rho` a d-th power in `C(x)`; it is not rederived here. Neither form of (L)
uses or changes an admitted chart's q, e, or beta.

## Exact lowest row for one actual chart

For an actually admitted chart retain its parameters and source embedding:

```text
x=u^(-q), y=u^n(c-beta(u^(-1))), n=q+e,
P=sum_(j=0)^p f_j(x)y^j, Q=sum_(j=0)^s g_j(x)y^j.
```

Set `w=u^(-1)` and define the actual normalized pullback coefficients

```text
U_l(w)=sum_(j=l)^p binom(j,l) f_j(w^q)(-beta(w))^(j-l) w^(-n*j),
V_l(w)=sum_(j=l)^s binom(j,l) g_j(w^q)(-beta(w))^(j-l) w^(-n*j).
```

Then `P_hat=sum_l U_l(w)c^l` and `Q_hat=sum_l V_l(w)c^l`. The chain rule
with the actual source chart gives

```text
J_(u,c)(P_hat,Q_hat)=-q*kappa*u^(e-1).
```

Consequently the first c-row, after `w=1/u`, is exactly

```text
U_0' V_1-U_1 V_0'=q*kappa*w^(-(e+1)).             (G_q)
```

The right side retains both the factor q and pole order e+1. In particular,
it cannot be normalized to the selected q=1 constant row unless the actual
chart has q=1 and e=1 (and this alone would not supply the other recurrence
hypotheses).

There is a useful exact expansion of (G_q). Put

```text
D_P(w)=sum_(j=0)^p [q*w^(q-1)*f_j'(w^q)-n*j*w^(-1)*f_j(w^q)]
                         (-beta(w))^j*w^(-n*j),
D_Q(w)=sum_(j=0)^s [q*w^(q-1)*g_j'(w^q)-n*j*w^(-1)*g_j(w^q)]
                         (-beta(w))^j*w^(-n*j).
```

Differentiating `U_0` gives `U_0'=D_P-beta' U_1`; similarly
`V_0'=D_Q-beta' V_1`. Thus the beta-derivative terms cancel in the
Jacobian row, and the same equation is

```text
D_P*V_1-U_1*D_Q=q*kappa*w^(-(e+1)).               (G_q')
```

This cancellation is only of the explicit `beta'` terms. The values
`(-beta)^j`, the weights `w^(-n*j)`, the evaluations `f_j(w^q),g_j(w^q)`,
and the sums over every source y-row remain. The leading pair enters through
`f_p=a`, `g_s=b`; the next pair enters through `f_(p-1)=A`,
`g_(s-1)=B`; every lower source row enters the same `U_0,U_1,V_0,V_1` sums.

## Exact gap to a selected q=1 R/J recurrence

The source identity (L), or its accepted terminal reduction, couples only the
source coefficients near the top y-degrees. It does not delete the lower
`f_j,g_j` terms in (G_q'), nor make their values independent of the same
arrays. The actual chart row also has the q,e-dependent derivative operator
`q*w^(q-1)*d/d(w^q) - n*j/w`, rather than the q=1,e-specific operator, and
its right side is `q*kappa*w^(-(e+1))`. The higher c-rows impose additional
zero equations on these same mixtures. Therefore importing a q=1 recurrence
requires proving that the actual same source pair has the recurrence's chart
parameters and coefficient support restrictions; terminal source degree
reduction does not establish that implication.

The exact remaining discriminator is the joint system consisting of (L),
all source membership bounds, (G_q'), and every higher c-row, on the one
unchanged source pair and the actual q,e,beta. No contradiction or full
compatible array has been obtained. Source/cover fields and endpoints remain
as in the actual chart packet; no determinant normalization or profile transfer
is used.
