# Root incidence for a q=2 terminal source pair

25 September 2026. This packet is conditional on the exact same source pair
and terminal form in the q=2 source-degree adapter, plus an actually admitted
q=2,e=1,beta(w)=w^2 chart when drawing the final chart contradiction. It does
not infer admission, identify source and cover fields, or claim W16/JC2.

## Inputs and specialization data

Use the unchanged pair `P,Q in C[X,Y]`, `J_(X,Y)(P,Q)=kappa in C*`, with
`p=dh`, `s=dk`, `gcd(h,k)=1`, `h,k>=2`, and

```text
lc_Y(P)=alpha*rho(X)^h,  lc_Y(Q)=gamma*rho(X)^k.
```

Fix any root `a` of `rho`, of multiplicity `m>=1`. Put `x=X-a` and retain
the *entire* coefficient arrays

```text
P(a+x,Y)=sum_(i>=0) U_i(Y)x^i,  Q(a+x,Y)=sum_(i>=0) V_i(Y)x^i.
```

They are finite, `deg U_i<=p`, `deg V_i<=s`. Their top-degree coefficients
are exactly

```text
[Y^p]U_i = alpha*[x^i]rho(a+x)^h,
[Y^s]V_i = gamma*[x^i]rho(a+x)^k.                 (1)
```

In particular these coefficients vanish for `i<hm` and `i<km`, respectively,
and at `i=hm`, `i=km` they equal
`alpha*r_m^h`, `gamma*r_m^k`, where `r_m=[x^m]rho(a+x)!=0`. Formula (1),
not just these first nonzero terms, retains all higher coefficients and the
full multiplicity of the root.

## Exact transverse Jacobian restrictions

Equating every coefficient of `x^n` in the actual source identity gives

```text
sum_(i=0)^n ((i+1) U_(i+1) V_(n-i)' - (n-i+1) U_i' V_(n-i+1))
    = kappa  if n=0, and 0 if n>=1.                 (2)
```

The prime means derivative in `Y`; coefficients outside the finite arrays
are zero. Thus at the chosen root the actual restricted map
`Y |-> (U_0(Y),V_0(Y))` satisfies the first transverse equation

```text
U_1 V_0' - U_0' V_1 = kappa,                       (3)
```

and must extend to arrays satisfying every higher equation (2) and every
coefficient constraint (1). Equation (3) alone is not a free choice of
normal derivatives; all lower coefficients remain coupled by (2).

Neither leading coefficient vanishes identically as a polynomial in `X`,
but both vanish at `X=a`. This only implies `deg U_0<p` and `deg V_0<s`.
It does **not** imply either restriction is constant, affine, or even of
small degree. Their actual degrees are the largest indices `j` for which
`[Y^j]U_0` or `[Y^j]V_0` is nonzero.

## Exactly which line specializations trigger the one-line theorem

For this line, the restriction map is constant exactly when

```text
[Y^j]U_0=[Y^j]V_0=0 for every j>=1.                (4)
```

This case is impossible: (4) makes `U_0'=V_0'=0`, so (3) has left side
zero, contradicting `kappa!=0`.

The restriction is affine (degree at most one in the line parameter) exactly
when

```text
[Y^j]U_0=[Y^j]V_0=0 for every j>=2.                (5)
```

Under (5), it is nonconstant exactly when at least one of `U_0'`,`V_0'` is
nonzero; (4) shows this nonconstant condition is automatic for a Keller pair.
Hence the restriction is an injective affine-line map and Gwoździewicz's
one-line theorem applies. More generally, the theorem also applies whenever
either restriction has degree exactly one, even if the other has higher
degree, since that coordinate alone separates points. In coefficient terms
this additional sufficient case is: for one of `U_0,V_0`, its coefficient of
`Y` is nonzero and all coefficients of `Y^j`, `j>=2`, vanish. The exact
Jacobian does not by itself force (5) or this one-coordinate condition.

If a triggering restriction occurs and the q=2 chart is actually admitted,
the one-line theorem makes `(P,Q)` an automorphism of `C[X,Y]`. Since both
outputs pull back into `T=C[u,c]`, this would put `X=w^2=u^-2` in `T`, which
is impossible. This is conditional on actual chart admission; it is not a
source-wide exclusion.

## Explicit residual

Every remaining specialization has
`deg U_0>=2` and `deg V_0>=2`. It is nonconstant by (3), but these facts do
not decide injectivity; in particular, no one-line conclusion follows from
the leading-form vanishing. This is the exact residual for this route, with
all its constraints displayed: arrays `U_i,V_i` must satisfy (1), (2), the
degree bounds `deg U_i<=p`, `deg V_i<=s`, and the exact q=2 membership rows
of the same pair. Explicitly, for either source output
`F(X,Y)=sum_(j=0)^D f_j(X)Y^j`, the fixed chart has `n=3`, `beta(w)=w^2`,
and its rows are

```text
H_(ell,F)(w) = sum_(j=ell)^D binom(j,ell) f_j(w^2)
                         (-w^2)^(j-ell) w^(3(D-j)),
deg_w H_(ell,F) <= 3D,  0<=ell<=D.                 (6)
```

These conditions apply to the same original coefficients as (1) and (2).
A proof must show either that these residual equations are
inconsistent or force a degree-one coordinate on some actual root fibre.
The known subleading relation `d Z'+(rho'/rho)Z=0` and the all-row membership
controls in the q=2 residual packet do not establish that implication.

No root is selected by chart geometry here: `a` is a root of the source
polynomial `rho`, not an asserted missing-prime/chart point. No cover map is
substituted as source map. The first missing implication is precisely that
the same full coefficient system forces one of the stated injective line
specializations (or is itself impossible).
