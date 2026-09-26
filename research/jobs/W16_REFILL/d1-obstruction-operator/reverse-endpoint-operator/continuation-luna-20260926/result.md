# Linear-C endpoint: first-jet reduction and the remaining finite-array gap

26 September 2026. Consumer W16_INTEGRALITY. This continuation gives exact
first-jet equations on the saturated linear-C locus and separates the shared
simple-root and one-double-root cases. It does not eliminate all finite
corrections. It confirms that endpoint and membership lifting alone cannot
imply the required power support.

## Fixed same-pair setup

Use the marked source ring
`I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, and one polynomial pair `P,Q in I`.
For the saturated degree-six profiles retain the actual bounds
`deg_t P=p=dh`, `deg_t Q=q=dk`, `deg_t W=w=d(hk-h-k)+2`, where
`W=Q^h-lambda*P^k`, `gcd(h,k)=1`, and `h,k>=2`. Keep the prescribed nonzero
top coefficients `A_0=alpha*rho^h`, `B_0=beta*rho^k`, and the prescribed
`G_0`; write the actual bottom jets as

```text
f=P(s,0),  u=P_t(s,0),  g=Q(s,0),  v=Q_t(s,0),
r=W(s,0)=g^h-lambda*f^k,  z=W_t(s,0),
kappa=J(P,Q)(s,0)=f'v-u*g' != 0.
```

On the saturated endpoint locus, `deg f=p`, `deg g=q`, `deg r=w` and their
leading coefficients are the nonzero leading coefficients of `A_0,B_0,G_0`.
The exact endpoint operator then gives

```text
C=h*f*g'-k*g*f' = ell*(s-xi),  ell=-D*lc(f)*lc(r)/lc(g)^(h-1) != 0,
g^(h-1)*C=f*r'-k*r*f'.
```

These equations are necessary consequences of complete power support; they
are not obtained by discarding any endpoint coefficient.

## What the endpoint jets force

Expanding the same identity `W=Q^h-lambda*P^k` to first order in `t` gives
`z=h*g^(h-1)*v-lambda*k*f^(k-1)*u`. Combining this with the same-pair
Jacobian endpoint `f'v-u*g'=kappa` yields the two exact identities

```text
f'*z-u*r' = h*kappa*g^(h-1),
g'*z-v*r' = lambda*k*kappa*f^(k-1).
```

Thus any finite correction preserving the bottom endpoints must satisfy both
identities before the higher power and Jacobian rows are considered. They do
not alone rule out either exceptional-root stratum: on a shared simple root,
`f=g=0` and `r` has order `min(h,k)`; on a double-root stratum the unique
double root is the zero `xi` of `C` in exactly one of `f,g,r`. The bottom
Jacobian is automatic in the shared-simple-root case. In the one-double-root
case it is exactly the condition that `f'` and `g'` are not both zero at
`xi`. This keeps the two cases separate without assuming a generic resultant.

The root classification uses only the linearity of `C` and the Wronskian
identity above. If `gcd(f,g)!=1`, its monic value is `s-xi`; `f,g` are simple
there and squarefree elsewhere, and `r` has order `min(h,k)` there with all
other roots simple. If `gcd(f,g)=1`, then `f,g,r` are pairwise coprime and
squarefree except possibly for a single double root at `xi` in one of the
three polynomials. In particular, a multiple root away from `xi` is excluded
by the exact order of the corresponding Wronskian.

## Finite-support falsifier and precise remaining block

For `(d,h,k)=(3,2,3)`, the exact endpoint witness in
`astra-xhigh-20260926T013522Z/result.md` has
`p=6,q=9,w=5`, prescribed `A_0=s^18`, `B_0=s^27`, a linear `C`, all literal
membership rows, and the nonzero bottom Jacobian `kappa=1`. Yet its actual
same-pair `Q^2-P^3` has degree 16 in `t`, with nonzero top coefficient
`-2768896*s^42/419576389587`. This exact defect disproves any automatic-lift
claim from the linear-C endpoint data, top coefficients, nonzero bottom
Jacobian, and full literal membership rows. Separately, the endpoint packet's
`P_0=f(c), Q_0=g(c)` control has the required power support and membership but
zero Jacobian; these controls are deliberately not joined into one pair.

The remaining block is to decide whether *any* single set of finite
corrections can simultaneously preserve `A_0,B_0,f,g,u,v`, satisfy every
coefficient row of `Q^h-lambda*P^k=t^wG`, every nonzero-forcing Jacobian row,
and every literal membership row. This must be done separately on the
shared-simple-root and possible double-root loci above. The first correction
is not a complete-array result, and no finite prefix supplies an extension.
No source/cover transfer, chart-admission conclusion, literal target-ring
integrality result, W16 closure, or JC2 conclusion follows.

Evidence paths: `astra-xhigh-20260926T013522Z/result.md` and
`astra-xhigh-20260926T013522Z/verify_endpoint.py` for the finite lift,
linear-C classification, exact degree-16 defect, and separated zero-J
control; `research/jobs/W16/strict-delta-one/strict-membership/result.md` for
the exact full-array R/J/H system. This is a scoped endpoint narrowing and
precise block, not an all-row proof.
