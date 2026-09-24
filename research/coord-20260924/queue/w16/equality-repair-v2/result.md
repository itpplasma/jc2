# W16 lower-degree equality residual: degree audit v2

24 September 2026. Additive repair of the equality-residual degree audit.
This packet preserves the original conditional scope and lower-coefficient
suffix. It does not edit or replace the prior result or review.

## Claim and scope

Work in the selected `q=1,n=3,beta(s)=s` chart with

```text
S=C[s,t], T=C[u,c], u=s^(-1), c=s^3*t+s,
I=S intersect T=C[t,st,s^2*t,c].
```

Assume `P,Q in I`, `J_(s,t)(P,Q)=kappa in C*`,
`p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`, neither degree divides the other,
and

```text
in_t(P)=alpha*(r*t^d)^h, in_t(Q)=beta*(r*t^d)^k,
deg_s(r)<=3d.
```

Set `lambda=beta^h/alpha^k`, `W=Q^h-lambda*P^k`,
`L=hk-h-k=(h-1)(k-1)-1`, and `w=deg_t(W)`. The case under study is
`w=dL+1` and `M=deg_s(r)` with `0<M<d`. All conclusions below are
conditional on this chart algebra. They give no actual normalizer admission,
`q>1` transfer, literal integrality, or unrestricted JC2 conclusion.
Coprimality and `h,k>=2` give `L>=1`.

## Degree audit of the top ODE

Write `a_p=[t^p]P=alpha*r^h` and `gamma=[t^w]W`. The coefficient of
`t^(p+w-1)` in `J(P,W)=h*kappa*Q^(h-1)` is

```text
w*a_p'*gamma-p*a_p*gamma'
  = h*kappa*beta^(h-1)*r^(k*(h-1)).
```

Substituting `a_p=alpha*r^h` and dividing by `h*alpha*r^(h-1)` gives

```text
w*r'*gamma-d*r*gamma' = C*r^(L+1),
C=kappa*beta^(h-1)/alpha != 0.                 (1)
```

Let `N=deg_s(gamma)`. The right side of (1) has degree `M(L+1)` because
`M=deg_s(r)`. The coefficient of degree `M+N-1` on the left is the product
of the leading coefficients times `w*M-d*N`.

If it is nonzero, equality of degrees gives

```text
M+N-1=M*(L+1), hence N=M*L+1.                 (2)
```

If it were zero, then `N=w*M/d=M*L+M/d`, which is not an integer for
`0<M<d`. Thus cancellation is impossible and (2) is forced. The alternative
`N=dL+d-M` in the Luna Low review comes from assigning the right side degree
`d(L+1)`; that is not its degree when `deg_s(r)=M`. The frozen ODE contains
`r^(L+1)`, not a polynomial of degree `d(L+1)` by assumption.

## Root orders and resulting shape

Let `s_i` be a root of `r` of multiplicity `m_i`; then `1<=m_i<=M<d`.
If `n_i=ord_(s_i)(gamma)`, the leading local term of the left side of (1)
has coefficient proportional to `w*m_i-d*n_i`. Cancellation would require
`n_i=m_i*L+m_i/d`, impossible because `0<m_i<d`. Comparing vanishing
orders in (1) therefore gives

```text
n_i=m_i*L+1.
```

If `v` is the number of distinct roots of `r`, these zeros contribute at
least `sum_i(m_i*L+1)=M*L+v` to `deg_s(gamma)`. Together with (2), this
forces `v<=1`; since `M>0`, `r` has a root, so `v=1`. Consequently there are
`a,b in C*` and `s0 in C` such that

```text
r=a*(s-s0)^M,
gamma=b*(s-s0)^(M*L+1),
b=C*a^L/(M-d).                                  (3)
```

The constant follows by substituting (3) into (1): the scalar on the left
is `a*b*(w*M-d*(M*L+1))=a*b*(M-d)`.

Thus the one-root characterization in the original result is supported by the
exact ODE. The reviewed alternative degree would not give a sharper residual;
it is an arithmetic error in that review.

## Exact next Jacobian coefficient

Write `a_(p-1)=[t^(p-1)]P`, `b_(q-1)=[t^(q-1)]Q`, and
`g_(w-1)=[t^(w-1)]W`. The coefficient of `t^(p+w-2)` in the full identity
`J(P,W)=h*kappa*Q^(h-1)` is

```text
(w-1)*a_p'*g_(w-1) - p*a_p*g_(w-1)'
  + w*a_(p-1)'*gamma - (p-1)*a_(p-1)*gamma'
    = h*kappa*(h-1)*b_q^(h-2)*b_(q-1).        (4)
```

The symmetric coefficient of `t^(q+w-2)` in
`J(Q,W)=lambda*k*kappa*P^(k-1)` is

```text
(w-1)*b_q'*g_(w-1) - q*b_q*g_(w-1)'
  + w*b_(q-1)'*gamma - (q-1)*b_(q-1)*gamma'
    = lambda*k*kappa*(k-1)*a_p^(k-2)*a_(p-1). (5)
```

At `s=s0`, the left side vanishes: `a_p=alpha*r^h` has order `hM>=2`,
and `gamma` has order `ML+1>=2`. Since `b_q=beta*r^k` also vanishes there,
(4) forces `b_(q-1)(s0)=0` if `h=2`. The left side of (5) also vanishes
at `s0`; it forces `a_(p-1)(s0)=0` if `k=2`. Coprimality means at most one
of these two degree-two branches occurs. For `h,k>=3`, the right sides of
these evaluated equations vanish automatically; this evaluation supplies no
condition.

These are necessary conditions, not a contradiction. The full identities
away from `s0`, and the lower Jacobian coefficients, remain open.

## What exact `I`-membership adds

For `F=sum_(i=0)^D f_i(s)t^i` in `I`, substitution
`t=u^3*c-u^2` gives the exact coefficient of `c^(D-1)`:

```text
H_(D-1)(u)=u^(3D-3)*f_(D-1)(u^(-1))
             -D*u^(3D-1)*f_D(u^(-1)) in C[u].
```

When `deg_s(f_D)<3D-1`, the second term has only positive powers of `u`,
so it cannot cancel negative powers from the first. Hence
`deg_s(f_(D-1))<=3D-3`. In the present case,

```text
deg_s(a_p)=hM<p, deg_s(b_q)=kM<q, deg_s(gamma)=ML+1<w,
```

so the exact first membership equations yield

```text
deg_s(a_(p-1))<=3p-3,
deg_s(b_(q-1))<=3q-3,
deg_s(g_(w-1))<=3w-3.                         (5)
```

The forced vanishing in either degree-two branch is compatible with these
upper degree bounds. At the top-coefficient level, `r=a*(s-s0)^M` and
`gamma=b*(s-s0)^(ML+1)` satisfy (1); their coefficient degrees are below
`p,q,w`, respectively, so the separate top terms lie in `I`. This is not a
full `P,Q` pair and does not satisfy the unlisted coefficient equations by
assertion. The other `H_j` membership equations have not been eliminated.

## Frontier

- **Established:** the exact noncancellation degree `N=ML+1`; the local root
  orders; the one-root form (3); the evaluated next-coefficient conditions;
  and the first exact membership bounds (5).
- **First gap:** reconcile all lower Jacobian coefficients and all lower
  `H_j` equations, including the one-root residual. The first evaluated
  equation adds one vanishing condition in a degree-two branch but does not
  conflict with the first membership bounds. For `h,k>=3`, that evaluation
  adds no condition; a later coefficient or an all-degree argument is needed.
- **Control:** (1) has the polynomial solution (3) for every `0<M<d`, and
  the individual leading terms meet their separate `I`-membership bounds.
  This shows why the top ODE and first membership equations alone stall; it
  is not an exact source pair.
- **Nonclaims:** no exact pair, contradiction, actual normalizer admission,
  `q>1` transfer, literal integrality, or unrestricted JC2 result is proved.
- **Review status:** author repair. The cited Luna Low review contains the
  degree error documented above and should be corrected by an independent
  reviewer before this characterization is promoted.
