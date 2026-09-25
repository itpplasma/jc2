# Cubic-root ODE survivor: exact next-row narrowing

25 September 2026. **No full-system verdict.** This note specializes the
reviewed selected-carrier system to the non-power ODE shape
`S=sigma*(s-a)^3`, while retaining arbitrary even source degree `d>=6`.
It gives the first exact equations after the ODE row that any same-array
argument must use. It finds no contradiction and no full pair.

## Scope and frozen inputs

Assume the reviewed `q_chart=1,n=3,beta=s` carrier, one unchanged
`P,Q in I=C[t,st,s^2*t,c]`, `c=s^3*t+s`, and `J(P,Q)=kappa!=0`. Use the
reviewed terminal profile

```text
in_t(P)=alpha*(r*t^d)^h, in_t(Q)=beta*(r*t^d)^k,
p=dh, q=dk, gcd(h,k)=1, h,k>=2,
L=hk-h-k, w=dL+2, D=d(h+k)-2.
```

The selected nonsquare cubic-root branch has even `d>=6` after the reviewed
source-degree filter. Its root multiplicity in `r` is `m=3d/2`, because
`S` has exponent `2m/d=3` at `a`. Thus, absorbing scalars,

```text
r=(s-a)^(3d/2),
A_0=alpha*(s-a)^(3dh/2),
B_0=beta*(s-a)^(3dk/2),
G_0=c0*(s-a)^(3dL/2+3),
Z=-eta/(sigma*(s-a)^2).
```

The power exponents are integers since `d` is even. This is a conditional
q=1 source-profile screen, not universal source admission. The ODE/root
classification and source filter are imported only within their reviewed
scopes; neither is reproved here.

## Exact next equations on the same arrays

Write `A=sum A_i z^i`, `B=sum B_i z^i`, `G=sum G_i z^i`, with
`B^h-lambda*A^k=z^D G` and

```text
E_m = sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
      = h*kappa*[z^(m-1)]B^(h-1).
```

For this branch `D>=28`, so the next power coefficient, at `z^2`, is exactly
zero. It couples the same first and second coefficient arrays:

```text
h*B_0^(h-1)*B_2 + binom(h,2)*B_0^(h-2)*B_1^2
- lambda*(k*A_0^(k-1)*A_2 + binom(k,2)*A_0^(k-2)*A_1^2) = 0.  (R2)
```

The next Jacobian coefficient is

```text
(w-2)*A_0'*G_2-p*A_0*G_2'
+(w-1)*A_1'*G_1-(p-1)*A_1*G_1'
+w*A_2'*G_0-(p-2)*A_2*G_0'
= h*(h-1)*kappa*B_0^(h-2)*B_1.                         (J2)
```

Both are necessary full-system rows, not free ODE data. They still leave
`A_2,B_2,G_2` coupled to all higher rows. In particular no inference from
these rows alone that `kappa=0` is made here.

The complete membership constraints remain, for every `0<=j<=p` and
`0<=j<=q`,

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)*u^(2*ell+j)*a_ell(1/u) in C[u],
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)*u^(2*ell+j)*b_ell(1/u) in C[u].
```

Here `a_ell,b_ell` are from the same `P,Q` used in (R2), (J2), and every
other coefficient row. The `W` rows follow from `W=Q^h-lambda*P^k` and
closure of `I`. No membership row is asserted redundant beyond this.

## Why the first membership compatibility does not close the case

The reviewed first-row relation is

```text
A_0*U_W-(w/p)*G_0*U_P = s^2*A_0*G_0*Z,
deg(U_P)<=3*p-1, deg(U_W)<=3*w-1.
```

At `S=sigma*(s-a)^3`, the right side is divisible by
`(s-a)^(3d(h+L)/2+1)`, so the ODE pole at `a` is canceled. The right side
has degree `deg(A_0)+deg(G_0)` at infinity (the factor `s^2/(s-a)^2`
has degree zero). For `d>=6`, this does not exceed the combined degree
capacity `3p-1+deg(G_0)` or `3w-1+deg(A_0)` in the elementary degree test.
Thus root divisibility and the first-row degree bounds do not give an
immediate obstruction. This is only a failure of that simple test; it does
not claim that (R2), (J2), or the remaining membership rows are soluble.

## Boundary

This packet supplies a precise next-row same-array reduction and explains
why the ODE pole is harmless at the cubic root. It proves neither a uniform
nonzero-J contradiction nor existence. A finite prefix is not a polynomial
pair. Full elimination must retain every coefficient of
`B^h-lambda*A^k`, every `E_m`, and every literal membership row for one
unchanged pair. No universal chart, other `q`, literal target integrality,
or JC2 conclusion is claimed.

## Provenance

Base commit: `b64656298e6c03aa1b47fb0bba86a9c7caa3f68d`.
See `freeze.json` for exact input hashes and the digest of this packet.
