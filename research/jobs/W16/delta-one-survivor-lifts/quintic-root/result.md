# Quintic-root delta-one survivor: full-array obstruction checkpoint

25 September 2026. **Narrowed; no all-degree nonzero-J contradiction or full
pair obtained.** This packet specializes the reviewed nonsquare ODE survivor
to `S_ode=sigma*(s-a)^5`, retains arbitrary even `d>=6` and coprime
`h,k>=2`, and records new same-pair equations beyond the ODE/root-order
test. All finite power and Jacobian rows and every literal membership row
remain imposed.

## Scope and root-order input

Work in the reviewed selected carrier
`I=C[t,st,s^2*t,c] subset C[s,t]`, `c=s^3*t+s`, with one unchanged
`P,Q in I` and `J_(s,t)(P,Q)=kappa!=0`. Use the strict delta-one profile

```text
in_t(P)=alpha*(r*t^d)^h,  in_t(Q)=beta*(r*t^d)^k,
p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
L=h*k-h-k, w=d*L+2, D=d*(h+k)-2.
```

The source degree filter retains only even `d>=6` for this nonsquare
quintic-root branch. The reviewed root-order classification forces
`r=const*(s-a)^(5*d/2)` and gives the unique rational first correction for
`S_ode=sigma*(s-a)^5`; these are imported conditions on this branch, not
reproved here. Let `x=s-a` as local notation only. Then, absorbing nonzero
scalars consistently,

```text
A_0=alpha*x^(5*p/2),  B_0=beta*x^(5*q/2),
G_0=c0*x^(5*w/2),    lambda=beta^h/alpha^k,
Z=G_1/G_0-(w/p)*A_1/A_0=-eta/(3*sigma*x^4), eta!=0.
```

The ODE solution is rational because `d` is even; its fourfold pole is
cancelled in the polynomial first-row compatibility below. The chart
coordinate in membership remains `s` and `u=1/s`; `x` is not substituted
for `s` there.

## Full same-pair finite arrays

Set `z=t^(-1)` and use the full finite expansions of this same pair and its
derived `W=Q^h-lambda*P^k`:

```text
P=t^p*A(s,z), Q=t^q*B(s,z), W=t^w*G(s,z),
A=sum_(i=0)^p A_i(s)z^i, B=sum_(i=0)^q B_i(s)z^i,
G=sum_(j=0)^w G_j(s)z^j.
```

Every coefficient is a polynomial in the marked variable `s`. The exact
power system, with zero padding, is

```text
B^h-lambda*A^k=z^D*G.
```
Thus its coefficient at `z^m` is zero for `0<=m<D`, equals `G_(m-D)`
for `D<=m<=d*h*k`, and has zero difference above degree `d*h*k`. No `G_j`
is an independent array detached from `A,B`.

The complete Jacobian system is, for every `m>=0`,

```text
E_m := sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
       = h*kappa*[z^(m-1)]B^(h-1).
```

Only rows through `m=p+w-1=q*(h-1)+1` can contribute; the `m=p+w` row
vanishes from its two zero factors and later rows vanish by support. `E_0`
is the reviewed leading relation, and `E_1` gives the displayed ODE for
`Z`. The higher rows are additional same-pair constraints.

Literal membership remains all of

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*a_ell(1/u) in C[u], 0<=j<=p,
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*b_ell(1/u) in C[u], 0<=j<=q,
```

where `P=sum_(ell=0)^p a_ell(s)t^ell` and
`Q=sum_(ell=0)^q b_ell(s)t^ell`. These are the exact necessary and
sufficient rows for this carrier and act on the same `A_i,B_i` in the power
and Jacobian systems. Every lower coefficient, including
`a_0=A_p` and `b_0=B_q`, is retained. `W`-membership follows because `I`
is a ring.

## New same-pair rows beyond the ODE

Since `D=d(h+k)-2>=28`, the first two power coefficients below the shift are
exact zero rows. The first row couples the same first corrections:

```text
R_1: h*B_0^(h-1)*B_1-lambda*k*A_0^(k-1)*A_1=0,
B_1=(k*beta/(h*alpha))*x^(5*d*(k-h)/2)*A_1.
```

The second identity is interpreted as a polynomial divisibility condition
when `k<h`; it preserves arbitrary admissible `h,k,d` rather than selecting
degrees. The next exact rows are

```text
R_2:
h*B_0^(h-1)*B_2 + binom(h,2)*B_0^(h-2)*B_1^2
-lambda*(k*A_0^(k-1)*A_2 + binom(k,2)*A_0^(k-2)*A_1^2)=0,

E_2:
(w-2)*A_0'*G_2-p*A_0*G_2'
+(w-1)*A_1'*G_1-(p-1)*A_1*G_1'
+w*A_2'*G_0-(p-2)*A_2*G_0'
=h*(h-1)*kappa*B_0^(h-2)*B_1.
```

These rows are genuine higher same-pair constraints; they are not part of
the reviewed root-order classification and are not solved by the ODE.

The top two membership rows also impose the exact first-row compatibility
for polynomials

```text
U_P=s^2*A_1-p*A_0,  U_W=s^2*G_1-w*G_0,
deg(U_P)<=3*p-1,    deg(U_W)<=3*w-1,
A_0*U_W-(w/p)*G_0*U_P=s^2*A_0*G_0*Z.
```

On this quintic branch it is the explicit polynomial equation

```text
A_0*U_W-(w/p)*G_0*U_P
= -(eta/(3*sigma))*s^2*A_0*G_0*x^(-4)
= -(alpha*c0*eta/(3*sigma))*s^2*x^(5*(p+w)/2-4).
```

The exponent is a nonnegative integer for every admissible `d,h,k`. Thus
the ODE pole alone gives no divisibility contradiction. The independent
`Q` top rows must also hold, in particular
`U_Q=s^2*B_1-q*B_0` with `deg(U_Q)<=3*q-1`.

## Lowest-t boundary equations

The complete arrays retain their lowest ordinary `t` coefficients, which
are the final `z` coefficients. The bottom power row is exactly

```text
G_w=B_q^h-lambda*A_p^k.
```

The last potentially nonzero Jacobian row is

```text
A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1),
```

since `p+w-2=q*(h-1)`. These rows couple `a_0=A_p`, `b_0=B_q`, and the
same derived `g_0=G_w`; they cannot be dropped when using the leading ODE
or the top membership rows. The intervening rows remain exactly all
`R_m` and `E_m` above, together with all `H^P_j,H^Q_j`.

## Disposition and boundary

This specializes the ODE survivor to its unique quintic-root correction,
records the forced first-power relation, the next full-array rows, first
membership compatibility, and the lowest-`t` boundary equations. The
first-row ODE pole cancels algebraically, while the higher and bottom rows
still couple all coefficients of one pair. I have not eliminated them,
proved an all-degree nonzero-J contradiction, or constructed a full pair.
A surviving finite prefix is not a polynomial-pair solution.

The result is conditional on the reviewed `q_chart=1,n=3,beta=s` carrier
and the source-filtered quintic profile. It makes no claim about other
charts, universal admission, literal `C[P,Q]` integrality, or JC2. No parent
state, graph, queue, or `PLAN.md` was edited.

## Provenance

Exact base commit and source hashes are recorded in `freeze.json`. This
packet has no independent review; the root-order conclusions cited here
remain imported from their reviewed scope.
