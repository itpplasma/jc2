# Delta-one content fibre versus the forced ODE root

## Disposition

**Scoped narrowing, with a degree-two endpoint exclusion.** On the strict
`epsilon=1` branch, the full Wronskian content-fibre derivative determines the
leading local behaviour of the first correction ratio. Combining that identity
with the forced ODE rules out a P-zero content fibre when `p=deg_t(P)=2`, and
symmetrically rules out a Q-zero content fibre when `q=deg_t(Q)=2`. For degrees
at least three, the required correction-coefficient vanishing orders are
compatible with the fibre derivative constraints. The complete literal
membership rows have not been eliminated in those cases.

This remains conditional on the reviewed selected `q_chart=1,n=3,beta_chart=s`
carrier and one unchanged pair. It says nothing when `Pi=1` (there is no content
root to specialize at), and it is not a universal source or W16 conclusion.

## The Wronskian coefficient relation

Use the exact strict delta-one arrays

```text
P=t^p A(s,z), Q=t^q B(s,z), W=Q^h-lambda*P^k=t^w G(s,z), z=t^(-1),
A=A_0+A_1 z+..., B=B_0+B_1 z+..., G=G_0+G_1 z+...,
p=dh, q=dk, D=d(h+k)-2, w=dhk-D.
```

Here `epsilon=w-d(hk-h-k)-1=1`, `D>=3`, and the strict Wronskian factor is
`Xi=z^{-(D-1)}(k A_z B-h A B_z)=xi_0+xi_1 z`. Write

```text
xi_0=C_S S,   C_S=-D*alpha*c0/beta^(h-1) != 0,
eta=-2*kappa*beta^(h-1)/(alpha*c0*d),
```

as in the reviewed delta-one ODE normalization. Thus
`kappa/C_S=eta*d/(2D)`. The order-one common-power row gives
`B_1/B_0=(k/h) A_1/A_0` because `D>=2`. Expanding
`Omega/(AB)=-d_z log(B^h/(lambda*A^k))` through `z^D` then gives the exact
rational identity

```text
xi_1/xi_0 = ((D+1)/D)*Z + (1/(dh))*(A_1/A_0),
Z=G_1/G_0-(w/p)*(A_1/A_0).                         (1)
```

This is a same-array identity, not an additional ODE assumption.

## P-zero endpoint

Suppose `P(a,t)=0` and `Q(a,t)=c*t+e`, with `c!=0`. Exact Jacobian gives
`P_s(a,t)=kappa/c`; therefore `A(a,z)=0` and

```text
A_s(a,z)=(kappa/c) z^p.
```
In particular `A_1(a)=A_1'(a)=0`, so `ord_a(A_1)>=2`. The reviewed full
content-fibre calculation gives

```text
Xi(a,z)=0,  Xi_s(a,z)=h*kappa*z,
```
so `xi_1(a)=0` and `xi_1'(a)=h*kappa`. Let `nu=ord_a(S)` and write
`S=sigma*(s-a)^nu+...`, `sigma!=0`. Since `xi_0=C_S S`,

```text
xi_1/xi_0 ~ (h*kappa/(C_S*sigma))*(s-a)^(1-nu).
```
For a regular ODE root (`nu=1`), the equation gives
`Z(a)=eta/sigma`; (1) forces `A_1/A_0` to have a finite, nonzero value, hence
`ord_a(A_1)=ord_a(A_0)=hm`. This is compatible with `ord_a(A_1)>=2` in the
admitted root-order cases, so regular roots are not excluded here.

For a multiple ODE root, the rational ODE solutions have `nu!=2`; if `nu>2`,
its leading term is

```text
Z ~ eta/((2-nu)*sigma) * (s-a)^(1-nu).
```
Substitution into (1), using `kappa/C_S=eta*d/(2D)`, shows that the leading
coefficient of `A_1/A_0` at order `(s-a)^(1-nu)` is

```text
(dh*eta/(D*sigma)) * (dh/2 - (D+1)/(2-nu)),
```
which is nonzero. Since `ord_a(A_0)=hm=p*nu/2`, it follows that

```text
ord_a(A_1)=nu*(p/2-1)+1.                            (2)
```
The fibre derivative requires this order to be at least two. When `p=2`, (2)
is one, a contradiction. Since `p=dh` and `h>=2`, this is precisely the
`d=1,h=2` endpoint. For `p>=3`, (2) is at least two and supplies no
contradiction with the transverse derivative.

## Q-zero endpoint and membership boundary

If instead `Q(a,t)=0` and `P(a,t)=c*t+e`, the symmetric content-fibre formula
is `Xi(a,z)=0`, `Xi_s(a,z)=k*kappa*z`. The same calculation, using
`A_1/A_0=(h/k)B_1/B_0`, gives

```text
ord_a(B_1)=nu*(q/2-1)+1.
```
It contradicts `B_1(a)=B_1'(a)=0` when `q=2`; for `q>=3` it is compatible.

These local conditions were checked against the literal chart membership
formulation: every coefficient still has to satisfy its full `H^P_j(u)` or
`H^Q_j(u)` polynomiality row at `u=0` (the chart-infinity endpoint). Those rows
constrain the same coefficients globally, but the local orders above do not
by themselves violate any row, and no simultaneous elimination of all rows is
established. Both fibre endpoints are retained; no pair or omitted coefficient
is introduced. If `Pi=1`, all these specializations are vacuous and no
obstruction is claimed.

## Scope of the gap

The degree-two exclusions are exact consequences of the reviewed full
Wronskian identity, the first common-power row, exact-J fibre specialization,
and the forced rational ODE. For `p,q>=3`, deciding whether the orders in (2)
and its Q analogue can coexist with all power rows, every Jacobian row, and
every literal membership row remains open. No finite-prefix survivor is
promoted to a polynomial pair, and no parent status is changed.
