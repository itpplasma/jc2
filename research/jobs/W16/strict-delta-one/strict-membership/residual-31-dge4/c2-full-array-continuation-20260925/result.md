# Endpoint consequences for the [3,1] c2 residual

25 September 2026. This is a scoped consequence of all literal membership
rows and the exact bottom coefficients of the power and Jacobian identities.
It narrows the c2 branch but does not eliminate all finite arrays or construct
a full compatible pair.

## Scope

Keep the reviewed selected carrier and one unchanged pair `P,Q in I` with
`J_(s,t)(P,Q)=kappa != 0`, even `d>=4`, coprime `h,k>=2`,

```text
p=dh, q=dk, L=hk-h-k, w=dL+2, D=p+q-2,
S=sigma*(s-a)^3*(s-b), a!=b,
rho=gamma*S^(d/2),
in_t(P)=rho^h*t^p, in_t(Q)=rho^k*t^q.
```

This uses only scalar output rescaling by the nonzero leading constants, which
preserves `I` and leaves the Jacobian a nonzero constant; rename that Jacobian
`kappa`. No source coordinate is changed. Use the reviewed normalization
`W=Q^h-P^k=t^w G(s,1/t)`, with `G_0=delta*rho^L*S != 0`. The common-root
compression and its independently reviewed formulas for `c0,c1` are inputs
only. I do not repeat those formulas or the reviewed D+1 divisibility
argument.

Write ordinary t-coefficients as

```text
P=sum_(ell=0)^p a_ell(s)t^ell,
Q=sum_(ell=0)^q b_ell(s)t^ell,
W=sum_(ell=0)^w g_ell(s)t^ell.
```

Here `a_0,b_0` are the bottom coefficients, while the prescribed top
coefficients are `a_p=rho^h` and `b_q=rho^k`.

## What all H rows imply at the two endpoints

For any `F=sum_(ell=0)^N f_ell(s)t^ell in I`, its chart expression is
`F(1/u,u^3*c-u^2)=sum_(j=0)^N H_j(u)c^j`. Expanding back gives

```text
f_ell(s)=sum_(j=ell)^N binom(j,ell)*s^(j+2*ell)*H_j(1/s).
```

Since each `H_j` is a polynomial in `u`, this gives
`deg_s(f_ell)<=N+2*ell`. In particular, if the top coefficient `f_N` has
degree `2N`, then `H_N(u)=u^(3N)f_N(1/u)` has u-order `N`. Evaluating at
`t=0` means `c=1/u`; hence
`f_0(s)=sum_j s^j H_j(1/s)`. The `j=N` term has no positive powers of `s`,
and every `j<N` term has degree at most `N-1`. Therefore

```text
deg(a_0)<=p-1,  deg(b_0)<=q-1.
```

The ring `I` is closed under the power operation defining `W`, so all its
literal H rows hold as well. Its top t-coefficient is `g_w=G_0`, of degree
`2w`. Applying the same argument to `W` gives the exact additional bound

```text
r := W(s,0)=b_0^h-a_0^k,   deg(r)<=w-1.
```

The compressed bottom Wronskian is not a free polynomial. It is formed from
these same endpoint coefficients:

```text
c2 = h*a_0*b_0' - k*b_0*a_0'.
```

Differentiating the displayed exact expression for `r` and rearranging gives
the two polynomial identities

```text
b_0^(h-1)*c2 = a_0*r' - k*r*a_0',
a_0^(k-1)*c2 = b_0*r' - h*r*b_0'.
```

Thus, whenever `c2!=0`, both `a_0` and `b_0` are nonzero and the two
displayed divisibilities are necessary. This is a uniform consequence of the
full power relation and the full H system; it does not assume `c2` separately.

## The zero-c2 branch

The constant-in-t coefficient of the full Jacobian identity is

```text
kappa = a_0'*b_1 - a_1*b_0',
```

where `a_1,b_1` here denote the ordinary coefficients of `t^1`. If `c2=0`
and `a_0!=0`, the first Wronskian identity says
`a_0*r'-k*r*a_0'=0`, so `(r/a_0^k)'=0`. Consequently
`b_0^h=mu*a_0^k` for a scalar `mu`. If `mu!=0`, coprimality of `h,k`
implies `a_0` and `b_0` are scalar multiples of `f^h` and `f^k` for a
polynomial `f`. When `f` is nonconstant, `a_0'` and `b_0'` have a common
nonconstant factor; when `f` is constant, both derivatives vanish. Either
case contradicts the constant Jacobian coefficient. If `mu=0`, then
`b_0=0`. If `a_0=0` from the start, that is the other endpoint exception.

Therefore the full system excludes `c2=0` whenever both bottom coefficients
are nonzero. The only zero-c2 endpoint cases left by this argument have
`a_0=0` or `b_0=0`. In those cases the same Jacobian coefficient forces,
respectively, `b_0` or `a_0` to be linear and the opposite ordinary t
coefficient to be constant. This does not yet exclude either case using the
remaining array rows.

## High-degree endpoint branch and the remaining gap

Assume `c2!=0`; the first Wronskian identity shows `r!=0`, so put
`e=deg(r)`. If
`max(k*deg(a_0), h*deg(b_0))>e`, the top terms in
`r=b_0^h-a_0^k` must cancel. Coprimality then gives an integer `m`
with

```text
deg(a_0)=h*m,  deg(b_0)=k*m,  1<=m<=d-1.
```

The first Wronskian identity yields, using only polynomial degrees,

```text
e>=m*L+1,
deg(c2)<=e-1-m*L<= (d-m)*L.
```

If `max(k*deg(a_0), h*deg(b_0))<=e`, the endpoint degree bounds above leave a
separate low-degree case. Neither case contradicts `deg(r)<=w-1` by itself.
The two Wronskian divisibilities constrain c2, but I have not derived from
them and the remaining R/J/H rows a contradiction for `c2!=0`, nor excluded
the one-bottom-zero cases, nor found a full finite-array control.

The exact first remaining implication is therefore: eliminate the nonzero-c2
endpoint divisibilities and the one-bottom-zero stratum by extending them
through the *same* supported arrays and all intermediate power, Jacobian, and
membership rows, or produce one full compatible finite-array control. The
endpoint equations above are necessary consequences, not a finite-prefix
existence claim. They show that the H rows do not leave c2 free, so a no-go
claim based on c2 being unconstrained would be false. No source admission,
chart transfer, or W16/JC2 conclusion follows.
