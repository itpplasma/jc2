# G>=3 source slice: reduced derivative cofactors do not add a fibre obstruction

**Disposition: scoped exact no-go for this cofactor route.** Conditional on an
actually admitted `q_chart=1` pair having the literal q=1 terminal source
profile, the Moskowicz filter leaves `G=gcd(d,deg_s(rho))>=3`. On that residual
slice the minimal-degree Bezout cofactors are still explicit, with poles
supported on zeros of `rho`. Clearing denominators still specializes to `0=0`
at each such root. Neither the G filter nor the full membership-row statements
supply the missing specialization relation. This does not settle the full
same-pair system.

## Exact scope and source gate

Use the same source frame `(s,t)` for the literal pair and its admitted chart.
Assume an actual source pair `P,Q in C[s,t]` with `J_(s,t)(P,Q)=kappa in
C*`, and, conditionally, its selected reciprocal-chart pullbacks both lie in
`I=C[t,st,s^2*t,c]`, `c=s^3*t+s`. The source terminal profile is

```text
p=deg_t(P)=d*h, q=deg_t(Q)=d*k, d>=1, h,k>=2, gcd(h,k)=1,
[t^p]P=alpha*rho(s)^h, [t^q]Q=beta*rho(s)^k,
alpha,beta in C*, rho in C[s] nonzero.
```

Write `R=deg_s(rho)` and `G=gcd(d,R)`, with `gcd(d,0)=d`. The reviewed
Moskowicz result removes `G=1,2` in the nonconstant case; the constant case
is separately covered for `d=1,2`. Thus this source calculation is restricted
to residual profiles `G>=3` (and, for constant `rho`, `d>=3`). This is a
conditional source slice: the selected chart reduction does not establish
that every W16 source enters this chart or has this terminal source profile.
No q_chart>1 transfer is used.

## Minimal Bezout pair and its denominator support

Put `F=P_t`, `K=Q_t`. Since

```text
(-Q_s/kappa)*F + (P_s/kappa)*K = 1,
```
`gcd(F,K)=1` in `C(s)[t]`. Divide in that field:

```text
Q_s=H*K+R_Q,   deg_t(R_Q)<q-1,   H=H_1*t+H_0,
u
H_1=rho'/(d*rho),
H_0=(b_1'-(q-1)*b_1*H_1)/(q*beta*rho^k),
```
where `Q=sum_(j=0)^q b_j(s)t^(q-j)` and `b_0=beta*rho^k`.
(The displayed `H_0` formula includes the `H_1` term as written.) The unique
reduced pair is

```text
u=-R_Q/kappa,   v=(P_s-H*P_t)/kappa,
u*P_t+v*Q_t=1,
deg_t(u)<q-1,   deg_t(v)<p-1.
```
The top `t^p` terms cancel in `P_s-H*P_t`, since
`(alpha*rho^h)'/(alpha*rho^h)=h*rho'/rho=p*rho'/(d*rho)=H_1`.
If `v` had degree `p-1`, its product with `Q_t` would have degree
`p+q-2`, too high to cancel against `u*P_t`; hence the strict reduced bound.
The pair differs from the polynomial cofactors only by the derivative syzygy:

```text
u=-Q_s/kappa+(H/kappa)*Q_t,
v= P_s/kappa-(H/kappa)*P_t.
```

The divisions displayed in `H_0` and the remainder use powers of
`beta*rho^k`; consequently a common denominator for `u,v` has zero support
contained in `{rho=0}`. This remains true when `G>=3`: `G` is a gcd of the
integer `d` and the degree `R`, and supplies no lower bound on the order of a
particular zero of `rho`, nor a condition on the lower coefficients `b_j` at
that zero.

## Why denominator clearing still stops

For any common denominator `delta(s)` of the reduced pair, clearing gives

```text
delta*u*P_t+delta*v*Q_t=delta.
```
At `s=s0` with `rho(s0)=delta(s0)=0`, both leading coefficients
`[t^p]P(s0,t)` and `[t^q]Q(s0,t)` vanish. The cleared identity is `0=0`.
Meanwhile the original source Jacobian still specializes to

```text
P_s(s0,t)*Q_t(s0,t)-P_t(s0,t)*Q_s(s0,t)=kappa,
```
so the specialized derivatives are coprime. Their fibrewise reduced Bezout
pair uses the smaller specialized degrees and need not be the specialization
of `(u,v)`. Thus no pole contradiction follows, even on the `G>=3` residual.

The cross-derivative identities obtained by differentiating `J=kappa`,

```text
P_ss*Q_t+P_s*Q_st-P_st*Q_s-P_t*Q_ss=0,
P_st*Q_t+P_s*Q_tt-P_tt*Q_s-P_t*Q_st=0,
```
are consequences of the same constant-J relation; using the reduced cofactors
reproduces them through the displayed syzygy and adds no row.

Every actual chart membership condition remains in force. For each
`X=t^M sum_(m=0)^M x_m(s)z^m` among `P,Q,W`, membership `X in I` requires,
for all `0<=r0<=M` and every integer `ell>=1`,

```text
sum_(m=0)^r0 (-1)^(r0-m)*binom(M-m,r0-m)
    *[s^(3*M-r0-2*m+ell)] x_m(s)=0.
```
These rows constrain the original arrays. They do not state `u,v in I`,
do not cancel the `rho` denominators, and do not provide values of the lower
source coefficients at a selected root `s0`. The polynomial cofactors
`-Q_s,P_s` themselves are not membership requirements. The full common-power
convolution, every coefficient of `J=kappa`, both cross-Jacobian identities
with `W`, and all the displayed membership rows remain coupled; this result
does not replace or truncate them.

## First missing bridge

To turn this into a contradiction one needs a new consequence of that complete
same-pair system which controls the specialization of the reduced cofactors
(or their pole orders) at a root of `rho`, while respecting the lower-degree
fibre Bezout pair. The Moskowicz condition `G>=3` is a source-degree filter,
not such a local coefficient relation. No cross-tail divisibility or
impossible vertical pole is obtained here.

No full profile is constructed or excluded, no source admission is proved,
and no q_chart>1 transfer, target integrality, W16, or JC2 conclusion follows.
