# Full-system branch audit for the generic-q lower row

Disposition: **scoped no-go on this continuation; both q>1 branches remain
open**. This test keeps one terminal source pair and one actual q>1 chart
`(q,e,beta)` fixed. It does not assume a numerical Keller pair.

## Source Jacobian branch calculation

Use the terminal notation from `source-lower-row-reduction-20260926.md`:
`p=dh`, `s=dk`, `a=alpha*rho^h`, `b=gamma*rho^k`, and
`W=k*A/a-h*B/b`. The source coefficient of `y^(p+s-2)` gives
`W' + (rho'/(d*rho))*W=0`. This has two logically separate cases:

* If `rho` is not a d-th power in `C[x]`, then necessarily `W=0`, so
  `k*A/(alpha*rho^h)=h*B/(gamma*rho^k)`.
* If `rho=theta^d` (absorbing a nonzero constant into `theta`), then the
  whole solution is `W=c/theta`, `c in C`. The subcase `c=0` is the same
  proportionality, while `c!=0` is an additional live subbranch. This
  follows by multiplying the equation by `theta`; it does not imply `c=0`.

These conditions are imposed on the same source coefficients as the actual
chart equations. For that chart they must be combined with every
`deg H_(ell,F)<= (q+e)deg_y(F)` bound, every determinant row
`D_0=-q*kappa*u^(e-1)`, `D_m=0` for `m>=1`, and the exact source equation
`J_(x,y)(P,Q)=kappa`. In particular its lowest normalized row is
`U_0' V_1-U_1 V_0'=q*kappa*w^(-(e+1))`; no replacement by a cover constant
is made. The branch computation adds no relation on the intermediate
source coefficients `f_j,g_j` (`j<=p-2,s-2`), which still occur in all
these H/J rows. I find no elimination of either branch from the full system.

## Hostile lower-row control

Take `d=3,h=2,k=3`, `rho=x^3`, `a=x^6`, `b=x^9`, and `p=6,s=9`.
For `A=B=0`, the first source lower row holds with `W=0`. Also, with
`A=x^5/3`, `B=0`, one has `W=1/x`, and
`W'+(rho'/(d*rho))*W=-x^(-2)+x^(-2)=0`; here `rho=theta^d` with `theta=x`.
These are only top-two-coefficient controls: they are not claimed to extend
to full `P,Q`, satisfy the complete source Jacobian, or meet an actual
chart's H/J constraints. They falsify any claim that the first lower source
row alone removes the d-th-power exception or forces `W=0`.

## Actual q=1 admission is a separate branch

For an actual q>1 chart, `u^q=1/x` and its cover coefficient field is
`L(u)`; this does not put `u` in the source field `L`. Thus neither the
q>1 H rows nor the above source dichotomy establishes an actual q=1 chart
for these same `P,Q`. If an actual q=1 chart is separately admitted, it has
its own `q=1` H/J equations and may be tested there; that is a different
case, not a consequence of the q>1 calculation. The independent proof of
such admission is absent here.

Consumer: `W16_SCOPE_ASSEMBLY`. This narrows the algebraic form of the
exceptional branch but yields neither a q>1 source exclusion nor q=1
admission, so it closes no source-complete alternative. Next discriminator:
derive an identity using the intervening H rows and all higher determinant
rows that excludes `W=0` for non-power `rho` and both `c=0,c!=0` for
`rho=theta^d`, or exhibit a full compatible array under one actual chart.
