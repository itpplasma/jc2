# One-active monomial `C_0` with constant `D` deformation

12 September 2026. AUTHOR PROOF with exact replay; original unrestricted plane
JC2 remains OPEN.

## Statement

Let `p>=2`, `beta>=2`,

    D=t^beta+d,       d in C,
    C_0=c(z)t^a,      0<=a<beta,
    A=D^p+C_0,

and retain an arbitrary finite Magnus expression
`S=sum_q a_q A^(q/p)`. Assume the canonical tail has the required source
carrier `R_p=sigma(z)t+rho(z)` with `sigma=eta*z`, `eta!=0`. Then this family
is impossible over `C(z)`, independently of the equations in `R_1,...,R_(p-1)`.

## Exact carrier formula

For the `m`-th binomial term, write

    a*m=beta*n_m+r_m,       0<=r_m<beta.

Since `t^(a*m)=t^(r_m)(D-d)^(n_m)`, its contribution to the canonical row
`j` is

    sum_(k=0)^(n_m) binom(n_m,k)(-d)^(n_m-k)
      a_q*binom(q/p,m)c(z)^m*t^(r_m)*D^(-(p*m-q-k)),

so it contributes to `R_p` exactly when

    r_m=1,       q=p*(m-1)-k,       0<=k<=n_m.          (1)

Consequently the complete `t`-carrier is `sigma(z)=G(c(z))`, where

    G(X)=sum_m b_m X^m,                               (2)

with finite coefficients `b_m` obtained from (1), including every retained
Magnus column and every value of `d`.

There is no degree-one term in `G`. Indeed, `m=1` and `r_m=1` force `a=1`
and `n_m=0`; then (1) forces `k=0,q=0`, whose binomial coefficient is
`binom(0,1)=0`. For `a=0`, no residue-one term exists at all. Hence every
nonzero term of `G` has degree at least two.

If `c` is constant, `G(c)` cannot equal `eta*z`. If `c` is nonconstant, then
`G` and `c` are nonconstant rational maps on `P^1`, and

    deg(G(c))=deg(G)deg(c)>=2,

contradicting `G(c)=eta*z`, which has degree one. The zero polynomial `G=0`
is retained as the no-carrier stratum rather than removed by saturation.

This closes the one-active reduced monomial family for every `p,beta`, every
constant `d`, and arbitrary finite Magnus-column cancellation. It does not
cover source-dependent `d(z)`, moving `D` with intermediate `t` terms, several
active digits, independent Laurent monomials, endpoint coupling, or original
plane descent.

Replay: `check_one_active_c0_constant_d_closure.py`.
