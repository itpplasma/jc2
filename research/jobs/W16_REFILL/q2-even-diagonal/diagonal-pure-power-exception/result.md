# q=2 even-diagonal pure-power exception: membership removes nonzero Z

25 September 2026. This is conditional on the exact admitted chart
`q=2,e=1,beta(w)=w^2` and the terminal source profile in the cited reviewed
q=2 results. It resolves only the `R=d` even diagonal branch of the first
subleading equation. It supplies no chart-admission theorem or JC2 conclusion.

## Setup and marked coordinate

Let `d>=4` be even, `h,k>=2` with `gcd(h,k)=1`, and set
`p=dh`, `s=dk`. Suppose the same source polynomials have

```text
P=a(X)Y^p + A(X)Y^(p-1) + ...,
Q=b(X)Y^s + B(X)Y^(s-1) + ...,
a=alpha*rho^h, b=gamma*rho^k,
rho=c0*(X-xi)^d,
alpha*gamma*c0 != 0.
```

Keep the marked root `xi` fixed and write `t=X-xi` only as notation. This
is not a source-coordinate translation. Then

```text
a=a0*t^p, b=b0*t^s,  a0=alpha*c0^h != 0, b0=gamma*c0^k != 0.
```

Let `U=A/a`, `V=B/b`, and `Z=kU-hV`, as in the reviewed subleading-J
calculation. Its exact ODE is

```text
d Z' + (rho'/rho) Z = 0.
```

Since `rho'/rho=d/t`, this is `(t Z)'=0`; its complete rational solution is

```text
Z=C/t,  C in C.
```
The exceptional branch under investigation is `C != 0`.

## The next two exact source-Jacobian rows

For completeness, write the next coefficients as

```text
P=a*(Y^p + U*Y^(p-1) + U2*Y^(p-2) + U3*Y^(p-3) + ...),
Q=b*(Y^s + V*Y^(s-1) + V2*Y^(s-2) + V3*Y^(s-3) + ...).
```

Here `U_i,V_i` are rational functions in `X`; the actual coefficient
polynomials are `a*U_i,b*V_i`. From the coefficient of
`Y^(p+s-r-1)` in `P_X Q_Y-P_Y Q_X`, the exact row is

```text
sum_(i+j=r) [ ((i*s-j*p)/t)*U_i*V_j
              +(s-j)*U_i'*V_j -(p-i)*U_i*V_j' ] = 0,
U0=V0=1.
```
For `r=2` this gives

```text
s*U2' + 2*s*U2/t - p*V2' - 2*p*V2/t
 +(s-p)*U*V/t +(s-1)*U'*V -(p-1)*U*V' = 0.       (J2)
```
For `r=3` it gives

```text
s*U3' + 3*s*U3/t - p*V3' - 3*p*V3/t
 +(2*s-p)*U2*V/t +(s-1)*U2'*V -(p-2)*U2*V'
 +(s-2*p)*U*V2/t +(s-2)*U'*V2 -(p-1)*U*V2' = 0. (J3)
```
The full exceptional solution is inserted into these same-pair equations by
substituting, throughout both rows,

```text
V = (k*U-C/t)/h,
V' = (k*U' + C/t^2)/h.
```
These are source-Jacobian rows; no cover-field identification is used.

## Literal membership rules make C nonzero impossible

The exact q=2 all-row membership theorem says that for each positive weight
`nu`, the weight polynomial `C_(nu,F)(z)` is divisible by
`(z+1)^ceil(nu/2)` and satisfies
`C_(nu,F)(-z)=(-1)^nu*C_(nu,F)(z)`. Consequently any nonzero weight
polynomial has degree at least `2*ceil(nu/2)`.

Apply this to the coefficient `A(X)` of `Y^(p-1)`. Since `p` is even,
`p-1` is odd. If `A` had degree at least `p-1`, a nonzero top monomial
`X^m Y^(p-1)`, `m>=p-1`, contributes a nonzero coefficient at weight
`nu=2m-(p-1)>=p-1`. The required weight-polynomial degree is at least
`2*ceil(nu/2)>=p`, while its `Y`-degree is at most `p-1`, impossible.
Therefore `deg A<=p-2` (with `A=0` allowed). The identical argument for
even `s` gives `deg B<=s-2`.

As `deg a=p` and `deg b=s`, these literal membership bounds imply, at
infinity in the original marked `X` coordinate,

```text
U=A/a = O(X^(-2)),       V=B/b = O(X^(-2)),
Z=kU-hV = O(X^(-2)).
```
But the complete nonzero ODE solution is `C/(X-xi)`, whose leading term
at infinity is `C/X`. Thus `Z=O(X^(-2))` forces `C=0`, contradicting the
nonzero branch. This compares orders at infinity and does not move or erase
`xi`.

So no first-subleading coefficient pair in the pure-power diagonal branch
can simultaneously satisfy the exact q=2 membership rows and have `Z!=0`.
The `Z=0` branch remains possible and is exactly the previously recorded
relation `B=(k*b/(h*a))*A`; this result does not eliminate that branch.

## Relation to J2 and J3; exact scope

Equations (J2) and (J3) above show where the exceptional solution would enter
the next two Jacobian rows. However, the joint system consisting of `C!=0`,
that solution, and literal membership is already empty before imposing
(J2) or (J3). Hence these later rows cannot restore the exceptional branch;
no claims about whether they eliminate further `Z=0` arrays are made.

The argument is conditional on the reviewed q=2 chart and terminal
source-degree hypotheses. It does not establish an actual chart realization,
a full Keller pair, q=2 admission, W16 closure, or JC2. The fields remain
distinct: `K_source=C(w^2,y) subsetneq C(w,y)=K_cover`.
