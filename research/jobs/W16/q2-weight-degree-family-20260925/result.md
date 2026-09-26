# q=2 weight-divisibility exclusion for terminal degree families

25 September 2026. Conditional all-row exclusion for the fixed admitted chart
`q=2,e=1,n=3,beta(w)=w^2`. This extends the reviewed fixed profile to ranges
of the terminal source degrees. It is not an admission theorem.

## Theorem

Assume one unchanged source pair has an actual admitted chart with
`x=w^2`, `c=w^3 y+w^2`, and both source outputs belong to its whole chart
ring `C[u,c]`, `u=w^-1`. Suppose the reviewed source-only terminal reduction
has

```text
p=deg_y(P)=d h,  s=deg_y(Q)=d k,
gcd(h,k)=1, h,k>=2,
lc_y(P)=alpha rho(x)^h, lc_y(Q)=gamma rho(x)^k,
R=deg rho, G=gcd(d,R)>=3.
```

Then the exact q=2 source-chart membership rows are impossible in either of
these cases:

1. `R>d`;
2. `R=d` and `d` is odd.

The source top-row bound also requires `2R<=3d`. Consequently every
terminal profile in the first case that is compatible with the reviewed
source filter lies in

```text
d < R <= floor(3d/2),   gcd(d,R)>=3,
```
and is excluded by chart membership. At the diagonal `R=d`, every odd
`d>=3` profile is excluded. In particular, for `d=R=3`, **all** coprime
`h,k>=2` are excluded, including the whole infinite family
`(h,k)=(m,m+1)`, `m>=2` from the scalar compatibility control.

This is conditional on the exact admitted beta profile `beta=w^2`. It does
not exclude `R<d`, nor `R=d` with even `d`, nor charts with additional beta
terms or different `(q,e)`. It does not establish that any such chart occurs
for an actual Keller source.

## Exact weight condition from all membership rows

For a source polynomial
`F(X,Y)=sum_(a,j) c_(a,j) X^a Y^j` with `deg_Y F=D`, define

```text
C_(nu,F)(z) = sum_(2a-j=nu) c_(a,j) z^j.
```

Under the actual chart substitution,

```text
X=w^2,  Y=w^-3(c-w^2),
X^a Y^j = sum_(ell=0)^j binom(j,ell)(-1)^(j-ell)
                         c^ell w^(2a-j-2ell).
```

The complete q=2 chart membership rows are equivalent to, for every
positive integer `nu`,

```text
(z+1)^M | C_(nu,F)(z),       M=ceil(nu/2).             (1)
```

Indeed, at each fixed `ell`, distinct `nu` give distinct powers
`w^(nu-2ell)`, so terms of different weights cannot cancel. Membership in
`C[w^-1,c]` forbids the positive powers, hence the Taylor coefficients of
`C_(nu,F)(z-1)` of orders `ell=0,...,M-1` vanish, exactly (1).

Every monomial contributing to `C_(nu,F)` has `j congruent nu mod 2`,
so

```text
C_(nu,F)(-z)=(-1)^nu C_(nu,F)(z).
```

If `nu>0`, (1) and this parity identity imply zeros of multiplicity at
least `M` at both `z=-1` and `z=+1`. Thus a nonzero such weight polynomial
must satisfy

```text
deg C_(nu,F) >= 2 ceil(nu/2).                         (2)
```

No source-field/Kummer-field identification is used: `w` is only the
cover/chart parameter, and `K_source=C(w^2,y)` remains a proper subfield of
`K_cover=C(w,y)`.

## Apply the condition to the terminal leading monomials

For `P`, the terminal leading coefficient has degree `hR` in `X`, and its
leading coefficient is nonzero. Therefore the monomial
`X^(hR)Y^(dh)` occurs with nonzero coefficient. It supplies a nonzero
`z^(dh)` coefficient in the weight polynomial with

```text
D_P=dh,   nu_P=2hR-dh=h(2R-d).
```
Thus `deg C_(nu_P,P)=D_P`. Analogously

```text
D_Q=dk,   nu_Q=2kR-dk=k(2R-d),
```
and `deg C_(nu_Q,Q)=D_Q`.

If `R>d`, then both `nu_P>D_P` and `nu_Q>D_Q`, and both weights are
positive. Since `2 ceil(nu/2)>=nu`, (2) contradicts degree `D` for either
output. In fact either output alone suffices.

If `R=d`, then `nu_P=D_P` and `nu_Q=D_Q`. For an odd one of these degrees,
(2) requires degree at least `D+1`, again a contradiction. When `d` is odd,
`gcd(h,k)=1` prevents both `h,k` from being even, so at least one of `dh,dk`
is odd. That output is excluded. When `d` is even, both degrees are even,
and this leading-weight test gives no contradiction.

The source top-row condition from the admitted chart is `2R<=3d`. Combined
with `R>d`, it gives the stated exact range. The source terminal theorem
also requires `gcd(d,R)>=3`; the exclusion applies only to the intersection
of these ranges, with no assumption that every arithmetic profile in that
intersection is realized.

## What remains after this test

For the exact chart `q=2,e=1,beta=w^2`, this argument leaves the terminal
profiles with `R<d`, and the diagonal `R=d` with even `d` (always subject to
`2R<=3d` and `gcd(d,R)>=3`). It uses the leading weight only; lower
coefficient rows, the exact Jacobian, or other actual charts may impose
additional restrictions, but none are claimed here. For `d=R=3`, the
surviving diagonal-even alternative is absent, so all terminal ratio pairs
are eliminated conditionally on this chart's actual admission.

The fixed `(d,R,h,k)=(3,3,2,3)` packet is a special case. The prior scalar
infinite family `(d,R,h,k)=(3,3,m,m+1)` is also covered for every `m>=2`;
its scalar inequalities do not override the exact all-row membership
obstruction.

No graph, queue, PLAN, proof status, or admission predicate is changed.
