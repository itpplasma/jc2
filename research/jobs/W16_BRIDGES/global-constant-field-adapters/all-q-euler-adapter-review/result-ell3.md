# Scoped ell=3 Dhat adapter

Base: `cad573c12911ab688aa21afc9cea734e9539237a`.
Scope: the named higher-ell discriminator in `W16_BRIDGES`; conditional on the same-pair source compression and a simple root of its leading source Euler coefficient. This applies no source-wide selector.

## Actual selected chart and field

For the constructed transition, set `Y'=(s-a)/b_2`, `X=t`, `u=1/X`, and `chi'=X^3Y'+X`; `b_2 != 0`. Thus

```text
Y' = u^3 chi' - u^2,
s = a+b_2(u^3 chi'-u^2),  t=1/u.
```
The actual outputs are `A=P(a+b_2(u^3 chi'-u^2),1/u)` and `B=Q(...)`, in the admitted chart ring by the transition theorem. This is the q_chart=1, e=2, beta=X chart. The linear source re-expression `(s,t)=(a+b_2Y',X)` has determinant `b_2`; hence the pair's chart Jacobian is

```text
j = J_(u,chi')(A,B) = b_2*kappa*u.
```
The independent generic chart formula is `-q_chart*kappa_chart*u^(e-1)`; here `kappa_chart=-b_2*kappa`, not the pre-rescaling `kappa`. The source field embeds faithfully in `C(u,chi')`; `u=1/t` is already in it for this q_chart=1 chart. No coordinate of the original pair is replaced in `P,Q`.

For this same pair, define

```text
Dhat_u   = h*A*B_chi' - k*B*A_chi',
Dhat_chi'= k*B*A_u   - h*A*B_u,
Dhat = Dhat_u*d/du + Dhat_chi'*d/dchi'.
```
Then `Dhat(A)=h*j*A`, `Dhat(B)=k*j*B`, `div(Dhat)=(h+k)*j`, and `Dhat(A^k/B^h)=0`. Equivalently `Dhat=j*V_lift` for the lift of the actual source Euler derivation. Here `q_out=deg_t(Q)=d*k` in the common-leading-form compression; it is not q_chart or a residue degree. Since `j=b_2*kappa*u` is nonconstant, these are variable output cofactors, and no constant-eigenvalue or divergence conclusion transports through this multiplier.

## First higher-ell obstruction to the affine equilibrium argument

The exact source compression gives, for ell=3,

```text
U = a_0(s)+a_1(s)t+a_2(s)t^2,       a_2 != 0,
Z = c(s)+(h+k)t-a_0'(s)t-a_1'(s)t^2/2-a_2'(s)t^3/3.
```
Here `(U,Z)` are the actual source Euler components in `(s,t)`, with `V(P)=hP`, `V(Q)=kQ`, and `div(V)=h+k`. The delta-one affine-in-t equilibrium classification assumes `deg_t U<=1`; its first unavailable coefficient is precisely `a_2`. Thus its equilibrium and spectral conclusions do not apply to this ell=3 source. A valid reduction would have to derive `a_2=0` from the full same-array Jacobian/power coefficient equations and the actual chart-membership conditions, but exact degree `deg_t U=ell-1=2` under the stated nonzero leading-term hypotheses instead gives `a_2!=0`. No such reduction is available here. The cubic term `-a_2' t^3/3` in `Z` is an additional equation the ell=2 argument does not cover.

Disposition: exact conditional adapter passes; affine-in-t equilibrium transfer fails at coefficient `a_2`; higher-ell equilibrium or source exclusion remains open. No theorem promotion.
