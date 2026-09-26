# Distinct q charts on one common source array

Disposition: **joint first-row image condition; no incompatibility proved**.
This is conditional on two actual admitted charts for the same source pair.
It preserves the common source variable x, the common Kummer normalization,
and the distinction between each cover coordinate and the source.

Let the charts be indexed by `i=1,2`, with `q_i>1`, `n_i=q_i+e_i`,
coordinates `x=t_i^q_i` and `y=t_i^n_i(c_i-beta_i(t_i))`. After the
reviewed source shears, take the same source output

```text
P(x,y)=sum_(j=0)^p f_j(x)y^j,   f_p(x)=alpha*rho(x)^h,
```

where `p=d*h` and `deg rho=R`. The top rows give the already known bounds
`q_i R <= n_i d` separately. The first lower membership row in chart i is
exactly

```text
H_(p-1,i,P)(t_i)
 = t_i^n_i*f_(p-1)(t_i^q_i)
   - p*beta_i(t_i)*alpha*rho(t_i^q_i)^h.
```

Define `Pi_i` to retain terms of degree greater than `n_i*p`. Both chart
conditions are the single stacked image equation

```text
( Pi_1(t_1^n_1*f_(p-1)(t_1^q_1)),
  Pi_2(t_2^n_2*f_(p-1)(t_2^q_2)) )
 = p*alpha*( Pi_1(beta_1(t_1)*rho(t_1^q_1)^h),
              Pi_2(beta_2(t_2)*rho(t_2^q_2)^h) ).
```

The left side is the image of one common polynomial `f_(p-1)(x)` under the
two substitution-and-tail operators. Thus the right-hand pair must lie in
that diagonal image. Within each chart, coefficients at a coincident target
exponent are the full convolution sum
`sum_(a,k: q_i*a+k=m) [x^a]rho^h * b_(i,k)` before projection; one must
combine those terms instead of assigning separate source coefficients to
beta support classes. The two `t_i` variables are not identified when
`q_1 != q_2`.

This is the first exact joint image condition beyond the common-rho top
bounds. It does not yet decide whether the actual chart tails lie outside
the diagonal image: for some beta supports and source degrees the projected
row may be vacuous, and no restriction here shows that all possible
`f_(p-1)` fail. Nor does it imply separate arrays may be chosen and then
combined. The remaining operator is to stack every `H_(ell,P)` and
`H_(ell,Q)` degree condition for both charts on the same source coefficients
and impose the exact source Jacobian (equivalently, each chart's full
`D_m` tower with right side `-q_i*kappa*u_i^(e_i-1)`). No contradiction or
complete compatible pair has been derived from that full system. The
q>1 source/cover field distinction and actual-chart hypotheses remain
essential.
