# Exact chart-Jacobian edge for the return rows

**Disposition: precise block.** The combined lower-row system has an exact
second-chart Jacobian formulation, but the chart edge supplies no further
uniform incompatibility on the residual `H` band.

Keep the same pair and combined member

\[
P\in I,\qquad W=V+bU\in I,\qquad J_{s,t}(P,W)=\kappa\ne0,
\]

with `I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s^3t+s`. In the actual
second chart the inverse coordinate change is

\[
s=u^{-1},\qquad t=u^3c-u^2,
\]

whose Jacobian determinant is
\[
\det\frac{\partial(s,t)}{\partial(u,c)}=-u.
\]

Therefore the *same* two polynomials satisfy the exact chart identity

\[
J_{u,c}(P,W)=-\kappa u.
\]

Equivalently, after substituting the full Laurent coefficient arrays of `P`
and `W`, every coefficient of `J_{u,c}(P,W)` vanishes except the coefficient
of `u^1c^0`, which is `-kappa`. In particular the determinant has a simple
zero along the actual missing divisor `u=0`. This is compatible with the
source-chart constant determinant because the coordinate transition itself
has a simple zero there; it does not force `kappa=0`.

This identity can be imposed alongside the combined endpoint rows
`M_n(u;b)` from `band-membership-rows-20260926/result.md` and the source rows
`A_k+bB_k`. It does not eliminate any coefficient of `V` or `bU` separately,
and it preserves every equal-valuation cancellation. Since the chart identity
is just the chain rule for an already admitted pair, it is a consistency
check, not an independent separator. I found neither a uniform recurrence
that violates it for `ceil(d/2)<=deg_t H<=d-1` nor a full same-`P` array
satisfying all source and chart rows with `kappa!=0`.

Scope remains the selected `q_chart=1`, `e=d`, `(h,k)=(2,3)` source chart.
This yields no reciprocal-integrality suffix, no universal chart-coverage
claim, and no transfer to `q_chart>1` or to a cover field.
