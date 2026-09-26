# Wave 8 lead 1: all-q Euler adapter audit

Base: `da0d187541b33bd1bb76cbef7d55369e29ca22f3`.
Capsule: `W16_BRIDGES/global-constant-field-adapters/all-q-euler-adapter-review`.
Consumer: `W16_SCOPE_ASSEMBLY`.

## Result

The section 4 chart derivation and architecture-fallbacks section D compression
are algebraically consistent under their stated same-pair hypotheses. For
actual chart outputs `A,B in C[u,chi]`, write

```text
j = det d(A,B)/d(u,chi) = -q_chart*kappa*u^(e-1),
Dhat_u = h*A*B_chi-k*B*A_chi,
Dhat_chi = k*B*A_u-h*A*B_u.
```

The chain rule gives `Dhat(A)=h*j*A` and `Dhat(B)=k*j*B` because
`Dhat=j*V_lift` in the fraction field. Mixed derivatives cancel in the
divergence, so `div(Dhat)=(h+k)j`; logarithmic differentiation gives
`Dhat(A^k/B^h)=0`. Both coefficients of `Dhat` are polynomials. Since `j`
is nonzero in the chart function field, rational time change preserves its
constant field and the ratio. It does not preserve constant eigenvalues or
divergence: for `e>1`, `j` is nonconstant and vanishes at `u=0`; even for
`e=1`, it scales eigenvalues by `-q_chart*kappa`. The variables `u,chi` are
chart coordinates, not asserted source coordinates, and `q_chart` is distinct
from `q_out=deg_t(Q)=d*k` and any residue degree.

For section D, with `W=Q^h-lambda*P^k`, expansion verifies

```text
Q^(h-1)*(h*P*Q_t-k*Q*P_t) = P*W_t-k*W*P_t.
```

Under the exact common-leading-form hypotheses, the leading coefficient on
the right is `(w-k*p)*alpha*r^h*g0`, with `p=d*h` and
`w-k*p=ell-d*(h+k) != 0`. This also covers `w=0`, where `-k*W*P_t`
supplies the leading term. Exact division by `Q^(h-1)` is legitimate since
its stipulated leading term is nonzero. It yields `deg_t(U)=ell-1` and
`lc_t(U)=-(d*h*k-w)*alpha*g0/(kappa*beta^(h-1)*r^L0)`, so `ell<1` is
impossible. These conclusions use the same-pair common leading forms; numerical
degree data alone do not imply them.

The divergence equation determines
`V_t=c(s)+(h+k)t-sum_j a_j'(s)t^(j+1)/(j+1)` while leaving `c(s)` free.
It gives no upper bound on `ell`, and the `ell=2` affine formulas cannot be
extrapolated to higher delay. No same-array chart membership obstruction or
source-level exclusion follows from this adapter audit.

## Disposition and next discriminator

Conditional field interface verified; no new source obstruction and no status
promotion. Next impose both multiplied chart-membership equations for `ell>=3`
on the same source arrays, preserving the actual chart determinant and
separating `q_chart` from `q_out`. Fresh independent review is required before
any decisive downstream use. Evidence supplied by internal Luna worker 2;
the formulas above were integrated by the lead.
