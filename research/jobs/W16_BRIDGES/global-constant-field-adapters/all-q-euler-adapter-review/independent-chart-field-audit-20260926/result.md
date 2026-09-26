# Independent audit: actual chart Euler field and general-ell compression

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Audited the source adapter
against the actual chart substitution and the same-pair polynomial identities.
Conclusion: the all-q chart formulas and the general-ell compression are valid
under their stated hypotheses. This is a conditional adapter only; it gives no
field obstruction, chart selector, higher-ell equilibrium theorem, or W16
conclusion.

## Actual chart and field interface

Fix one admitted chart

```text
x = u^(-q_chart),
y = u^(q_chart+e) * (chi - beta(1/u)),
A = P(x,y), B = Q(x,y), J(P,Q)=kappa != 0.
```

The coordinate determinant, with rows `(x,y)` and columns `(u,chi)`, is
`(-q_chart*u^(-q_chart-1))*u^(q_chart+e) = -q_chart*u^(e-1)`. Hence the
Jacobian of the actual output pair is

```text
j = J_(u,chi)(A,B) = -q_chart*kappa*u^(e-1).
```

Here `q_chart` is the Kummer exponent in the chart. It is independent of
`q_out=deg_t(Q)=d*k` in the common-leading-form compression below, and also
independent of residue degree. For `q_chart>1`, `u` is in the chart/Kummer
field; the source field generally contains `u^q_chart=1/x`, not `u` itself.
The displayed map is dominant because its coordinate determinant is nonzero
in the function field, so it embeds the original `K_source=C(x,y)` into
`K_chart`. Moreover, `K_chart=K_source(u)` since
`chi=y/u^(q_chart+e)+beta(1/u)` and `u` satisfies
`u^q_chart=1/x`. Thus this is a finite separable extension of degree at most
`q_chart` (often exactly that degree); the lifted source derivation is unique
in characteristic zero. This is the faithful source/cover interface needed
for a field argument, while leaving the source itself unchanged.

The actual source Euler derivation `V` is determined on `K_source=C(x,y)` by
`V(P)=hP`, `V(Q)=kQ`; its lift to `K_chart=C(u,chi)` is unique. Set

```text
Dhat_u   = h*A*B_chi - k*B*A_chi,
Dhat_chi = k*B*A_u   - h*A*B_u,
Dhat     = Dhat_u*d/du + Dhat_chi*d/dchi.
```

Both coefficients are polynomials when `A,B` are in the admitted chart ring.
Direct expansion gives
`Dhat(A)=h*A*(A_u*B_chi-A_chi*B_u)=h*j*A`; the analogous expansion gives
`Dhat(B)=k*j*B`. The cross terms in
`partial_u(Dhat_u)+partial_chi(Dhat_chi)` cancel in mixed derivatives, leaving
`div(Dhat)=(h+k)*(A_u*B_chi-A_chi*B_u)=(h+k)*j`. In the fraction field,
`Dhat=j*V_lift`. Therefore

```text
Dhat(A^k/B^h)/(A^k/B^h) = k*(h*j) - h*(k*j) = 0.
```

Since `j` is nonzero in the field, multiplication by `j` preserves the
constant field and preserves this rational first integral. For `e>1`, however,
`j` is nonconstant (and vanishes at the chart boundary `u=0`): the output
cofactors are `h*j` and `k*j`, and the output divergence is `(h+k)*j`, not
constant eigenvalues or constant divergence. Equilibrium spectra or
constant-cofactor classification cannot be transported through this time
change. Even at `e=1`, the constant multiplier is `-q_chart*kappa`, so any
claimed eigenvalues must account for that scaling.

## General-ell exact source compression

Use source coordinates `(s,t)` and assume on the same actual pair

```text
deg_t(P)=p=d*h, deg_t(Q)=q_out=d*k,
lc_t(P)=alpha*r(s)^h, lc_t(Q)=beta0*r(s)^k,
alpha*beta0*r != 0,
lambda=beta0^h/alpha^k.
```

These common leading forms are extra hypotheses, not consequences of the two
degrees. For `W=Q^h-lambda*P^k`, assume its actual degree is `w<d*h*k` and
its leading coefficient `g0(s)` is nonzero. Put `L0=h*k-h-k` and
`ell=w-d*L0`. The full polynomial identity

```text
Q^(h-1)*(h*P*Q_t-k*Q*P_t) = P*W_t-k*W*P_t
```

is exact: expansion cancels the two `lambda*P^k*P_t` contributions. The top
coefficient on the right is
`(w-k*p)*alpha*r^h*g0`, with
`w-k*p = w-d*h*k = ell-d*(h+k) != 0`. Thus it cannot cancel. Since the
left factor `Q^(h-1)` has degree `(h-1)*d*k` and leading coefficient
`beta0^(h-1)*r^(k(h-1))`, polynomial exact division gives, for

```text
U=(h*P*Q_t-k*Q*P_t)/kappa,
```

```text
deg_t(U)=p+w-1-(h-1)*q_out = ell-1,
lc_t(U)=(w-d*h*k)*alpha*g0 /
         (kappa*beta0^(h-1)*r^L0).
```

This is the same as the negative `(d*h*k-w)` form. The quotient is already a
polynomial by its definition; the displayed leading coefficient in particular
imposes the divisibility constraint that this rational expression in `s` be
polynomial. Nonzero leading term forces `ell>=1`; `ell<1` is impossible.

For `Z=(k*Q*P_s-h*P*Q_s)/kappa`, expansion of the two derivatives and
`J(P,Q)=kappa` gives `V=U*d/ds+Z*d/dt`, `V(P)=hP`, `V(Q)=kQ`, and
`div(V)=h+k`. If `U=sum_(j=0)^(ell-1) a_j(s)t^j`, then
`partial_t Z=h+k-partial_s U`. Integrating coefficientwise yields

```text
Z=c(s)+(h+k)*t-sum_(j=0)^(ell-1) a_j'(s)*t^(j+1)/(j+1).
```

This is an exact full-polynomial compression with one bottom function `c(s)`;
it does not bound `ell`. At `ell=2`, `U` is affine in `t`; for `ell>2`, the
extra coefficients and their actual-chart membership conditions remain. No
affine-in-`t` equilibrium formulas or termination argument have been extended
to those cases here.

## Faithful use and first falsifier

The adapter can be used only after identifying one unchanged admitted source
pair, its injection `K_source -> K_chart`, and the actual `A,B,j` above. It
faithfully transports the source ratio `P^k/Q^h` and the constant field under
the nonzero rational multiplier. It does not assert a Fermat-Hamiltonian
presentation, a stable curve field with a rational slice, or nonexactness of a
dual differential. The first falsifier for a proposed application is to
recompute the determinant and the `Dhat` actions from that pair's actual chart
substitution, then check polynomiality at `u=0`; for general `ell`, also verify
the common leading forms and the full polynomial identity on the same arrays.

This review addresses only the adapter. All source exclusions and profile
claims remain conditional on their own full hypotheses and independent
reviews.
