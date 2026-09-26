# Resonant off-line recurrence as a finite polynomial equation

**Disposition: exact reformulation and scoped no-go for a pole argument.** The
transverse equations have a compact generating-function form, but the formal
recurrence does not by itself force a pole or a coefficient incompatibility.
Polynomial termination is an additional finite endpoint condition on the same
pair. I derive those endpoint equations below; I do not prove they are
inconsistent in the unresolved resonant branch.

## Fixed profile and constants

Keep the reviewed selected carrier `q_chart=1,n=3,beta=s`,
`I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, and one unchanged `P,Q in I` with
`J_(s,t)(P,Q)=kappa!=0`. Retain

```text
d=2m>=6, p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
L=h*k-h-k>=1, w=d*L+2, D=p+q-2,
lambda=beta^h/alpha^k,
A_0=alpha*(s-a)^(m*h), B_0=beta*(s-a)^(m*k),
G_0=c0*(s-a)^(m*L+1), c0!=0.
```

Here `A,B,G` are the finite `z=1/t` arrays of the base full-array result;
`eta,sigma` are the nonzero constants in its ODE
`2*sigma*(s-a)*Z'+sigma*Z=eta`. Do not identify marked `s` with the local
normal coordinate `x=s-a` inside any membership row.

## Transverse generating functions and exact coefficient equations

For the actual polynomial pair define its finite Taylor polynomials

```text
P(x,t)=P(a+x,t)=sum_(i=0)^M_P P_i(t)*x^i,
Q(x,t)=Q(a+x,t)=sum_(i=0)^M_Q Q_i(t)*x^i,
W(x,t)=Q(x,t)^h-lambda*P(x,t)^k=sum_(i=0)^M_W W_i(t)*x^i,
```

where `M_P=deg_s(P)`, `M_Q=deg_s(Q)`, and the actual endpoint is
`M_W=deg_x(W)<=max(h*M_Q,k*M_P)`. Coefficients beyond these actual degrees
are zero. The exact generating-function equations are

```text
W(x,t)=Q(x,t)^h-lambda*P(x,t)^k,   deg_t(W_i)<=w for every i,
P_x*Q_t-P_t*Q_x=kappa.
```

Equating `x^n` in the Jacobian equation gives, for every `n>=0`,

```text
(n+1)*(P_(n+1)*Q_0' - P_0'*Q_(n+1))
 + sum_(i=1)^n (i*P_i*Q_(n-i)' -(n+1-i)*P_i'*Q_(n+1-i))
 = kappa*[n=0].                                           (T_n)
```

The power equation at the same order is the exact convolution

```text
W_n = sum_(i_1+...+i_h=n) Q_(i_1)...Q_(i_h)
      - lambda*sum_(j_1+...+j_k=n) P_(j_1)...P_(j_k),
[t^ell]W_n=0 for every ell>w.                              (S_n)
```

At the true polynomial endpoint these are not infinite formal-series claims:
`P_i=0` for `i>M_P`, `Q_i=0` for `i>M_Q`, and `W_i=0` for `i>M_W`.
Consequently `(T_n)` at and beyond `max(M_P,M_Q)` contains the terminal
relations obtained by setting the next Taylor coefficients to zero; the
remaining cross terms must cancel through degree `M_P+M_Q-1`, and all rows
beyond that vanish. In `(S_n)`, the coefficient at `n=M_W` is the actual
terminal coefficient, while rows `M_W<n<=max(h*M_Q,k*M_P)` require the
complete power convolutions to cancel; rows beyond that vanish. The numerical
endpoints are pair-dependent; no uniform bound on them has been derived here.
These are the actual termination conditions a formal recurrence must meet.

Equivalently, the finite `z` arrays retain the known uniform endpoints in
`t`: `deg_z A=p`, `deg_z B=q`, `deg_z G=w`, with zero padding. Their complete
power rows are

```text
R_n: [z^n](B^h-lambda*A^k) = [z^(n-D)]G, 0<=n<=d*h*k,
```

where the right side is zero for `n<D`; all coefficients above `d*h*k` are
zero by the displayed array degrees. The exact bracket/Jacobian rows are

```text
E_n: sum_(i+j=n) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
     = h*kappa*[z^(n-1)]B^(h-1), 0<=n<=p+w-1=(h-1)*q+1.
```

Both sides vanish beyond that endpoint. In particular, the first
subleading-`z` coefficients of the same arrays are tied to the constants by
`B_1/B_0=(k/h)*(A_1/A_0)` and
`G_1/G_0=(w/p)*(A_1/A_0)+eta/sigma` wherever written as rational functions
(here the subscript `1` is the `z` index, not the normal Taylor index in
`T_n`); these identities are consequences of `R_1,E_1`, not permission to
replace polynomial rows with rational-function membership.

## Support and literal membership endpoints

Because `[t^w]W=G_0(s)=c0*(s-a)^(mL+1)`, the finite normal coefficients obey

```text
[t^w]W_i=0  (0<=i<=mL),   [t^w]W_(mL+1)=c0!=0.
```

Thus for the minimal `d=6,h=2,k=3` profile (`w=8,mL+1=4`) the exact rows
include `[x^2*t^8]W=[x^3*t^8]W=0` and `[x^4*t^8]W=c0`; the first off-line
prefix is compatible with the first two but says nothing about the later
endpoint. This rules out neither termination nor compatibility.

The full literal membership system remains in the marked coordinate. If
`P=sum_(ell=0)^p a_ell(s)t^ell` and
`Q=sum_(ell=0)^q b_ell(s)t^ell`, then for `0<=j<=p` and `0<=j<=q`,
respectively, it is exactly

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                   *u^(2*ell+j)*a_ell(1/u) in C[u],
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                   *u^(2*ell+j)*b_ell(1/u) in C[u].
```

These conditions must hold for the coefficients of the same finite `P,Q` in
`T_n`, `S_n`, and at the actual endpoints. No shifted-coordinate surrogate
for `H_j` is used.

## What the recurrence does and does not prove

The formulas above are polynomial identities and have no division by
`P_0'`, `Q_0'`, or any other polynomial. A proposed scalar recurrence that
divides by one of these factors can introduce poles at their zeros; a formal
series solution after that division does not show that all its coefficients
terminate, satisfy every `S_n` support equation, or obey every `H_j`. Conversely,
the mere presence of such a denominator is not a contradiction: cancellations
in coupled polynomial equations have not been excluded.

The reviewed `d=6,h=2,k=3` exact prefix is an explicit check against claiming
an early incompatibility: its chosen same-pair extension satisfies the line
power relation, `T_0,T_1`, the first bracket relation, literal `I` membership,
and the initial top-support rows, then fails at `[t^33](Q^2-P^3)` and a later
Jacobian coefficient. Those failures are specific to that extension and do
not imply all extensions fail. The transverse recurrence therefore yields a
finite exact formulation and the top-support block above, but no uniform
pole/coefficient contradiction and no compatible full array. The resonant
case `k*r_A=h*r_B`, `r_A=h*n`, `r_B=k*n`, `1<=n<=d-1` remains open.

## Scope

This is scoped to the conditional selected simple-root `q_chart=1` profile.
It proves no source/chart admission, universal W16 coverage, or JC2 conclusion.
The next unresolved step is an elimination or construction satisfying every
`R_n`, `E_n`, literal `H_j`, transverse support row, and actual finite endpoint
for one unchanged pair with `kappa!=0`.

Inputs: `research/jobs/W16/delta-one-survivor-lifts/simple-root/result.md`,
`research/jobs/W16/delta-one-survivor-lifts/simple-root/children/offline-next-20260925/result.md`,
and `research/jobs/W16/delta-one-survivor-lifts/simple-root/resonant-offline-compat-20260925/result.md`.
