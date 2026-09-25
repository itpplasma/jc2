# Literature adapter: the (2,3) source profile is already covered

## Source theorem and notation

Moskowicz, *A variation on Magnus' theorem and its generalizations*,
arXiv:1810.08202v2 (24 October 2018), Theorem 2.7, works over a
characteristic-zero field `k` for an endomorphism
`f:k[x,y]->k[x,y]` with invertible Jacobian. Write

```text
p=a_n(x)*y^n+... ,  q=c_r(x)*y^r+...,
A=gcd(n,deg_x(a_n)),  C=gcd(r,deg_x(c_r)).
```

The theorem states: if at least one of `A,C` belongs to
`{1,4} union P`, where `P` is the set of primes, then `f` is an
automorphism. Theorem 2.7 does not require the two extra hypotheses of
Moskowicz's preceding Theorem 2.4.

Primary source: [arXiv:1810.08202v2, HTML, Section 2, Theorem 2.7](https://arxiv.org/html/1810.08202v2).

## Adapter to the frozen source profile

Set `k=C`, `x=s`, `y=t`, `p=P`, and `q=Q`. For exact
`(deg_t(P),deg_t(Q))=(2,3)`, the leading coefficients are `a_2(s)=a(s)`
and `c_3(s)=d(s)`. Hence

```text
A=gcd(2,deg_s(a)) in {1,2}.
```

This includes constant `a`, since `gcd(2,0)=2`. Both possibilities are
allowed by Theorem 2.7: `1` is listed and `2` is prime. Its hypothesis is
therefore met using `A` alone; no condition on `C`, on the common factor
`r`, or on the chart is needed. The source identity
`Jac_(s,t)(P,Q)=kappa in C*` is exactly the theorem's invertible-Jacobian
hypothesis.

## Scope and consequence

Every source pair with exact `t`-degree profile `(2,3)` and nonzero constant
source Jacobian is already an automorphism of `C[s,t]`. This applies to the
fixed `q=1,n=3,beta=s+lambda*s^2` carrier, with or without its full
`S intersect T` membership restrictions. Thus the proposed constant- and
nonconstant-`r` coefficient obstructions are redundant for closing this
degree profile; they need no further review or promotion for that purpose.
The nonconstant candidate and its separate constant-row correction patch
remain historical scratch in this capsule.

This adapter establishes no chart admission statement and no conclusion for
other degree profiles. Its profile-specific automorphy consequence is not a
proof of W16 or the two-dimensional Jacobian conjecture.
