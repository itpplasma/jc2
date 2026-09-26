# Simple-root delta-one survivor: full-array narrowing

25 September 2026. **Scoped narrowing; full nonzero-J system remains open.**
This packet treats the nonsquare ODE shape `S_ode=sigma*(s-a)` after the
reviewed source-degree filter. It keeps the marked coordinate `s` fixed: `a`
is retained throughout, and the chart-membership variable remains `u=1/s`.

## Scope and source filter

Assume the reviewed selected carrier `q_chart=1,n=3,beta=s`,
`I=C[t,st,s^2*t,c]` with `c=s^3*t+s`, one unchanged `P,Q in I`, and
`J_(s,t)(P,Q)=kappa in C*`. Use the strict delta-one profile

```text
in_t(P)=alpha*(r*t^d)^h,  in_t(Q)=beta*(r*t^d)^k,
p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
L=h*k-h-k, w=d*L+2, D=d*(h+k)-2.
```

For this nonsquare simple-root ODE shape, `d=2m` is even and
`r=(s-a)^m` up to a nonzero scalar. The source common-factor degree is
`deg_s(r)=m`, so the reviewed Moskowicz filter has
`gcd(d,deg_s(r))=m`. It covers `d=2,4`; the conditional source-profile
survivors are exactly the even `d>=6` considered here. This is only a
same-source `q=1` profile; it does not establish chart admission or cover
other charts.

Put `x=s-a` only as local notation for this root calculation. Do not replace
`s` by `x` in the membership equations. Then

```text
p=2*m*h, q=2*m*k, w=2*m*L+2, D=p+q-2,
A_0=alpha*x^(m*h), B_0=beta*x^(m*k),
G_0=c0*sigma*x^(m*L+1).
```

The reviewed ODE is

```text
2*sigma*x*Z' + sigma*Z = eta,   eta != 0,
```

whose unique rational solution is `Z=eta/sigma`. The homogeneous solution
is a multiple of `x^(-1/2)` and is not rational. Here
`Z=G_1/G_0-(w/p)*A_1/A_0` is still defined from the coefficients of the
same pair.

## Complete finite system retained

Use the exact finite arrays

```text
P=t^p*A(s,z), Q=t^q*B(s,z), W=Q^h-lambda*P^k=t^w*G(s,z), z=t^(-1),
A=sum_(i=0)^p A_i(s)z^i, B=sum_(i=0)^q B_i(s)z^i,
G=sum_(j=0)^w G_j(s)z^j, lambda=beta^h/alpha^k.
```

The full same-pair power relation is `B^h-lambda*A^k=z^D*G`, coefficient by
coefficient through degree `d*h*k`, with zero padding. The full Jacobian
system is, for every `n>=0`,

```text
E_n := sum_(i+j=n) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
       = h*kappa*[z^(n-1)]B^(h-1).
```

The full literal membership conditions remain, for every `0<=j<=p` and
`0<=j<=q`,

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                   *u^(2*ell+j)*a_ell(1/u) in C[u],
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                   *u^(2*ell+j)*b_ell(1/u) in C[u],
```

where `P=sum a_ell(s)t^ell` and `Q=sum b_ell(s)t^ell`. These rows apply to
the same coefficients as the power and Jacobian equations. `W`-membership
follows from the ring property. No finite subset of these rows is used as a
full-pair certificate.

Since `d>=6`, `D=p+q-2>=28`; thus the exact second power row `R_2` and second
Jacobian row `E_2` are among the vanishing/finite rows, not boundary
approximations:

```text
R_2:
h*B_0^(h-1)*B_2 + binom(h,2)*B_0^(h-2)*B_1^2
-lambda*(k*A_0^(k-1)*A_2 + binom(k,2)*A_0^(k-2)*A_1^2) = 0,

E_2:
(w-2)*A_0'*G_2-p*A_0*G_2'
+(w-1)*A_1'*G_1-(p-1)*A_1*G_1'
+w*A_2'*G_0-(p-2)*A_2*G_0'
=h*(h-1)*kappa*B_0^(h-2)*B_1.
```

The next membership rows are exactly

```text
s^4*A_2-(p-1)*s^2*A_1+binom(p,2)*A_0 in degree <= 3*p-2,
s^4*B_2-(q-1)*s^2*B_1+binom(q,2)*B_0 in degree <= 3*q-2.
```

These are necessary rows only; the remaining `R_n`, all `E_n`, and all
`H_j` remain in the full system.

## First rows and exact root-fiber consequence

The order-one power row and Jacobian row also give a useful exact
parameterization of the first lower coefficients. Set
`X_1=A_1/A_0` (a rational function in the marked coordinate `s`). Then,
because `D>=28`, `R_1=0` and `E_1` give

```text
B_1/B_0=(k/h)*X_1,
G_1/G_0=(w/p)*X_1+eta/sigma.
```

Thus these are restrictions on the same pair, not independent choices of
`B_1` or `G_1`. In particular, write `v=ord_(s=a)(A_1)`, with `v=+infinity`
if `A_1=0`. Since
`ord_a(A_0)=mh`, `ord_a(B_0)=mk`, and
`ord_a(G_0)=m*L+1`, polynomiality of `B_1,G_1` requires

```text
v >= m*(h-k),
v >= m*(h-L)-1.
```

The second inequality also covers `v>=mh`: it is weaker in that case,
because `L>=1`. Hence the combined root-valuation restriction is
`v >= max(0, m*(h-k), m*(h-L)-1)`. This uses `G_1/G_0` with its forced
nonzero constant term; no cancellation of a negative-order term is possible
against that regular term. The complete first membership rows additionally
require

```text
s^2*A_1-p*A_0 has degree <= 3*p-1,
s^2*B_1-q*B_0 has degree <= 3*q-1.
```

These local and degree constraints do not force `A_1=0`. For example, the
assignment below sets it to zero and satisfies these necessary first rows,
but does not establish higher rows.

The first rows admit a polynomial assignment for every marked `a` and every
surviving `d,h,k`: take

```text
A_1=0, B_1=0, G_1=(eta/sigma)*G_0.
```

The `z^1` power row is then zero. The `E_0` row follows from
`w*A_0'/A_0=p*G_0'/G_0`; the `E_1` row reduces to
`- (eta/sigma)*A_0'*G_0=h*kappa*B_0^(h-1)`, which is exactly the reviewed
ODE constant relation. The top membership rows use

```text
U_P=s^2*A_1-p*A_0=-p*A_0,
U_Q=s^2*B_1-q*B_0=-q*B_0,
U_W=s^2*G_1-w*G_0=((eta/sigma)*s^2-w)*G_0.
```

Their degree bounds `deg(U_P)<=3*p-1`, `deg(U_Q)<=3*q-1`,
`deg(U_W)<=3*w-1` hold because `deg(A_0)=p/2`, `deg(B_0)=q/2`,
`deg(G_0)=w/2`, and `w>=8`. This verifies compatibility through the first
power/Jacobian/membership rows only; it is not a coefficient-array control.

The exact strict-Wronskian consequence narrows the fibre over `s=a` further.
The reviewed factorization gives

```text
Omega=k*A_z*B-h*A*B_z=z^(D-1)*Xi(s,z),
deg_z(Xi)<=epsilon=N-D=1,  N=p+q-1,
Xi(s,0)=-D*alpha*G_0/(beta^(h-1)*r^L)=C*(s-a), C in C*.
```

Write `Xi=Xi_0(s)+Xi_1(s)z`. The reviewed vertical-content criterion says
that any root of the coefficient content is a one-output-zero vertical
fibre and, in this strict case, must satisfy
`ord_a(Xi(s,0))>=2` (equivalently `mult_a(r)*(epsilon+1)>=2*d`). Here
`mult_a(r)=d/2` and `epsilon=1`, so that bound would require `d>=2d`,
which is false. Since `Xi_0(a)=0`, it follows that `Xi_1(a)!=0`. Therefore
`Omega(a,z)=Xi_1(a)z^D` has exact `z`-order `D`.

Since `Xi(a,z)=Xi_1(a)z` is nonzero, `s=a` is not a content root; the reviewed
criterion therefore says neither output vanishes identically on that fibre.
Let `r_A=ord_z A(a,z)` and `r_B=ord_z B(a,z)`. These are finite and positive
because `A_0(a)=B_0(a)=0`. If `k*r_A != h*r_B`, the leading term of the exact
Wronskian at this fibre is

```text
Omega(a,z)=z^(r_A+r_B-1)*((k*r_A-h*r_B)*a_*b_*+O(z)),
```

with `a_*,b_*` nonzero. Thus `r_A+r_B-1=D=p+q-2`, so

```text
(p-r_A)+(q-r_B)=1.
```

Since `P(a,t)=t^p A(a,1/t)` and `Q(a,t)=t^q B(a,1/t)`, their actual degrees
are exactly `p-r_A` and `q-r_B`. These degrees sum to one, so one restriction
is affine and the other is constant. Restricting the exact Jacobian to
`s=a` fixes the transverse derivative of the constant output to `kappa`
divided by the affine slope. This is consistent with the exact Jacobian and
gives no contradiction by itself.

In the resonant case `k*r_A=h*r_B`, coprimality gives
`r_A=h*n`, `r_B=k*n`. The Wronskian order implies
`n*(h+k)<=r_A+r_B<=D=d*(h+k)-2<d*(h+k)`, hence `n<=d-1`; both restricted degrees are then
positive multiples `h*(d-n)` and `k*(d-n)`. The full power row further
couples these restrictions, but I do not eliminate that case.

## Disposition and controls

This is a genuine narrowing of the source-surviving simple-root branch, but
not the requested all-degree obstruction. In the nonresonant fibre case,
the exact system forces a degree-one/degree-zero restriction; in the
resonant case, it forces the stated common exponent and `n<=d-1`. Neither
case has been excluded using all power, Jacobian, and membership rows. I
have no explicit full-array pair with `kappa!=0`.

The reviewed zero-J control `P=X^2+1`, `Q=X^3+(3/2)X` satisfies every
power and membership row for its fixed `d=2,r=s^3(s-1)` profile, but its
Jacobian is zero and that profile is removed by the source-degree filter.
The reviewed arbitrary-jet control has a nonconstant full determinant; it
is not a constant-J pair. I use neither control as evidence for the present
`d>=6` branch or as a substitute for the full arrays.

The first unresolved step is to couple either fibre alternative to every
coefficient of `B^h-lambda*A^k=z^D*G`, every `E_n`, and all `H^P_j,H^Q_j`
in the unchanged marked coordinate. No universal W16 coverage, other-chart
transfer, source admission, or JC2 conclusion follows.

## Provenance

Base commit: `a49fa8585de6c2513b23cbd4e6d954533e34fe73`. Exact hashes of the
reviewed proof inputs and hostile controls are recorded in `freeze.json`.
No shared state, proof graph, lane queue, `PLAN.md`, or parent status was
edited.
