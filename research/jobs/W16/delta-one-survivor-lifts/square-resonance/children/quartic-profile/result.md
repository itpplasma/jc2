# Quartic square-profile child analysis

25 September 2026. **NARROWED; no full-array verdict.** This isolates
`S_ode=c(s-a)^4`, with `d>=3`, `h,k>=2`, `gcd(h,k)=1`. It uses the same
finite arrays and literal membership rows from the parent square-resonance
capsule. It establishes a concrete first-row compatible family when `a=0`,
but does not extend it to the full nonzero-J system or exclude any `C`.

## Exact specialization

Write `x=s-a`. With scalar normalizations absorbed as in the frozen input,

```text
eta=b*x^2, r=eta^d ~ x^(2d), p=dh, q=dk,
L=hk-h-k, w=dL+2, D=d(h+k)-2,
A_0=alpha*x^(2p), B_0=beta*x^(2q), G_0=gamma*x^(2w),
lambda=beta^h/alpha^k, gamma!=0.
```

The doubled exponents follow from the reviewed normalization
`A_0=alpha*eta^p`, `B_0=beta*eta^q`, `G_0=gamma*eta^w`; here `eta~x^2`.

The quartic ODE solution is

```text
Z_C=-nu/(2c*x^3)+C/x^2,     nu!=0.
```

For `H=A_1/A_0`, the exact first power and Jacobian rows impose

```text
A_1=alpha*x^(2p)*H,
B_1=(k/h)*beta*x^(2q)*H,
G_1=gamma*x^(2w)*(Z_C+(w/p)*H).
```

`H` is rational while all three displayed array coefficients must be
polynomials. The first membership rows impose `U_P=s^2*A_1-p*A_0`,
`U_Q=s^2*B_1-q*B_0`, `U_W=s^2*G_1-w*G_0` polynomial with degrees at most
`3p-1,3q-1,3w-1`, respectively, and the shared identity

```text
A_0*U_W-(w/p)*G_0*U_P=s^2*A_0*G_0*Z_C.             (M1)
```

This equation does not by itself select `C`.

## First membership rows pass for every C when a=0

Set `a=0`, so `x=s`, and choose `H=p/s^2`. Then the same-pair first
coefficients are

```text
A_1=p*alpha*s^(2p-2),       B_1=q*beta*s^(2q-2),
G_1=gamma*(-nu/(2c)*s^(2w-3)+(C+w)*s^(2w-2)).
```

They are polynomials since `p=dh>=6` and `w>=d+2>=5`. Directly,

```text
U_P=0, U_Q=0,
U_W=gamma*(-nu/(2c)*s^(2w-1)+C*s^(2w)),
A_0*U_W-(w/p)*G_0*U_P=s^2*A_0*G_0*Z_C.
```

The last identity follows termwise: both sides are
`gamma*alpha*(-nu/(2c)*s^(2p+2w-1)+C*s^(2p+2w))`.
The degree bounds hold for every `C`; in particular `deg(U_W)<=2w<=3w-1`
because `w>=1`. This is only a witness that ODE plus
the `j=p-1,q-1` membership rows and (M1) do not exclude the quartic profile
or force its resonance constant. It is **not** a full array: it has not been
extended through `R2`, `J2`, the remaining `H` rows, or the actual endpoints.

## Unconsumed rows retained literally

Since `D=d(h+k)-2>=10`, the next power equation is the vanishing `z^2` row

```text
h*B_0^(h-1)*B_2 + binom(h,2)*B_0^(h-2)*B_1^2
-lambda*(k*A_0^(k-1)*A_2 + binom(k,2)*A_0^(k-2)*A_1^2)=0.   (R2)
```

The same `A_2,B_2,G_2` must obey

```text
w*A_0'*G_2-p*A_0*G_2'
+(w-1)*A_1'*G_1-(p-1)*A_1*G_1'
+(w-2)*A_2'*G_0-(p-2)*A_2*G_0'
=h*(h-1)*kappa*B_0^(h-2)*B_1.                       (J2)
```

The literal next membership rows are the `j=p-2` and `j=q-2` polynomials;
for P the former is

```text
u^(3p-6)*A_2(1/u) -(p-1)*u^(3p-4)*A_1(1/u)
+binom(p,2)*u^(3p-2)*A_0(1/u) in C[u],
```

and Q has the corresponding `q,B_i` expression. All later `H^P_j,H^Q_j`
rows remain active.

The actual top power and Jacobian equations are also not determined by this
first-row construction. With `N=p+w-1=q(h-1)+1`, they are

```text
B_q^h-lambda*A_p^k=G_w,                              (R_top)
A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1).       (J_top)
```

No endpoint variables are set to satisfy these equations here. In
particular, the construction above must not be read as nonzero-`kappa`
evidence.

## Source-degree filter and conclusion

For this source profile, `deg_s(r)=2d`, so the reviewed Moskowicz adapter has
`g=gcd(d,2d)=d`. It leaves exactly the requested `d>=3` range uncovered;
there is no extra source-degree exclusion available here. The adapter remains
conditional on an actual same-source q=1 pair with the stated leading forms.

**Precise residual:** the first ODE and membership layer permits every `C`
in the aligned chart-root case `a=0`; the first remaining coupled test is
`R2,J2` on the same coefficients, with the `p-2,q-2` and later membership
rows. A conclusion then requires the literal top equations above as well.
I obtained neither a uniform exclusion nor a compatible full finite
nonzero-`kappa` array. The zero-J family is not used as such evidence.

## Inputs and boundary

Inputs are frozen by
`research/jobs/W16/delta-one-survivor-lifts/square-resonance/freeze.json`
at base `b64656298e6c03aa1b47fb0bba86a9c7caa3f68d`; the exact full-system
definitions are in the cited `strict-membership/result.md`, and the
conditional source filter audit is in
`research/jobs/W16/moskowicz-w16-filter/review-independent-luna-low/review.md`.
This child changes no shared proof state and claims no chart admission,
literal-ring integrality, W16, or JC2 conclusion.
