# W16 delay-bound: source-coordinate first forced row and zero-J control

## Disposition

**Scoped control and first gap.** Exact power identity (1), exact Jacobian
identity (2) with `kappa=0`, and every literal source-membership row allow a
family with

```text
D = d*m,                 delta = d*(h+k-m)-1,
1 <= m <= k,
D+delta = d*(h+k)-1.
```

This rules out deriving a stronger numerical `D`/`delta` law from the power
identity and source rows alone, even while retaining the full coefficient
sequence. The control has zero Jacobian, so it does not answer the required
`kappa != 0` case. I found no all-profile bound for that case.

## Frozen scope and reviewed input

The fixed carrier is `q_chart=1,n=3,beta=s`; use one pair `P,Q in I`,
`p=dh`, `q=dk`, `gcd(h,k)=1`, and the strict degree definitions
`D=dhk-w`, `delta=w-(d(hk-h-k)+1)`. The exact same-pair identities are

```text
B^h-lambda*A^k = z^D*G,                                      (1)
A_s*(wG-zG_z)-(pA-zA_z)*G_s = h*kappa*z^delta*B^(h-1),      (2)
```

and every `H_j(P;u), H_j(Q;u)` row is imposed. The cited delayed-prefix proof
and its independent review establish the full recurrence and forced Kummer
condition, but explicitly leave profiles passing that condition subject to
the complete same-pair power, Jacobian, and membership system. The control
below does not extend their nonzero-Jacobian premise.

## Exact source-member control

Let `d>=1`, `h,k>=2`, `gcd(h,k)=1`, and `1<=m<=k`, choosing only parameters
with `delta=d*(h+k-m)-1>=2`. For `epsilon in C*`, set

```text
P=t^(dh),
Q=t^(dk)+epsilon*t^(d*(k-m)),
p=dh, q=dk, lambda=1, z=t^(-1),
A=1, B=1+epsilon*z^(d*m), D=d*m.
```

For every row of (3), with zero padding at the lower term's degree,

```text
H_j(P;u)=(-1)^(p-j)*binom(p,j)*u^(2*p+j),                    0<=j<=p,
H_j(Q;u)=(-1)^(q-j)*binom(q,j)*u^(2*q+j)
          + [j<=d*(k-m)]*epsilon*(-1)^(d*(k-m)-j)
              *binom(d*(k-m),j)*u^(2*d*(k-m)+j),              0<=j<=q.
```

These are polynomials for the full row ranges, so this is an actual pair in
the selected source ring. The exact power identity, with every coefficient
retained, is

```text
B^h-A^k = (1+epsilon*z^D)^h-1 = z^D*G,
G = sum_(nu=1)^h binom(h,nu)*epsilon^nu*z^(D*(nu-1)).
```

Since `G(0)=h*epsilon != 0`, the residual degree is
`w=dhk-D=d*(hk-m)`. Directly, `J_(s,t)(P,Q)=0`; both sides of (2) therefore
vanish with `kappa=0`. The strict degree calculation is exact:

```text
delta = w - (d*(hk-h-k)+1) = d*(h+k-m)-1,
D+delta = d*(h+k)-1.
```

As `m` varies, the same source conditions allow every displayed profile in
this family. This is only a zero-J control, not a Keller pair or counterexample.

## First source-sensitive equation for the missing case

There is an exact source-coordinate form of the first forced coefficient that
keeps the `delta`-layer cancellations visible. Put `u=1/s`, `c=s^3*t+s`, and
write the same source polynomials as

```text
f(u,c)=P(1/u,u^3*c-u^2)=sum_(i=0)^p f_i(u)c^i,
g(u,c)=Q(1/u,u^3*c-u^2)=sum_(i=0)^q g_i(u)c^i,
v(u,c)=g^h-lambda*f^k=sum_(j=0)^w v_j(u)c^j.
```

Every displayed coefficient is in `C[u]` by all the literal membership rows.
The coordinate Jacobian is `det(d(u,c)/d(s,t))=-s`, so a genuine pair with
`J_(s,t)(P,Q)=kappa` obeys

```text
{f,g}_(u,c)=-kappa*u,
{f,v}_(u,c)=-h*kappa*u*g^(h-1).
```

The degrees satisfy
`p+w-1-q*(h-1)=delta`. Thus the coefficient of `c^(q*(h-1))` is the first
nonzero degree on the right and is exactly

```text
sum_(i+j=q*(h-1)+1) (j*f_i'(u)*v_j(u)-i*f_i(u)*v_j'(u))
       = -h*kappa*u*g_q(u)^(h-1).                             (4)
```

Here the summation has `i<=p`, `j<=w`; setting `a=p-i`, `b=w-j` gives
`a+b=delta`. Hence (4) is the full `delta`-layer convolution, not a leading
term truncation. Its right side has exact `u=0` order

```text
1+(h-1)*k*(3*d-deg_s(R)),
```

when the common leading coefficient is `R^h,R^k`: the top source coefficient
is `g_q(u)=beta*u^(3q)*R(1/u)^k`. This gives a concrete test coupling the
source degree profile to the `delta`-layer; however, I have not shown that
polynomiality of the summands in (4) forces an impossible order or any bound
on `D` and `delta` when `kappa != 0`.

## First gap and discriminator

The missing step is to use the complete source rows on the same pair to rule
out, or realize, equation (4) and the lower forced coefficients with
`kappa!=0`; the zero-J family cannot decide this. A discriminating next test
is to expand the full source-coordinate identity
`{f,v}=-h*kappa*u*g^(h-1)` by `c`-degree from `q*(h-1)` down through the
`delta` top layers and by `u`-adic order at zero, using all `H_j` coefficient
polynomials. In particular, preserve the exact order of the right side of
(4), rather than only its divisibility by `u`. This tests arbitrary `d` and
all cancellations without assuming a delay bound. An obstruction on a fixed
profile would remain profile-scoped.

No strict-profile exclusion, nonzero-Jacobian construction, chart-admission
result, `q_chart>1` transfer, literal `C[P,Q]` integrality, or W16/JC2
conclusion is claimed.
