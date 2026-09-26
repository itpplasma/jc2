# Constant ODE profile: first-array and endpoint reduction

25 September 2026. Scoped analysis of only the square-branch profile
`S_ode=c` with `d>=3`, `h,k>=2`, `gcd(h,k)=1`. This gives the exact
first-array specialization and identifies the remaining same-array problem.
It establishes neither an all-row exclusion nor a nonzero-J construction.

## Setup and normalization

Use the selected carrier and exact finite arrays from
`research/jobs/W16/strict-delta-one/strict-membership/result.md`:

```text
p=dh, q=dk, L=hk-h-k, w=dL+2, D=d(h+k)-2=p+q-2,
P=t^p A(s,z), Q=t^q B(s,z), W=Q^h-lambda*P^k=t^w G(s,z), z=t^(-1),
R: B^h-lambda*A^k=z^D G,
E_m: sum_(i+j=m)((w-j)A_i'G_j-(p-i)A_iG_j')
       = h*kappa*[z^(m-1)]B^(h-1).
```

In the constant square profile, `r` is constant up to the absorbed scalar,
so normalize `r=1`, `A_0=alpha`, `B_0=beta`, and `G_0=gamma`, all nonzero,
with `lambda=beta^h/alpha^k`. Retain `kappa!=0`. The ODE solution is

```text
Z=G_1/G_0-(w/p)*A_1/A_0 = nu*s/(2*c)+C,   nu!=0, c!=0.
```

The `m=1` Jacobian row fixes the nonzero forcing parameter against the
prescribed nonzero Jacobian:

```text
-p*alpha*gamma*Z'=h*kappa*beta^(h-1),
nu=-2*c*h*kappa*beta^(h-1)/(p*alpha*gamma)
  =-2*c*kappa*beta^(h-1)/(d*alpha*gamma).
```

Set `H=A_1/alpha`. The `z^1` row of `R` and the definition of `Z` give

```text
A_1=alpha*H,
B_1=(k/h)*beta*H,
G_1=gamma*(Z+(w/p)*H).
```

Here `H` is rational a priori, but all three coefficients must be
polynomials. Since `A_0,B_0` are nonzero constants, polynomiality of `A_1`
forces `H` polynomial; this also makes `B_1,G_1` polynomial for every
`C`. The displayed `nu` relation makes the first Jacobian row hold for every
such `H`; it too imposes no restriction on `C`.

## First membership rows

For the exact `j=p-1`, `q-1`, and `w-1` rows of `P,Q,W` membership, define
`U_P=s^2*A_1-p*A_0`, `U_Q=s^2*B_1-q*B_0`, and
`U_W=s^2*G_1-w*G_0`. Their necessary degree bounds are

```text
deg(U_P)<=3*p-1, deg(U_Q)<=3*q-1, deg(U_W)<=3*w-1.
```

The shared compatibility is

```text
A_0*U_W-(w/p)*G_0*U_P=s^2*A_0*G_0*Z.                 (M1)
```

Substitution of the displayed `A_1,B_1,G_1` makes (M1) an identity for
every polynomial `H` and every `C`; the `Q` bound is the same degree control
on `H` as the `P` bound. In particular, choosing `H=0` makes `U_P,U_Q`
constant and `U_W=gamma*(s^2*Z-w)`, of degree at most three. Because
`p,q>=6` and `w>=5`, all three bounds hold for every `C`. This is only a
first-row compatible assignment, not a full array.

These are only the highest two ordinary-`t` coefficient membership rows.
The remaining literal conditions still are, simultaneously,

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                 u^(2*ell+j)*a_ell(1/u) in C[u], 0<=j<=p,
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                 u^(2*ell+j)*b_ell(1/u) in C[u], 0<=j<=q.
```

They constrain lower coefficients of the same `P,Q`; membership of `W`
follows from the ring property. Nothing in the constant-profile substitution
makes those remaining rows automatic.

## First unconsumed rows

Since `D=d(h+k)-2>=10`, the next common-power row is still a vanishing row:

```text
h*beta^(h-1)*B_2 + binom(h,2)*beta^(h-2)*B_1^2
 -lambda*(k*alpha^(k-1)*A_2+binom(k,2)*alpha^(k-2)*A_1^2)=0. (R2)
```

The next Jacobian row, after the constant-profile substitution, is

```text
-p*alpha*G_2'
 +alpha*gamma*((w-1)*H'*(Z+(w/p)*H)
              -(p-1)*H*(Z'+(w/p)*H'))
 +(w-2)*gamma*A_2'
 =(h-1)*k*kappa*beta^(h-1)*H.                         (J2)
```

These use the same `A_2,B_2,G_2` as `R2`; they do not determine a pair in
isolation. The first additional literal rows are `j=p-2` and `j=q-2`, for
example

```text
u^(3*p-6)*A_2(1/u) -(p-1)*u^(3*p-4)*A_1(1/u)
                    +binom(p,2)*u^(3*p-2)*A_0(1/u) in C[u],
```

and the identical expression with `p,A_i` replaced by `q,B_i`.

## Actual endpoint equations and boundary

The upper Jacobian endpoint is at `N=p+w-1=q*(h-1)+1` and must satisfy

```text
A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1),
B_q^h-lambda*A_p^k=G_w.
```

These are the high-order coefficients of the same arrays; they are not
implied by the ODE or `J2`. In ordinary `t` coefficients, write
`P=sum a_l(s)t^l`, `Q=sum b_l(s)t^l`. The bottom Jacobian endpoint is
`kappa=a_0'*b_1-a_1*b_0'`, and the bottom common-power coefficient is
`W(s,0)=b_0^h-a_0^k`. The full `H` rows constrain these endpoint
coefficients as well. Since the prescribed top coefficients here are
constants rather than degree-`2p`, degree-`2q`, or degree-`2w` polynomials,
the sharpened endpoint degree bounds from the nonconstant-root endpoint
packet do not apply; retain the exact `H` rows instead.

The constant profile therefore supplies no uniform exclusion from the ODE,
first `R/J` rows, and first membership rows: every `C` passes those checks
with `H=0`. This does not establish a finite-array control, since `R2`,
`J2`, the remaining membership rows, and both actual endpoints are still
coupled through one `P,Q`. Determining whether any `C` extends to all rows
is precisely the residual terminal coefficient problem for this profile.
The zero-J family is not used as nonzero-`kappa` evidence. No source
admission, target integrality, or JC2 conclusion follows.
