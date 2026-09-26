# q=2 subdiagonal two-end eliminant: exact surviving control family

26 September 2026. Conditional on the reviewed chart intersection, this packet
freezes the full coefficient elimination problem at fixed degrees and gives an
unbounded exact control family on every strict subdiagonal stratum
`0<=R<d`, including `R=0`, for its high-end proportionality plus low-end
constant-Jacobian subsystem. Thus that two-end subsystem has no degree-uniform
contradiction on the requested strict subdiagonal range. The full intermediate Jacobian
rows remain unresolved.

## Conditional chart and surviving profiles

Use source variables `X,Y`, chart `X=w^2`, `Y=w^-3(c-w^2)`, and the exact q=2
membership condition. A source polynomial `F=sum c_(a,j)X^aY^j`,
`deg_Y F<=D`, belongs to the reviewed intersection exactly when, for every
`nu>0`,

```text
C_(nu,F)(z)=sum_(2a-j=nu) c_(a,j) z^j
(z+1)^ceil(nu/2) divides C_(nu,F)(z).
```

This is conditional chart coefficient work. It neither admits a chart for an
actual Keller source nor identifies `C(w^2,Y)` with the cover field
`C(w,Y)`.

Retain the source terminal profile

```text
p=dh, s=dk, gcd(h,k)=1, h,k>=2,
lc_Y(P)=alpha*rho(X)^h, lc_Y(Q)=gamma*rho(X)^k,
R=deg(rho), G=gcd(d,R)>=3, 2R<=3d.
```

The reviewed all-row endpoint test has already removed `R>d` and odd `R=d`.
This packet handles the requested strict subdiagonal profiles `R=0` and
`0<R<d`. The separate diagonal `R=d` even case is outside this capsule. Scale
alpha and gamma into the arrays below; both are arbitrary nonzero constants.

## Exact fixed-degree elimination problem

Let

```text
P=sum_(i=0)^p p_i(X)Y^i,   Q=sum_(j=0)^s q_j(X)Y^j,
deg p_i<=A_i, deg q_j<=B_j,
```

where the degree ceilings are the exact ones induced by all positive-weight
membership blocks (equivalently use the block divisibilities above). Fix
`p_p=alpha*rho^h`, `q_s=gamma*rho^k`. For every integer weight `nu`, retain
all block coefficients `c_(nu,j)` with `a=(nu+j)/2` a nonnegative integer,
and impose

```text
sum_(j congruent nu mod 2) c_(nu,j) z^j = 0 mod (z+1)^ceil(nu/2), nu>0.
```

No block is dropped when its leading coefficient is zero. The same arrays must
satisfy, for every `m=0,...,p+s-1`,

```text
J_m(X)=sum_(i+j=m+1) [j p_i'(X)q_j(X)-i p_i(X)q_j'(X)],
J_0(X)=kappa in C*,   J_m(X)=0 for m>=1.
```

These are all source Jacobian coefficients, including the constant row. The
first subdiagonal source row additionally gives, with
`a0=alpha*rho^h`, `b0=gamma*rho^k`, `U=p_(p-1)/a0`,
`V=q_(s-1)/b0`,

```text
d*(k U-h V)' + (rho'/rho)*(k U-h V)=0.
```

For `R>0`, `R<d`, polynomiality forces `kU-hV=0`; for `R=0`, it only forces
that expression to be constant. These are retained as separate strata. This
finite system is the exact elimination target at each `(d,h,k,rho)`; a
degree-independent eliminant would have to eliminate the free block arrays
and the lower `p_i,q_j` while preserving all these equations and nonzero
`kappa`, for every surviving profile.

## Unbounded exact family surviving both ends

Write `rho(X)=sum_(a=0)^R r_a X^a`, with `r_R!=0`. Define a polynomial
`H_d,rho` by summing independent weight blocks. For each `a` with `r_a!=0`,
put `nu_a=2a-d` and add the following block:

```text
if nu_a<=0:  r_a X^a Y^d;
if nu_a>0:   r_a * sum_j [z^j] ( z^(d-2M_a) (z^2-1)^M_a )
                         X^((nu_a+j)/2) Y^j,
             M_a=ceil(nu_a/2), sum over powers j of that polynomial.
```

For the second case `d-2M_a>=0`; it equals `2(d-a)` when
`nu_a` is even, and `2(d-a)-1` when odd. Thus all exponents `j` lie between
0 and `d`, have parity `d`, and the top term is exactly `r_a X^aY^d`.
The corresponding weight polynomial is divisible by
`(z+1)^M_a`; blocks for distinct `a` have distinct weights. Hence
`H_d,rho` has exact q=2 membership, degree `d`, and leading coefficient
`rho(X)`. For `R=0`, this formula is the single block `rho*Y^d`.

For `0<=R<d` and any fixed `kappa!=0`, let

```text
B(X,Y)=X^2Y^2-X,
P=alpha*H_d,rho^h - kappa*B,
Q=gamma*H_d,rho^k + Y.
```

Both `B` and `Y` are exact chart members, so `P,Q` satisfy every membership
row. Since `H` has only powers of `Y` with parity `d`, its powers have parity
`dh` and `dk`; therefore the prescribed leading coefficients hold and the
first subdiagonal coefficients are exactly zero. In particular all top-end
proportionality equations, including the `R>0` relation
`B_(s-1)=0` proportional to `A_(p-1)=0`, hold. The constants `alpha,gamma`
are arbitrary nonzero leading factors.

At the other end, since `R<d`, no block of `H` contains `Y^0`; hence
`H(X,0)=0`. Therefore `P_0=kappa*X`, `P_1=0`, and `Q_1=1`. The exact
constant row is

```text
J_0=P_0' Q_1-P_1 Q_0'=kappa.
```

Thus, for unbounded families of allowed `d,h,k,R` with `0<=R<d`, and
arbitrary `rho` of degree `R` (including constant `rho` at `R=0`), the
all-row membership predicates, the prescribed top forms, the high-end
first-subdiagonal proportionality, and the nonzero constant Jacobian row are
simultaneously compatible. This is a precise
counterfamily to a degree-independent eliminant using only these two ends.

The full Jacobian is explicitly

```text
J(P,Q) = alpha*h*H^(h-1)*H_X
         - kappa*gamma*k*H^(k-1)*Jac(B,H) - kappa*(2XY^2-1),
```

where `Jac(F,G)=F_XG_Y-F_YG_X`. It is generally not constant. For example,
exact CAS on `(d,R,h,k)=(6,3,2,3)`, `rho=X^3`, `alpha=gamma=kappa=1` gives
a nonzero `Y^2` coefficient. This family therefore survives the proposed
two-end elimination but does not solve the all-row system or produce a
Keller pair.

## Cross-check and first remaining step

The construction does not use the completed B2 graded recurrence as an
obstruction. Its role is only a coordinate cross-check: under
`x=Y, v=1-XY^2, w=X^2Y^2-X`, both `B=w` and `Y=x` are members of the reviewed
intersection, and `Jac(P,Q)` is the same source bracket used in the
recurrence. No global support inference is made from B2 grading.

The exact next eliminant must include the interior rows `J_m=0` for all
`1<=m<=p+s-1` on the same coefficient arrays. The family above shows why
the top proportionality plus `J_0=kappa` is insufficient across `0<=R<d`;
it does not show that an eliminant containing every interior row is impossible.
For example, `d=6n`, `R=3n`, `h=2`, `k=3`, and any `rho` of degree `3n`
give an unbounded nonconstant family with `gcd(d,R)=3n>=3`; the constant
case is also covered by `R=0` and `d=3n`. The unresolved question is whether
the full family of degree-dependent systems admits a uniform algebraic
certificate, or a nontrivial compatible solution, under only the current
chart and terminal-profile hypotheses. The even-diagonal `R=d` case is outside
this capsule.

## Status and nonclaims

This is conditional chart-coefficient work. There is no source admission,
source realization, W16 promotion, or JC2 transfer. No queue, PLAN, proof
graph, or status file is changed. Independent Luna review is pending.
