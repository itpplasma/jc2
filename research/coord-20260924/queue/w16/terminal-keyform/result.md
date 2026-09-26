# W16 terminal key-form coefficient checkpoint

24 September 2026. Author proof of an all-degree key-form degree bound and a
restricted exclusion. The full coprime nondividing residual remains open.

## Exact scope and carrier

Work in the selected `q=1,n=3,beta=s` chart inside
`K=C(s,t)=C(u,c)`, with

```text
S=C[s,t],   T=C[u,c],   u=s^(-1),   c=s^3*t+s,
I=S intersect T=C[t,st,s^2*t,c].
```

Assume the reviewed reduction has already been applied: `P,Q in I`,
`J_(s,t)(P,Q)=kappa in C*`,

```text
p=deg_t(P)=d*h,  q=deg_t(Q)=d*k,
gcd(h,k)=1,  h,k>=2,
neither p nor q divides the other,
in_t(P)=alpha*(r*t^d)^h,  in_t(Q)=beta*(r*t^d)^k,
deg_s(r)<=3*d.
```

The algebraic carrier is the original source plane `Spec(S)` together with
the chart carrier `Spec(T)` in their common field; `I` records simultaneous
source and chart polynomiality. The calculation below does not establish
actual normalizer-chart admission. The reviewed chain rule is
`J_(c,u)(P o theta,Q o theta)=u*J_(s,t)(P,Q)`.

## Theorem: first key form has a degree floor

Let

```text
lambda=beta^h/alpha^k,
W=Q^h-lambda*P^k,
L=h*k-h-k=(h-1)*(k-1)-1.
```

Then `W` is a nonzero member of `I`. If `w=deg_t(W)` and
`gamma=[t^w]W`, then

```text
d*L+1 <= w < d*h*k.
```

If equality holds at the lower bound, then its leading source coefficient
satisfies

```text
w*r'(s)*gamma(s)-d*r(s)*gamma'(s)=C*r(s)^(L+1),   C in C*.
```

Consequently the equality case is impossible when `deg_s(r)=d`. This excludes
the named subcase for every allowed `d,h,k`; it does not exclude the rest of
the terminal key-form class.

### Proof

The top terms of `Q^h` and `lambda*P^k` agree, so `deg_t(W)<h*q=k*p`.
If `W=0`, then `Q^h=lambda*P^k`. Unique factorization in `C[s,t]` and
`gcd(h,k)=1` give `P=a*F^h`, `Q=b*F^k` for constants `a,b` and a polynomial
`F`; then `J(P,Q)=0`, contrary to `kappa!=0`. Thus `W!=0`. Since `I` is a
subring, `W in I`.

The exact identity

```text
J(P,W)=h*kappa*Q^(h-1)
```

has `t`-degree `(h-1)*q`. For polynomials of `t`-degrees `p,w`, a Jacobian
has `t`-degree at most `p+w-1`. Therefore

```text
(h-1)*q <= p+w-1,
w >= (h-1)*d*k-d*h+1=d*(h*k-h-k)+1.
```

The integer `L` is positive: coprime `h,k>=2` force
`(h-1)*(k-1)>=2`.

Write `a_p=[t^p]P=alpha*r^h` and `b_q=[t^q]Q=beta*r^k`. If
`w=d*L+1`, then `p+w-1=(h-1)*q`, so the coefficient of that top power in
`J(P,W)=h*kappa*Q^(h-1)` is

```text
w*a_p'*gamma-p*a_p*gamma' = h*kappa*beta^(h-1)*r^(k*(h-1)).
```

Substitute `a_p=alpha*r^h`, divide by the nonzero polynomial
`h*alpha*r^(h-1)` in the fraction field, and use
`k*(h-1)-h+1=(h-1)*(k-1)=L+1`. This gives the displayed differential
equation with `C=kappa*beta^(h-1)/alpha != 0`.

Now suppose `M=deg_s(r)=d` and `N=deg_s(gamma)`. The right side has degree
`d*(L+1)` in `s`. If `N!=d*L+1`, the leading coefficient of the left side
is nonzero and its degree is `d+N-1`; equality of degrees would force
`N=d*L+1`, a contradiction. If `N=d*L+1=w`, the leading coefficient
cancels because `w*d-d*N=0`, so the left side has degree at most
`d+N-2=d*L+d-1`, below the right side. Both cases are impossible.

## What the first relation does not prove

For the lower-bound equality, the differential equation itself has
polynomial solutions in the permitted coefficient range when `r` is
constant. For example, with `r=1`, `w=d*L+1`, and
`gamma=-(C/d)*s`, it holds exactly. The corresponding individual leading
forms `alpha*t^p`, `beta*t^q` lie in `I`, and
`gamma*t^w=-(C/d)*(st)*t^(w-1)` lies in `I`; also
`deg_s(gamma)=1<=3*w`. This is a control only for the top-coefficient
equation and these separate membership bounds. It is not a pair `P,Q`, does
not assert `W=Q^h-lambda*P^k` below its top coefficient, and does not satisfy
or test the remaining Jacobian and intersection equations.

For strict inequality `w>d*L+1`, the coefficient of `t^(p+w-1)` on the
right of `J(P,W)=h*kappa*Q^(h-1)` is zero. Thus

```text
w*a_p'*gamma-p*a_p*gamma'=0,
(a_p^w/gamma^p)'=0.
```

Unique factorization makes `a_p` and `gamma` powers of a common polynomial.
This is a real constraint, but it is compatible with the already reviewed
`deg_s(r)<=3*d` budget and gives no contradiction by itself.

The precise next relation in the lower-bound equality case is visible by
writing `P=sum_i a_i(s)t^i`, `W=sum_l g_l(s)t^l`, and `g_w=gamma`. The
coefficient of `t^(p+w-2)` in the full identity is

```text
(w-1)*a_p'*g_(w-1)-p*a_p*g_(w-1)'
  +w*a_(p-1)'*gamma-(p-1)*a_(p-1)*gamma'
    =h*kappa*[t^(p+w-2)](Q^(h-1)).
```

Here the `g_l` are not free: each is the coefficient of
`Q^h-lambda*P^k`. Excluding the remaining cases requires this and the lower
coefficient relations together with exact `I`-membership. The top equation
does not determine them.

For reference, the full coefficient systems are exact and all-degree. For
any `F=sum_(i=0)^D f_i(s)t^i in S`, membership in `I` is equivalent to
polynomiality in `u` of every coefficient

```text
H_j(u)=sum_(i=j)^D (-1)^(i-j)*binom(i,j)*u^(2*i+j)*f_i(u^(-1)),
0<=j<=D.
```

Equivalently, for every `0<=j<=D` and `n>=1`,

```text
sum_(i=j)^D (-1)^(i-j)*binom(i,j)*[s^(2*i+j+n)]f_i(s)=0.
```

For `F=sum a_i(s)t^i`, `G=sum b_j(s)t^j`, the coefficient of `t^N` in
their full source Jacobian is

```text
sum_(i+j=N+1) (j*a_i'*b_j-i*a_i*b_j') = kappa*[N=0]
```

when `J(F,G)=kappa`. For `J(P,W)=h*kappa*Q^(h-1)`, the corresponding
right side is `h*kappa*[t^N](Q^(h-1))` for every `N>=0`. The unresolved
step is to extract a contradiction from this full system, including the
displayed next coefficient, or exhibit an exact pair. The scalar top
equation and coefficient-level control above do not close it.

## Closest controls and scope guard

- The chart-only pair `A=c`, `B=u^2/2` has `J_(c,u)=u`, but pulls back to
  `B=1/(2*s^2)`, outside `S` and `I`.
- The reviewed polynomial arbitrary-jet family lies in `I` but has
  nonconstant source Jacobian. Its finite jets do not test the exact
  constant-J premise.
- The rational retained-pole model has exact source Jacobian one but a
  source pole, so it also lies outside `S` and `I`.
- No automorphism can satisfy the exact premises: `I` is proper in `S`
  because `s=1/u` is not in `T`. An exact pair in `I` would have
  `C[P,Q] subset I != S`, certifying noninvertibility if such a pair were
  constructed. No such pair is constructed here.

The literal integrality route is already impossible for any nonempty exact
source candidate: `u=1/s` lies in `Frac(S)\S`, and a monic equation over
`C[P,Q] subset S` would make `u` integral over normal `S`. No integrality
claim is used here. The selected actual-normalizer admission remains
independent, and no `q>1` transfer or unrestricted JC2 conclusion follows.

## Evidence status

This packet is `AUTHOR-PROOF`, pending independent review. It uses exact
symbolic coefficient identities only. No bounded search, finite-jet
extrapolation, computation, literature lookup, or graph/PLAN change was
used. The first proven exclusion is the subcase
`w=d*(h*k-h-k)+1` and `deg_s(r)=d`; the other cases remain open.
