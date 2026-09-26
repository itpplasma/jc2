# All-q Euler adapter and general-degree compression review

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. The chart Euler
identities and general-`ell` compression are algebraically correct under
their explicit hypotheses. They give a faithful conditional interface, not
a source-wide field obstruction.

## Actual chart field

Let `V` be the weighted Euler derivation on the original source field
`K_source=C(x,y)`, with `V(P)=hP`, `V(Q)=kQ`. In an actually admitted
chart, `K_source` embeds finitely and separably into
`K_chart=C(u,chi)`. The lifted derivation is unique. With
`A=P o lambda_i`, `B=Q o lambda_i`, and the actual chart Jacobian
`j=J_(u,chi)(A,B)=-q_chart*kappa*u^(e-1)`, define

```text
Dhat=(h*A*B_chi-k*B*A_chi) partial_u
     +(k*B*A_u-h*A*B_u) partial_chi.
```

This is `j` times the lifted source Euler derivation and satisfies
`Dhat(A)=h*j*A`, `Dhat(B)=k*j*B`,
`div(Dhat)=(h+k)*j`, and `Dhat(A^k/B^h)=0`. When `e>1`, `j` varies and
vanishes at `u=0`; the first integral and constant field survive this
nonzero rational time change, while constant eigenvalues and divergence do
not. For `q_chart>1`, `u` belongs to the Kummer chart field, not generally
the source field. Keep `q_chart`, `q_out=dk`, cover degree, and residue data
distinct.

## General-`ell` source compression

Assume the same actual pair has exact common leading forms
`deg_t P=p=d*h`, `deg_t Q=q_out=d*k`,
`lc_t(P)=alpha*r(s)^h`, `lc_t(Q)=beta*r(s)^k`, with
`alpha*beta*r(s)!=0`; set `lambda=beta^h/alpha^k`. These are independent
hypotheses. The numerical degrees alone do not imply them. For
`W=Q^h-lambda*P^k` of degree `w<d*h*k` with leading coefficient `g0(s)`,
write `L0=h*k-h-k` and `ell=w-d*L0`. The exact identity

```text
Q^(h-1)*(h*P*Q_t-k*Q*P_t)=P*W_t-k*W*P_t
```

gives `U=(h*P*Q_t-k*Q*P_t)/kappa` with
`deg_t(U)=ell-1` and

```text
lc_t(U)=-(d*h*k-w)*alpha*g0 /
         (kappa*beta^(h-1)*r^L0).
```

Here `w-k*p=ell-d*(h+k)=w-d*h*k` is nonzero, so the leading term does
not cancel. Thus `ell<1` is impossible. The divergence identity determines
the other component as
`V_t=c(s)+(h+k)*t-sum_(j=0)^(ell-1) a_j'(s)*t^(j+1)/(j+1)`
when `U=sum a_j(s)t^j`. This leaves one bottom function and supplies no
upper bound on `ell`; chart membership and every same-pair coefficient row
remain necessary.

The hostile algebra control `A=u`,
`B=-q_chart*kappa*u^(e-1)*chi` has determinant `j` and exhibits variable
cofactors when `e>1`. It is not an admitted W16 source pair. It blocks the
inference that source weights or divergence remain constant after chart
rescaling.

The next same-source falsifier is to verify exact common leading forms for
one actual `P,Q`, perform the displayed division on those same arrays, and
check that the resulting `U,V` lie in the chart ring, including `u=0`.
Then derive a finite-cover Fermat-Hamiltonian model or a stable curve field
with `D(T)=1` and a complete dual differential. The checker in
`fallbacks-verification.json` verifies algebraic identities only; it is not
an independent source-adapter review. No field obstruction, chart selector,
or W16 exclusion follows from this calculation alone.
