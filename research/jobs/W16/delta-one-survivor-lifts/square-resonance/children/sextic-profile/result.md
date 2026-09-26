# Sextic square profile: same-array specialization and unresolved bridge

25 September 2026. **No uniform exclusion or full nonzero-J control obtained.**
This evidence isolates only `S_ode=c*(s-a)^6`, for `d>=3`, coprime
`h,k>=2`, and the one unchanged selected-carrier pair. It records the exact
specialization of the existing full finite system and identifies why the
ODE pole and first membership rows do not decide `C`.

## Inputs and source-degree cutoff

Use the reviewed selected carrier `I=C[t,st,s^2*t,c]`,
`c=s^3*t+s`, and one `P,Q in I` with `J(P,Q)=kappa!=0`. The full exact
system and literal membership rows are those in
`../../result.md` and `../../../../strict-delta-one/strict-membership/result.md`:

```text
p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
L=h*k-h-k, w=d*L+2, D=d*(h+k)-2,
A=sum_(i=0)^p A_i(s)z^i, B=sum_(i=0)^q B_i(s)z^i,
G=sum_(j=0)^w G_j(s)z^j, z=t^(-1),
B^h-lambda*A^k=z^D*G,
E_m=sum_(i+j=m)((w-j)A_i'G_j-(p-i)A_iG_j')
    =h*kappa*[z^(m-1)]B^(h-1), for every m>=0.
```

All `A_i,B_i,G_j` are polynomial; `G` is derived from this same pair.
Every literal row `H^P_j,H^Q_j` from the input remains imposed, for
`0<=j<=p,q`; `W` membership follows from `I` being a ring. The source-degree
adapter computes `deg_s(r)=3d`, `g=gcd(d,3d)=d` for `eta=b*(s-a)^3`,
`r=eta^d`. The cited Moskowicz adapter covers `g=1,2`, so this profile is
filtered only at `d=1,2`; retain all `d>=3`. This is a conditional source
adapter, not chart admission or an additional restriction on these cases.

## Sextic specialization

Put `x=s-a`. Absorb the nonzero scalar in `eta=b*x^3` into the constants.
The square leading data and the complete rational ODE solution become

```text
A_0=alpha*x^(3p), B_0=beta*x^(3q), G_0=gamma*x^(3w),
      alpha,beta,gamma != 0, lambda=beta^h/alpha^k,
Z_C=-nu/(4*c*x^5)+C/x^3,       nu!=0, C in C,
A_1=A_0*H, B_1=(k/h)*B_0*H,
G_1=G_0*(Z_C+(w/p)*H).
```

The last three equalities are exactly the `z^1` power and first Jacobian
normal form with `H=A_1/A_0`; they are not a solution to higher rows. The
first power row vanishes since `D>=10`. The next power row is the exact
`R2` from the parent square packet:

```text
h*B_0^(h-1)*B_2 + binom(h,2)*B_0^(h-2)*B_1^2
-lambda*(k*A_0^(k-1)*A_2 + binom(k,2)*A_0^(k-2)*A_1^2)=0.
```

The next Jacobian row couples those same coefficients:

```text
w*A_0'*G_2-p*A_0*G_2'
 +(w-1)*A_1'*G_1-(p-1)*A_1*G_1'
 +(w-2)*A_2'*G_0-(p-2)*A_2*G_0'
 =h*(h-1)*kappa*B_0^(h-2)*B_1.
```

These are necessary equations but leave `A_2,B_2,G_2` and all higher rows
uneliminated. In particular one may not choose these arrays independently:
all later coefficients of `B^h-lambda*A^k=z^D G`, every `E_m`, and all
membership rows act on the same `A,B,G`.

## First membership and endpoint rows

For the first membership rows, set

```text
U_P=s^2*A_1-p*A_0, U_Q=s^2*B_1-q*B_0,
U_W=s^2*G_1-w*G_0.
```

The exact consequences include `deg(U_P)<=3p-1`,
`deg(U_Q)<=3q-1`, `deg(U_W)<=3w-1`, and

```text
A_0*U_W-(w/p)*G_0*U_P=s^2*A_0*G_0*Z_C.                 (M1)
```

The identity follows by substitution of the three first-row formulas; it
imposes no further equation on `C` by itself. At infinity the degree bounds
require `H=p/s^2+O(s^-3)` (with the corresponding coefficient relation for
`B_1`), which is compatible with
`G_1/G_0=Z_C+(w/p)H=w/s^2+O(s^-3)`. In the marked local coordinate `x`,
`G_0 Z_C` has pole order at most five and `3w>=15` because `w>=d+2>=5`;
thus even `H=0` makes `G_1` polynomial. This local polynomiality observation
does not satisfy the degree bounds by itself, and does not establish a full
array. It shows that the forced pole alone cannot exclude the sextic case.

The actual end-of-array identities must also be retained. With
`N=p+w-1=q*(h-1)+1`, the top Jacobian row and bottom power row are

```text
A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1),
G_w=B_q^h-lambda*A_p^k.
```

No separate degree bound on `A_p=a_0(s)` or `B_q=b_0(s)` is asserted from
the membership rows: the row `H_0` can have cancellations across the
coefficients. For instance `c^p=(s^3*t+s)^p` belongs to `I` and has
`t`-degree `p` but `a_0=s^p`, contradicting the proposed bound
`deg(A_p)<=p-1`. The endpoint coefficients are not specified by
`A_0,B_0,G_0,Z_C`; hence the displayed endpoint equations neither give a
contradiction nor a compatible nonzero-`kappa` construction without the
intervening rows and the full membership system.

## Disposition

The exact sextic substitution yields no uniform exclusion from the ODE,
`R2`, `J2`, first membership compatibility, or the endpoint formulas alone.
No all-row compatibility is proved, and no value of `C` is claimed to
extend to a full solution with `kappa!=0`. The precise remaining task is to
eliminate or solve `R2` and `J2` together with every later power/Jacobian
coefficient, all literal `H^P_j,H^Q_j`, and the actual endpoint rows on the
same finite arrays. The known zero-J realization of arbitrary homogeneous
constants is not nonzero-J evidence.

Scope is conditional on the selected `q_chart=1,n=3,beta=s` carrier and the
source-polynomial hypotheses. No transfer to another chart, source
admission, W16 closure, or JC2 claim is made. Only this child evidence path
was written; no parent graph, queue, plan, index, or promotion state was
changed.
