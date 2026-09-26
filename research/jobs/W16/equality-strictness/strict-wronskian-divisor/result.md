# W16 strict key-form Wronskian: exact factorization and first gap

25 September 2026. Scoped coefficient result for the selected `q_chart=1,
n=3, beta(s)=s` carrier. The strict branch is reduced to an exact Wronskian
factorization, but no contradiction follows from its zeros alone. This packet
does not assert that an exact pair exists.

## Scope and notation

Work over `C` with `S=C[s,t]`, `T=C[u,c]`, `u=s^(-1)`,
`c=s^3*t+s`, and `I=S intersect T=C[t,st,s^2*t,c]`. Assume the terminal
key-form hypotheses supplied by the selected-chart reduction:

```text
P,Q in I,  J_(s,t)(P,Q)=kappa in C*,
p=deg_t(P)=d*h, q=deg_t(Q)=d*k,
d>=1, h,k>=2, gcd(h,k)=1,
neither p nor q divides the other,
[t^p]P=alpha*r(s)^h, [t^q]Q=beta*r(s)^k,
alpha,beta in C*, r in C[s] nonzero, deg_s(r)<=3*d.
```

Put `L=h*k-h-k`, `lambda=beta^h/alpha^k`, and
`W=Q^h-lambda*P^k`. The reviewed all-r equality exclusion and the exact
integer floor give the strict branch

```text
w=deg_t(W)>=d*L+2,       w<d*h*k.
```

The second inequality follows because the leading terms of `Q^h` and
`lambda*P^k` cancel and `W` cannot be zero: if it were zero, coprimality of
`h,k` in `C[s,t]` would make `P,Q` powers of a common polynomial, forcing
`J(P,Q)=0`.

Set

```text
z=t^(-1),  P=t^p*A(s,z), Q=t^q*B(s,z), W=t^w*G(s,z),
A=sum_(i=0)^p a_i(s)z^i, B=sum_(j=0)^q b_j(s)z^j,
G=sum_(m=0)^w g_m(s)z^m,
a_0=alpha*r^h, b_0=beta*r^k, g_0=gamma=[t^w]W,
D=d*h*k-w, N=p+q-1=d*(h+k)-1.
```

Then `D>=1`, `D<=N-1`, and `N-D=w-d*L-1>=1`. The exact power relation is

```text
B^h-lambda*A^k=z^D*G.                                      (1)
```

In particular, it is not a finite-jet approximation. Its complete convolution
system, for `0<=n<=d*h*k`, is

```text
sum_(j_1+...+j_h=n) product b_(j_v)
 -lambda*sum_(i_1+...+i_k=n) product a_(i_v)
 = 0                         (n<D),
 = g_(n-D)                   (D<=n<=d*h*k),
```

with `0<=j_v<=q`, `0<=i_v<=p`; every coefficient of (1) is retained. Also,
in `C(s)[[z]]` there is a unique `U=1+O(z)` such that

```text
A == a_0*U^h (mod z^D),      B == b_0*U^k (mod z^D).        (2)
```

This follows by taking the unique formal `h`th root of `A/a_0`; (1),
`b_0^h=lambda*a_0^k`, and characteristic zero then give the second
congruence. For `D=1`, (2) records just the common constant coefficients.

## Exact Wronskian factorization

Define

```text
Omega(s,z)=k*A_z*B-h*A*B_z.
```

In `C(s)[[z]]`, the unit `X=B^h/(lambda*A^k)` satisfies
`X-1=z^D*G/(lambda*A^k)`. Hence
`Omega/(A*B)=-(log X)_z`, whose order is at least `D-1`. Since `Omega` is
already in `C[s,z]`, all its coefficients below `z^(D-1)` vanish in
`C[s]`. Therefore there is an exact polynomial `Xi(s,z) in C[s,z]` with

```text
k*A_z*B-h*A*B_z = z^(D-1)*Xi(s,z).                         (3)
```

The degree of `Omega` is at most `p+q-1=N`; its `z^N` coefficient is zero
because `k*p=h*q`. Thus

```text
deg_z(Xi)<=N-D=w-d*L-1.                                     (4)
```

The coefficient at the upper bound in (4), whether or not it vanishes, is
exactly

```text
[z^(N-D)]Xi = [z^(N-1)]Omega
             = h*a_p*b_(q-1)-k*a_(p-1)*b_q.                 (5)
```

The first nonzero `z` coefficient is also exact. Expanding the logarithmic
derivative at `z=0` gives

```text
Xi(s,0)=-D*a_0*gamma/b_0^(h-1)
       =-D*alpha/beta^(h-1) * gamma/r^L.                    (6)
```

No specialization or division by `r(s)` was used to establish (3). To read
(6) as a polynomial and cover every `r`, use the exact top coefficient of
`J(P,W)=h*kappa*Q^(h-1)`. Its right side has degree `(h-1)q`, strictly
below `p+w-1` by

```text
delta=p+w-1-(h-1)q=w-d*L-1=N-D>=1.
```

The coefficient of `t^(p+w-1)` is therefore zero:

```text
w*a_0'*gamma-p*a_0*gamma'=0,
w*r'*gamma-d*r*gamma'=0.                                    (7)
```

Let `g=gcd(d,w)`, `d_1=d/g`, `w_1=w/g`. Equation (7) and unique
factorization in `C[s]` imply

```text
r=rho*R^d_1,       gamma=gamma_0*R^w_1,
rho,gamma_0 in C*,   R in C[s] nonzero.
```

This includes constant `r` and constant `R`. Since `w-d*L>=2`,
`e=(w-d*L)/g` is a positive integer, and (6) becomes

```text
Xi(s,0)=-D*alpha*gamma_0/(beta^(h-1)*rho^L) * R(s)^e.       (8)
```

Thus `Xi` is nonzero for all allowed `d,h,k,r`. Its constant-in-`z`
coefficient is a nonzero constant when `r` is constant. When `R` is
nonconstant, its roots give zeros of `Xi(s,0)` at `z=0`.

## Full equations and membership rows retained

Write

```text
E=A_s*(q*B-z*B_z)-(p*A-z*A_z)*B_s.
```

The exact source Jacobian is precisely `E=kappa*z^N`. For every `n>=0`,
with out-of-range coefficients treated as zero, every Jacobian coefficient
is

```text
sum_(i+j=n) ((q-j)*a_i'*b_j-(p-i)*a_i*b_j')=kappa*[n=N]. (9)
```

The other two exact identities from the same pair,
`J(P,W)=h*kappa*Q^(h-1)` and
`J(Q,W)=lambda*k*kappa*P^(k-1)`, retain all their coefficients as follows:

```text
sum_(i+j=n) ((w-j)*a_i'*g_j-(p-i)*a_i*g_j')
       =h*kappa*[z^(n-delta)]B^(h-1),
sum_(i+j=n) ((w-j)*b_i'*g_j-(q-i)*b_i*g_j')
       =lambda*k*kappa*[z^(n-delta)]A^(k-1),                (10)
```

for every `n>=0`, where a coefficient with negative index is zero. Equations
(1), (9), and (10) are exact all-degree systems; (3) is only one consequence
of (1), not a replacement for them.

For completeness, the exact `I`-membership rows apply separately to
`(F,M,f_m)=(P,p,a_m),(Q,q,b_m),(W,w,g_m)`. For each such choice, `F in I`
is equivalent to all of the following conditions, for every
`0<=r_0<=M` and every integer `ell>=1`:

```text
sum_(m=0)^r_0 (-1)^(r_0-m)*binom(M-m,r_0-m)
       *[s^(3*M-r_0-2*m+ell)] f_m(s)=0.                    (11)
```

These are all rows of the two-chart intersection test, including every
`H_j(u)` polynomiality condition. No finite subset of (11) is substituted
for the full membership requirement.

## What zeros of Xi do and do not show

If `R` is nonconstant, choose any root `s_0` of `R`. Formula (8) gives
`Xi(s_0,0)=0`, but `z=0` is `t=infinity`, not a point of the source affine
plane. At this specialization `a_0(s_0)=b_0(s_0)=gamma(s_0)=0`; formulas
(1), (3), (9), (10), and (11) specialize polynomially. They do not license
division by any of these vanishing values. In particular, the four cases
`A(s_0,z)=B(s_0,z)=0`, exactly one identically zero, or both nonzero remain
separate cases for any further argument.

The specialized equations make those cases explicit. With
`A_0=A(s_0,z)`, `B_0=B(s_0,z)`, `G_0=G(s_0,z)`, and an `s` subscript
denoting evaluation of the corresponding derivative at `s_0`, they are

```text
B_0^h-lambda*A_0^k=z^D*G_0,
k*A_0'*B_0-h*A_0*B_0'=z^(D-1)*Xi(s_0,z),
A_(s,0)*(q*B_0-z*B_0')-(p*A_0-z*A_0')*B_(s,0)=kappa*z^N,
A_(s,0)*(w*G_0-z*G_0')-(p*A_0-z*A_0')*G_(s,0)
       =h*kappa*z^delta*B_0^(h-1),
B_(s,0)*(w*G_0-z*G_0')-(q*B_0-z*B_0')*G_(s,0)
       =lambda*k*kappa*z^delta*A_0^(k-1).                 (12)
```

The first case, `A_0=B_0=0`, is impossible: its left side in the third
equation is zero, contrary to `kappa*z^N!=0`. If only `A_0=0`, that third
equation reduces to `A_(s,0)*(q*B_0-z*B_0')=kappa*z^N`; if only `B_0=0`,
it reduces to `-(p*A_0-z*A_0')*B_(s,0)=kappa*z^N`. If both are nonzero,
all five equations in (12) remain coupled. The last three cannot be replaced
by the Wronskian row. The global membership rows (11) still apply in all
cases; none is divided by a specialized leading coefficient.

More generally, at any finite point with `z_0!=0`, the full Jacobian row
(9) gives `E(s_0,z_0)=kappa*z_0^N!=0`. Hence a zero of `Xi(s_0,z_0)` there
is a regular point of the same map `(P,Q)`; it is not an actual critical
point. On the open set `A*B!=0`, equation (3) says only that the `z`
derivative of the normalized ratio `B^h/(lambda*A^k)` vanishes. If a common
factor puts a zero of `Xi` on `A=0` or `B=0`, this logarithmic interpretation
does not apply there; only the polynomial identities remain, and no division
by `A` or `B` is licensed. In either case the full Jacobian row makes every
finite `z_0!=0` point regular. To turn such a divisor into an exclusion, one
must derive an additional consequence from (1), (9)--(11) that contradicts
one of those exact rows. No such bridge has been established in this packet.

## Status and first unresolved bridge

This is a strict-branch narrowing, not an exclusion or construction. The
factorization, degree bound, and both endpoint coefficients are exact for
arbitrary allowed `d,h,k,r`, including constant `r`, every zero of `R`, and
all specializations where `A` or `B` vanishes. The strict system still
requires simultaneous elimination of the full common-power tail (1)--(2),
all Jacobian rows (9)--(10), and all membership rows (11). The first gap is
to prove that this coupled system forces a forbidden specialization or to
construct a genuine pair satisfying it. No finite-jet, associated-graded,
or target-moment argument closes that gap. Actual normalizer-chart admission,
transfer beyond the selected chart, literal integrality, and unrestricted
JC2 remain outside this result.
