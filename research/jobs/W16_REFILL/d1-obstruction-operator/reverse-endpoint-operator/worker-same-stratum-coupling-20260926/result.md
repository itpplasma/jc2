# Same-stratum coupling of the complete rows: precise block

26 September 2026. Consumer `W16_INTEGRALITY`. This continuation writes the
same-pair system with the complete power, Jacobian, and membership arrays
coupled to the saturated endpoint strata. It yields no full-array solution or
all-strata exclusion. The endpoint/member defect control remains a falsifier
of automatic lifting only.

## One finite pair and its complete rows

Fix one pair `P,Q` in `I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, with
`W=Q^h-lambda*P^k`, `p=dh`, `q=dk`, `w=d(hk-h-k)+2`, `gcd(h,k)=1`,
`h,k>=2`, and the prescribed nonzero top coefficients. Use the complete
reciprocal arrays

```text
P=t^p A(s,zeta), Q=t^q B(s,zeta), W=t^w G(s,zeta), zeta=t^(-1),
A=sum_(i=0)^p A_i zeta^i, B=sum_(i=0)^q B_i zeta^i,
G=sum_(i=0)^w G_i zeta^i.
```

The same coefficient arrays must satisfy every coefficient of

```text
B^h-lambda*A^k = zeta^D G,       D=dhk-w,                 (R)
```
and every Jacobian coefficient row

```text
E_m = sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
    = h*kappa*[zeta^(m-1)]B^(h-1),   all m>=0,            (J_m)
```
with `kappa in C*`. The source membership rows are imposed on those same
ordinary coefficients `P=sum a_l(s)t^l`, `Q=sum b_l(s)t^l`:

```text
H^P_j(u)=sum_(l=j)^p (-1)^(l-j)*binom(l,j)*u^(2*l+j)*a_l(1/u) in C[u],
H^Q_j(u)=sum_(l=j)^q (-1)^(l-j)*binom(l,j)*u^(2*l+j)*b_l(1/u) in C[u].
```
Every index `0<=j<=p` and `0<=j<=q` is retained. `W in I` follows because
`I` is a ring; its membership rows, if included, are redundant and use the
coefficients determined by this same `R` identity. No rows are replaced by a
finite prefix.

Under full q=1 support, the complete constant-Jacobian requirement is
compressed to `C0=kappa!=0` and `C1=0` in ordinary coefficients, where

```text
C0=a0'*b1-a1*b0',
C1=2*a0'*b2+a1'*b1-a1*b1'-2*a2*b0.
```
The reversed endpoint is dependent by `J(P,W)=h*Q^(h-1)*J(P,Q)`. Thus all
power, membership, and exact nonzero-J rows still share one `A,B,G` and one
ordinary pair; the reverse endpoint supplies no new independent equation.

## Coupling to the saturated endpoint strata

Put `f=a0`, `g=b0`, `u=a1`, `v=b1`, `r=g^h-lambda*f^k`, and
`z=[t]W=G_(w-1)`. The actual first power row and endpoint Jacobian rows are

```text
z=h*g^(h-1)*v-lambda*k*f^(k-1)*u,
f'*v-u*g'=kappa,
f'*z-u*r'=h*kappa*g^(h-1),
g'*z-v*r'=lambda*k*kappa*f^(k-1).
```

Membership entails `deg_s z<=w+2`. In particular the exact divisibilities
retain `z`: `r'` divides both `f'*z-h*kappa*g^(h-1)` and
`g'*z-lambda*k*kappa*f^(k-1)`. No step sets `z=0`.

On the saturated endpoint locus retain
`h*f*g'-k*g*f'=ell*(s-xi)`, `ell!=0`, together with
`g^(h-1)*(h*f*g'-k*g*f')=f*r'-k*r*f'`. In the shared-simple-root
stratum, `f,g` share only their simple root `xi`, and
`ord_xi(r)=min(h,k)`; the corrected endpoint divisibilities give
`z=0 mod (s-xi)^(min(h,k)-1)`. In the coprime stratum the roots of `f,g,r`
are simple except for at most one double root at `xi`. If `r` has that double
root, the endpoint equations force `f'(xi),g'(xi),z(xi)` nonzero. If `f` or
`g` has the double root, the corresponding endpoint equation forces
`r'(xi)!=0`. These are local consequences only; combining them with (R),
all `(J_m)`, and all `H` rows has not supplied an elimination or a solution
on either stratum.

## Result and limits

The existing exact endpoint/member control has nonzero `kappa`, prescribed
top endpoints, every literal membership row, and the saturated linear
Wronskian, but its same-pair power difference has degree 16 where the target
is degree 5 in `(d,h,k)=(3,2,3)`. It falsifies the implication from endpoint
jets and membership to automatic support. The separate full-support/member
control has `kappa=0`; it cannot be combined with the first control because
that would change the pair. Therefore neither control decides feasibility of
the complete same-pair system above.

No exact finite pair satisfying all rows and `kappa!=0` was found, and no
all-strata contradiction was derived. This is a precise block at the complete
coefficient elimination step. The endpoint verifier was not rerun here:
`python3` lacks its `sympy` dependency in this worktree. Its recorded result is
prior evidence, not a reproduction in this continuation. No q>1/source-cover
transfer, source admission, literal-ring integrality, W16 closure, or JC2
conclusion follows. A decisive mathematical claim still needs fresh
independent Luna review frozen to its exact inputs.
