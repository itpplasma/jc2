# Exact opposite-weight bracket: endpoint terms do not close the diagonal

Status: scoped narrowing. The calculation is conditional on the exact admitted
`q=2,e=1,beta=w^2` chart and the even diagonal terminal profile. It does not
produce an exact Keller pair or exclude the full profile.

## Setup and the top weight

Let `D>=4` be even, `h,k>=2` be coprime, `p=Dh`, `s=Dk`, and suppose
`deg_Y(P)=p`, `deg_Y(Q)=s`, with terminal coefficients
`lc_Y(P)=alpha*rho(X)^h`, `lc_Y(Q)=gamma*rho(X)^k`, where `deg rho=D` and
`alpha*gamma!=0`. Use the exact q=2 chart weight

```text
wt(X)=2,  wt(Y)=-1,  T=XY^2,  H=X^2Y^2-X=X(T-1).
```

Write `P=sum_nu P_nu` and `Q=sum_mu Q_mu` for their weight-homogeneous
parts. The reviewed all-row criterion says that for each positive weight
`nu`, its coefficient polynomial `C_nu(z)` is divisible by
`(z+1)^ceil(nu/2)` and satisfies `C_nu(-z)=(-1)^nu C_nu(z)`.

Because `p` is even, `C_p` is even, has degree at most `p`, and is divisible
by `(z^2-1)^(p/2)`. Its degree-`p` coefficient is nonzero from the terminal
coefficient. Hence

```text
C_p(z)=c(z^2-1)^(p/2),  c!=0,
P_p=c H^(p/2).
```

The same argument gives `Q_s=c' H^(s/2)`, `c'!=0`. Thus the two highest
positive-weight pieces commute: `{P_p,Q_s}=0`, since both are powers of `H`.
This exact top-top bracket is already zero; it supplies no contradiction.

## Exact constant-weight convolution

For monomials, `{X^aY^j,X^bY^ell}=(a*ell-j*b)X^(a+b-1)Y^(j+ell-1)`.
Consequently `{P_nu,Q_mu}` has weight `nu+mu-1`. For a source bracket equal
to the constant `kappa`, its weight-zero part is

```text
sum_nu {P_nu,Q_(1-nu)} = kappa,              (1)
```

Each summand lies in `C[T]`; no intermediate weight can be dropped from (1).
Equation (1) is necessary, not sufficient: all nonzero-weight slices of the
full bracket must separately vanish. In coefficient form, writing

```text
P_nu = sum_j p_(nu,j) X^((nu+j)/2)Y^j,
Q_(1-nu) = sum_ell q_(1-nu,ell)
                         X^((1-nu+ell)/2)Y^ell,
```

the coefficient of `T^r` in (1) is the sum over **all** `nu,j,ell` with
`j+ell=2r+1` and `nu+j`, `1-nu+ell` even, of

```text
((nu*ell-(1-nu)*j)/2) * p_(nu,j) * q_(1-nu,ell).
```

It must equal `kappa` for `r=0` and zero for every `r>0`. This is the exact
constant-bracket equation on the weight-zero slice, retaining every middle
weight. All nonzero-weight slices of the full bracket must separately vanish.

## What the endpoint cross term can and cannot do

Let `p=2n`. A monomial `X^bY^ell` in the complementary piece `Q_(1-p)` has
`2b-ell=1-p`; since `b>=0`, `ell` is odd and `ell>=p-1`. Direct
differentiation gives

```text
{H^n, X^bY^ell}
 = n*T^((ell-1)/2)*(T-1)^(n-1)
       *(-ell+(ell+p-1)*T).
```

Thus `{P_p,Q_(1-p)}` is divisible by `T^((p-2)/2)`. Since `p>=8` here,
this endpoint cross term has zero constant coefficient and cannot itself
provide `kappa`. Symmetrically, `{P_(1-s),Q_s}` is divisible by
`T^((s-2)/2)` and also has zero constant coefficient. These terms can still
contribute nonconstant powers of `T`, which must cancel against the other
terms in (1); no such cancellation is inferred from an associated graded.

The scalar coefficient in (1) has the simple exact interpretation

```text
[T^0] sum_nu {P_nu,Q_(1-nu)}
   = P_X(0,0)Q_Y(0,0)-P_Y(0,0)Q_X(0,0)=kappa.
```

So the constant is carried by the actual linear jets, while the top-versus-
complementary endpoint bracket vanishes at `T=0`. The endpoint term alone
does not force forbidden support: the remaining weight pairs in (1) are
essential and remain unknown.

## Exact membership control showing the scalar row can be repaired

Take `rho=X^D`, `alpha=gamma=1`, `n=p/2`, `m=s/2`, and set

```text
P=H^n+H,        Q=H^m+Y.
```

Both are source polynomials and lie in the exact chart intersection ring
`C[Y,Z,B]` (`H=B` in the reviewed adapter). They satisfy every q=2
membership row, have the stipulated terminal coefficients `X^p,X^s`, and
have `J(P,Q)(0,0)=-1`. In fact the exact full bracket is

```text
J(P,Q)=(n*H^(n-1)+1)*(2*T-1),
```

which is nonconstant for `n>=2`. This is therefore only a repair of the
constant coefficient / weight-zero scalar row, not a full solution of (1)
and not a Keller pair. It shows why the endpoint argument cannot discard the
middle terms or conclude that the linear constant is unavailable.

## Exact remaining obligation

For an exact pair, establish that all positive powers of `T` in (1) cannot
cancel after the middle weights are included, or exhibit a complete compatible
array; in addition, every nonzero-weight bracket slice must vanish. The
formulas above settle only the endpoint divisibility and identify the scalar
coefficient. The displayed control fails the first of these remaining tests.

Scope: no q=2 chart admission, full exact-J obstruction, identification of
the source and cover fields, universal W16 result, or JC2 conclusion is
claimed. The fields remain distinct: `K_source=C(w^2,Y)` and
`K_cover=C(w,Y)`, as in the reviewed q=2 adapter.
