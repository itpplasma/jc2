# Wave 8 worker 4: generic-q lower-row audit

Base: `da0d187541b33bd1bb76cbef7d55369e29ca22f3`.
Consumer: `W16_SCOPE_ASSEMBLY`.

With source degrees `p=d*h`, `s=d*k`, common leading factors
`a=alpha*rho^h`, `b=gamma*rho^k`, the first forced source Jacobian row is

```text
(s-1)a'B+sA'b-paB'-(p-1)Ab'=0.
```

For `W=k*A/a-h*B/b`, this becomes
`d*W'+(rho'/rho)*W=0`. It forces `W=0` if `rho` is not a d-th power.
If `rho=theta^d`, it instead leaves the full branch `W=c/theta`, including
`c!=0`. This is a source-row conclusion only; it does not prove q=1 chart
admission.

For an actual chart with `u^q=1/x`, the chart determinant remains
`-q*kappa*u^(e-1)`. In `w=1/u`, the lowest normalized row is
`U0'V1-U1V0'=q*kappa*w^(-(e+1))`. Its expansion keeps the q-dependent
derivative operator, beta coefficients and weights, every source y-row, and
the q,e-dependent right side. Those terms prevent transfer of the selected
q=1 recurrence absent separate admission and support hypotheses. The joint
H/J system leaves both source branches unresolved; no full compatible array
or contradiction is established.

This independently checks the existing `full-system-branch-audit-20260926.md`.
Next discriminator: couple all actual chart membership rows and determinant
rows to the same source arrays, including the d-th-power exceptional branch.
