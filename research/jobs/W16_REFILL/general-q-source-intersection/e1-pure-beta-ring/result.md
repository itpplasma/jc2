# Exact pure-beta source/chart intersection for q >= 3, e = 1

26 September 2026. Conditional ring calculation for the exact admitted-chart
shape `X=w^q`, `Y=w^(-(q+1))(c-w^q)`, `u=w^-1`, with `q>=3`. This proves
the proposed generator equality in both directions. It does not prove chart
admission for a hypothetical Keller pair or a JC2 consequence.

## Embedding and exact membership test

Work in the common function field `C(w,Y)=C(u,c)`, with source image
`S=C[X,Y]`, `X=w^q`, and chart ring `T=C[u,c]`, `u=w^-1`,
`c=w^(q+1)Y+w^q`. The fields are distinct:

```text
K_source=C(w^q,Y) properly contained in K_cover=C(w,Y),
[K_cover:K_source]=q.
```

For `F=sum_(a,j) c_(a,j) X^a Y^j`, direct substitution gives

```text
X^aY^j = sum_(ell=0)^j binom(j,ell)(-1)^(j-ell)
                       c^ell w^(q*a-j-q*ell).
```

Set `nu=q*a-j` and `C_nu(z)=sum_(q*a-j=nu) c_(a,j) z^j`. At fixed `ell`,
distinct `nu` give distinct powers `w^(nu-q*ell)`, so they cannot cancel.
The pullback lies in `T` exactly when, for each `nu>0`, the coefficients of
`c^ell w^(nu-q*ell)` vanish for all `ell` with `nu-q*ell>0`. These
coefficients are `[z^ell]C_nu(z-1)`. Therefore the exact all-degree
criterion is

```text
(z+1)^ceil(nu/q) divides C_nu(z), for every nu>0.       (1)
```

There is no condition for `nu<=0`. This criterion is derived in the actual
source embedding and retains cancellations among all monomials of each
weight; it does not identify the source field with the cover field.

## Classification of every weight class

Put `Z=XY^q` and `sigma=(-1)^q`.

For `nu=-m<=0`, each monomial has `j=q*a+m`, hence
`X^aY^j=Y^m Z^a`. The entire weight part is in `C[Y,Z]`.

For `nu=q*k>0`, `k>=1`, every monomial has `j=q*l`, `a=k+l`; its weight
part is `X^k f(Z)`, and `C_nu(z)=f(z^q)`. By (1),
`(z+1)^k | f(z^q)`. Since `z^q-sigma` has a simple zero at `z=-1`, this is
equivalent to `(Z-sigma)^k | f(Z)`. With

```text
B = X(Z-sigma),
```

the weight part is `B^k g(Z)`.

For `nu=q*k+r>0`, `1<=r<=q-1`, `k>=0`, the monomials have
`j=q*l+(q-r)`, `a=k+l+1`; the weight part is
`X^(k+1)Y^(q-r)f(Z)`, with
`C_nu(z)=z^(q-r)f(z^q)`. The prefactor is nonzero at `z=-1`, and (1) is
equivalent to `(Z-sigma)^(k+1) | f(Z)`. Thus this weight part is
`Y^(q-r) B^(k+1) g(Z)`.

Every polynomial has finitely many weight parts. The three cases prove that
every source polynomial whose chart pullback is regular belongs to
`C[Y,Z,B]`.

## Reverse inclusion and presentation

In chart coordinates,

```text
Y = u^(q+1)c-u,
Z = (u^q c-1)^q,
B = u^(-q)*((u^q c-1)^q-sigma)
  = sum_(j=1)^q binom(q,j)(-1)^(q-j) u^(q*(j-1)) c^j.
```

The last expression is polynomial in `u,c`; all three generators also lie
in `C[X,Y]`. Hence `C[Y,Z,B]` is contained in the source/chart
intersection, proving equality.

They satisfy

```text
Y^q B = Z(Z-sigma),
```

directly from `Z=XY^q` and `B=X(Z-sigma)`. This is the only relation. Indeed,
`R=C[y,z,b]/(y^q b-z(z-sigma))` is a domain: the displayed polynomial is
primitive and linear in `b` over the UFD `C[y,z]`, because
`gcd(y^q,z(z-sigma))=1`. After inverting `y`,
`R[y^-1]=C[y,y^-1,z]`, and the map to `C[X,Y,y^-1]` sends
`y -> Y`, `z -> XY^q`; it is an isomorphism, with inverse `X=z/y^q`.
Localization is injective on the domain `R`, so the unlocalized map is
injective as well. Therefore

```text
C[X,Y] intersect C[u,c] = C[Y,Z,B]
  ~= C[y,z,b]/(y^q b-z(z-(-1)^q)).
```

This is an exact all-degree equality for the specified chart. The proof uses
all weight congruence classes, not a bounded generator search.

## Scope

The computation is conditional on the chart transition itself. It does not
show that an original Keller source admits this chart, does not make `u` a
source coordinate, and does not identify `K_source` with `K_cover`. No
arbitrary bracket-one exclusion, Keller-pair construction, W16 closure, or
JC2 conclusion follows from the ring presentation alone.
