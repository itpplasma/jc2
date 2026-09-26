# W16 delta-one loss comparison: exact Xi identity and first gap

25 September 2026. Scoped result in the selected `q_chart=1,n=3,beta=s`
carrier. The complete power identity gives an exact polynomial identity for
the Wronskian quotient `Xi`; coupling it to the Jacobian rewrites the existing
delta-one rows but yields no additional separator. This does not solve or
exclude a full pair.

## Scope and notation

Assume `I=C[t,st,s^2*t,c] subset C[s,t]`, `c=s^3*t+s`, and one unchanged
`P,Q in I` with `J_(s,t)(P,Q)=kappa in C*`, the reviewed leading forms
`in_t(P)=alpha*(r*t^d)^h`, `in_t(Q)=beta*(r*t^d)^k`, and
`p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`. Put

```text
L=hk-h-k, w=d*L+2, D=dhk-w=d(h+k)-2,
N=p+q-1=d(h+k)-1, delta=1, D+delta=N.
```

Use the exact finite expansions `P=t^p A(s,z)`, `Q=t^q B(s,z)`,
`W=Q^h-lambda*P^k=t^w G(s,z)`, with `z=t^(-1)` and
`lambda=beta^h/alpha^k`. Then

```text
B^h-lambda*A^k = z^D*G,                                      (R)
Omega=k*A_z*B-h*A*B_z = z^(D-1)*Xi,
E=A_s*(q*B-z*B_z)-(p*A-z*A_z)*B_s = kappa*z^N,
F=A_s*(w*G-z*G_z)-(p*A-z*A_z)*G_s
  = h*kappa*z*B^(h-1).
```

All coefficients of (R), `E`, `F`, and both source polynomials' exact
membership rows remain part of the same-pair system.

## Controls falsify the short routes

For every `h>=2,m>=1`, the reviewed family with `k=mh+1`, `X=s^3*t^2`,
`P0=X^h+1`, and
`Q0=sum_(i=0)^m binom(k/h,i)*X^(k-hi)` has `d=2`, `r=s^3`, `delta=1`, and
`D=2(h+k)-2`. Its exact `Q0^h-P0^k` identity and every literal membership
row hold, while its Jacobian is zero. It therefore carries the cancellation
and Wronskian shape, including a zero of `Xi(s,0)` at the root of `r`, without
contradiction. It does not satisfy `kappa!=0` or the nonzero forcing in `F`;
it falsifies only arguments using (R), membership, or Xi zeros without that
forcing.

The separate reviewed arbitrary-jet family in the same carrier lies in `I`
and matches every fixed boundary-`u` jet, while its full determinant is
`1-(m+1)*(v/a0)^m`, nonconstant. It is not a strict-power pair and cannot be
substituted into (R) or used to falsify an all-row Xi condition. It rules out
recovering the exact determinant from bounded boundary jets or all-target
moments alone.

## Exact elimination identity for Xi

Differentiate (R) in `z`, multiply by `A`, and substitute the definition of
`Omega`. The resulting polynomial identity is

```text
B^(h-1)*Xi = k*z*A_z*G - A*(D*G+z*G_z).                     (Xi-R)
```

No division by `A`, `B`, or a leading coefficient is needed. In particular,
for `Xi=xi0+xi1*z`, its first two coefficient rows are

```text
B0^(h-1)*xi0 = -D*A0*G0,
B0^(h-1)*xi1 +(h-1)*B0^(h-2)*B1*xi0
    = (k-D)*A1*G0-(D+1)*A0*G1.                               (Xi-0,1)
```

Here `A_i,B_i,G_i` are coefficients at `z^i`. The second row links the
linear coefficient of `Xi` to the first top corrections; the independent
upper-end formula is
`xi1=h*a_p*b_(q-1)-k*a_(p-1)*b_q`, with `a_i,b_j` the ordinary `t`
coefficients. These are exact coefficient consequences of (R), not a
contradiction. The reviewed strict Wronskian result also gives
`deg_z(Xi)<=N-D=1` and, under the nonzero-J top relation,
`xi0=-D*alpha*c0/beta^(h-1)*S`, where `G0=c0*r^L*S` and `deg(S)<=6`.
That endpoint is the already reviewed forced-ODE data.

Combining (Xi-R) with the delayed Jacobian row `F`, direct expansion and
`kp-D=w` give the exact compatibility:

```text
A_s*B^(h-1)*Xi +(p*A-z*A_z)*(k*G*A_s-A*G_s)
    = A*F = h*kappa*z*A*B^(h-1).                             (Xi-J)
```

The left side simplifies identically to `A*F` using (Xi-R), so (Xi-J) is a
polynomial rewriting of the existing `F` row, without specialization or
division. Its constant coefficient is the reviewed order-zero Jacobian
relation; its coefficient of `z` gives the reviewed inhomogeneous delta-one
ODE; its remaining coefficients encode the remaining `F` rows. Thus (Xi-J)
is a compact encoding, but it adds no equation beyond (R) and the complete
Jacobian identity.
Likewise, (Xi-R) is the derivative of (R), not an independent all-degree
separator. The relation `D+delta=N` and the linearity of `Xi` are the only
degree comparison obtained here.

## First unresolved bridge

The controls leave the exact nonzero-`kappa` system untouched. The first
missing step is to use the complete lower coefficients of (R), every
nonzero-forcing Jacobian row, and every membership row for this same pair to
force an incompatibility between the ODE-controlled top corrections
`A1,G1` and the opposite-end coefficient `xi1`, or else construct a full
pair. The exact identities above expose that coupling but do not show the
required incompatibility. No finite-prefix, `Xi(s,0)=0`, or ODE-only
argument closes it.

No selected-chart admission, `q_chart>1` transfer, source-wide coverage,
literal `C[P,Q]` integrality, or JC2 conclusion is claimed. No parent graph,
queue, or shared state is promoted.
