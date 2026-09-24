# W16 positive-M equality: first-loss and full-Jacobian exclusion

24 September 2026. Conditional coefficient theorem in the selected
`q_chart=1, n=3, beta(s)=s` chart. The proof closes the positive-M equality
slice at the algebraic key-form level. It does not establish that an actual
normalizer chart is admitted.

## Claim and scope

Work in `S=C[s,t]`, `T=C[u,c]` with `u=s^(-1)`, `c=s^3*t+s`, and
`I=S intersect T`. Assume the frozen W16 coefficient hypotheses:

```text
P,Q in I,  J_(s,t)(P,Q)=kappa in C*,
p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
in_t(P)=alpha*(r*t^d)^h, in_t(Q)=beta*(r*t^d)^k,
lambda=beta^h/alpha^k, L=hk-h-k,
W=Q^h-lambda*P^k, deg_t(W)=w=d*L+1,
0<M=deg_s(r)<d.
```

Set `x=s-s0`. The independently reviewed positive-M equality lemma gives
`r=a*x^M`, `gamma=[t^w]W=b*x^(ML+1)`, and

```text
b = (kappa*beta^(h-1)/alpha)*a^L/(M-d),   a,b != 0.
```
All statements here are conditional on that lemma and the exact source
hypotheses above. In particular this is the positive-M equality branch only.
It proves no chart admission, transfer to `q_chart>1`, literal
`C[P,Q]`-integrality, or unrestricted JC2 conclusion.

## Coefficient-complete system

Write `z=t^(-1)` and

```text
P=t^p*A(z), Q=t^q*B(z), W=t^w*G(z),
A=sum_(i=0)^p a_i(s)z^i, B=sum_(i=0)^q b_i(s)z^i,
G=sum_(j=0)^w g_j(s)z^j,
a_0=alpha*r^h, b_0=beta*r^k, g_0=gamma.
```
Let `N=p+q-1=d(h+k)-1`. Then
`qh=pk=N+w=d*h*k`, and the defining relation is exactly

```text
B(z)^h-lambda*A(z)^k = z^N*G(z).
```
For `D0=d*h*k=N+w` and every `0<=n<=D0`, its full convolution system is

```text
sum_(i_1+...+i_h=n, 0<=i_l<=q) product_l b_(i_l)
 -lambda*sum_(j_1+...+j_k=n, 0<=j_l<=p) product_l a_(j_l)
 = 0                         (n<N),
 = g_(n-N)                   (N<=n<=D0).
```
Thus `g_0` is the first loss and `g_1,...,g_w` are every deeper loss
coefficient; no tail coefficient is dropped. The reviewed common-power prefix
says that in `C(s)[[z]]/(z^N)` there is a unique unit `R=1+O(z)` with
`A=a_0 R^h`, `B=b_0 R^k`.

The full Jacobian coefficient system, with out-of-range coefficients zero,
is for every `n>=0`:

```text
sum_(i+j=n) ((w-j)*a_i'*g_j-(p-i)*a_i*g_j')
    = h*kappa*[z^n]B^(h-1),
sum_(i+j=n) ((w-j)*b_i'*g_j-(q-i)*b_i*g_j')
    = lambda*k*kappa*[z^n]A^(k-1).
```

For all remaining exact chart-membership rows, take each
`F=t^D*sum_(m=0)^D f_m(s)z^m` for `(F,D)=(P,p),(Q,q),(W,w)`. Membership is
equivalent to polynomiality, for every `r=0,...,D`, of

```text
H_(D-r)(u)=sum_(m=0)^r (-1)^(r-m)*binom(D-m,r-m)
                       *u^(3D-r-2m)*f_m(1/u).
```
Equivalently, for every `r=0,...,D` and `ell>=1`, the exact coefficient
conditions are

```text
sum_(m=0)^r (-1)^(r-m)*binom(D-m,r-m)
      *[s^(3D-r-2m+ell)] f_m(s) = 0.
```
These include every `H_j` row, not just the first three. The contradiction
below uses only the exact power identity, the exact constant-Jacobian
identity, and the reviewed one-root leading data; all membership rows can only
strengthen it.

## Exact first-loss identities

Define polynomials in `z` over `C[s]` by

```text
D_z(s,z) = k*A_z*B-h*A*B_z,
E(s,z)   = A_s*(q*B-z*B_z)-(p*A-z*A_z)*B_s.
```

First, `X=B^h/(lambda*A^k)` is a unit at `z=0` and
`X-1=z^N*G/(lambda*A^k)`. Hence
`(log X)_z` has order at least `N-1`, with leading coefficient
`N*gamma/(lambda*a_0^k)`. Since
`D_z/(AB)=-(log X)_z`, `D_z` has order at least `N-1` at `z=0`.
Its degree is at most `p+q-1=N`; the coefficient of `z^N` cancels because
`k*p=h*q`. Therefore it is exactly

```text
D_z(s,z)=delta(s)*z^(N-1),
delta(s)=-N*a_0*gamma/b_0^(h-1)
       = N*kappa/(d-M) * (s-s0).                 (1)
```

For the scalar in (1), substitute the frozen leading data:
`a_0=alpha*a^h*x^(hM)`, `b_0=beta*a^k*x^(kM)`, and
`gamma=b*x^(ML+1)`. The exponent of `x` in `a_0*gamma/b_0^(h-1)` is
`hM+ML+1-kM(h-1)=1`; its scalar is
`alpha*a^(h+L-k(h-1))*b/beta^(h-1)=kappa/(M-d)`.

Second, direct differentiation gives

```text
J(P,Q)=t^N*E(s,z)=kappa, hence E(s,z)=kappa*z^N. (2)
```

This is an exact polynomial identity, not a leading-coefficient equation.

## Exclusion at `s=s0`

Put `A0(z)=A(s0,z)` and `B0(z)=B(s0,z)`. Their constant terms vanish
because `a_0(s0)=b_0(s0)=0`. We split all possibilities.

**Both `A0` and `B0` vanish identically.** Then `x` divides both `P` and
`Q`, so `x` divides `J(P,Q)`, contradicting `J(P,Q)=kappa != 0`.

**Exactly `A0` vanishes.** From the Jacobian at `s=s0`,
`P_s(s0,t)*Q_t(s0,t)=kappa`. Both factors are nonzero constants; write
`Q_t(s0,t)=c`, so `P_s(s0,t)=kappa/c`, `Q(s0,t)=c*t+e`, and
`A_s(s0,z)=(kappa/c)z^p`, `B0=z^(q-1)*(c+e*z)`. Differentiating (1) in `s`
and evaluating at `s0` gives

```text
(delta_star)*z^(N-1)
 = (D_z)_s(s0,z)
 = k*A_(zs)*B0-h*A_s*(B0)_z
 = h*kappa*z^(N-1),
delta_star=N*kappa/(d-M).
```
The middle expansion uses `p*k=h*q`; the coefficient of `e*z` cancels.
Thus `N/(d-M)=h`, impossible because
`N-h*(d-M)=d*k+h*M-1>0`.

**Exactly `B0` vanishes.** Symmetrically the Jacobian gives
`P(s0,t)=c*t+e`, `Q_s(s0,t)=-kappa/c`, hence
`A0=z^(p-1)*(c+e*z)` and `B_s(s0,z)=-(kappa/c)z^q`. Now

```text
(delta_star)*z^(N-1) = (D_z)_s(s0,z)=k*kappa*z^(N-1),
```
so `N/(d-M)=k`. This is impossible because
`N-k*(d-M)=d*h+k*M-1>0`.

**Both `A0` and `B0` are nonzero.** Equation (1) at `s0` gives
`k*(A0)_z*B0-h*A0*(B0)_z=0`, so `(A0^k/B0^h)_z=0`. Therefore
`A0^k=c0*B0^h` for some `c0 in C*`. Since `gcd(h,k)=1`, there are
`alpha0,beta0 in C*` and a polynomial `R in C[z]` such that

```text
A0=alpha0*R^h, B0=beta0*R^k, R(0)=0, deg(R)<=d.
```
If `R` has any nonzero root `rho`, its multiplicity is at least one, so
`A0(rho)=(A0)_z(rho)=B0(rho)=(B0)_z(rho)=0` because `h,k>=2`.
Consequently `E(s0,rho)=0`, contradicting (2), whose value is
`kappa*rho^N != 0`. Thus every root of `R` is zero and `R=c*z^m` for
`1<=m<=d`. It follows that

```text
P(s0,t)=alpha0*c^h*t^(h*(d-m)),
Q(s0,t)=beta0*c^k*t^(k*(d-m)).
```
For `m=d` both are constant; for `m<d` both exponents are at least two.
In either case `P_t(s0,0)=Q_t(s0,0)=0`, so `J(P,Q)(s0,0)=0`, again
contradicting `kappa != 0`.

These cases exhaust the special fibre. The positive-M equality coefficient
system is incompatible.

## Control and scope boundary

The power identity alone is compatible with nonzero first loss: for example,
with `h=2,k=3,d=1`, `A=1+z^2`, `B=1+(3/2)z^2`, `lambda=1`,
`B^2-A^3=z^4*(-3/4-z^2)` and `3*A_z*B-2*A*B_z=3z^3`. Here `P,Q` are
polynomials in `t` and satisfy every `I` row, but their Jacobian is zero.
In this replay `N=4`, `a_0=b_0=lambda=1`, and `gamma=-3/4`, so the exact
first-loss coefficient formula gives `-N*a_0*gamma/b_0^(h-1)=3`, matching
the directly expanded `D_z=3z^3`.
This control confirms that (2), together with the special positive-M
first-loss scalar (1), is the load-bearing source equation. It is outside the
positive-M range (`d=1`) and is not a Keller pair.

**Conclusion:** no positive-M equality solution exists in the stated
conditional q_chart=1 key-form coefficient system. The proof does not establish
actual normalizer admission, does not address `M=0` or the strict-degree
branch, does not transfer to `q_chart>1`, and proves neither literal
integrality nor JC2.
