# q>1 terminal profile: arithmetic compatibility control

25 September 2026. This tests only whether the listed scalar/profile
inequalities conflict. The result is a compatibility witness and an infinite
family of arithmetic profiles; it is not an actual Keller pair, an array of
source coefficients, or a realization of the chart intersection.

## Frozen conditions

Take one chart with integers `q>1`, `e>=1`, `n=q+e`, and a polynomial
`beta(w)=sum b_j w^j`. Require nonempty support among `1<=j<n`, exclude
`b_e` (so `b_e=0`), and set

```text
g = gcd(q, {n-j : b_j != 0}),
gcd(g,e)=1, and (g=1 or e>=g+1).
```

The source profile is `p=d*h`, `s=d*k`, with `gcd(h,k)=1`, `h,k>=2`,
and `G=gcd(d,R)>=3`. The listed degree constraints are

```text
q*R <= n*d,
deg(beta_r) + q*h*R <= n*d*h,
deg(beta_r) + q*k*R <= n*d*k
```

for each nonzero residue component `beta_r` with `r != n mod q`. Here
`beta_r` is the sum of terms of beta whose exponents are congruent to `r`
modulo `q`; the `k` in the last inequality is the source ratio parameter.

## Smallest explicit tuple

The tuple, in the requested order `(q,e,d,R,h,k,beta)`, is

```text
(2, 1, 3, 3, 2, 3, w^2).
```

Its exact checks are:

* `n=3`; the only interior index other than excluded `e=1` is 2, and
  `beta=w^2` has nonempty interior support with `b_1=0`.
* `g=gcd(2,3-2)=1`, hence `gcd(g,e)=1` and the alternative on `g` holds.
* `gcd(h,k)=gcd(2,3)=1`, `G=gcd(3,3)=3`.
* Top row: `qR=6 <= nd=9`.
* The sole nonzero residue component is `beta_0=w^2`, with residue
  `0 != n mod q = 1`. Its two next-row checks are
  `2+2*2*3=14 <= 3*3*2=18` and
  `2+2*3*3=20 <= 3*3*3=27`.

It is smallest coordinatewise in the requested integer parameters: `q>=2`,
`e>=1`, and `G>=3` force `d,R>=3`; the smallest coprime ordered pair with
`h,k>=2` is `(2,3)`. At those minimum `q,e`, the only available interior
support index after excluding `e` is 2, so degree 2 is the smallest possible
beta support and `w^2` realizes it.

## Infinite arithmetic family

Keep `(q,e,d,R,beta)=(2,1,3,3,w^2)` and, for every integer `m>=2`, set
`h=m`, `k=m+1`. Then `g=1`, `G=3`, and `gcd(h,k)=1`. The top row is always
`6<=9`. The two off-residue bounds reduce to

```text
2+6m <= 9m,       since 3m-2 >= 4;
2+6(m+1) <= 9(m+1), since 3m+1 > 0.
```

Thus infinitely many distinct terminal degree profiles `(p,s)=(3m,3m+3)`
satisfy every listed scalar condition. This shows the source-degree terminal
conclusions and these next-row degree bounds alone do not exclude a q>1
profile. No coefficient-array rows beyond those scalar bounds were tested.
