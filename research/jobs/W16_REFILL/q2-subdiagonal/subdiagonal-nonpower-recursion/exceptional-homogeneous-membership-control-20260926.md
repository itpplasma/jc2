# Exceptional homogeneous term survives the next row

26 September 2026. Scoped control for the conditional profile
`q=2,e=1,beta=w^2`, `0<R<d`, `gcd(d,R)>=3`, after `Z=0`. This is not a
full-array solution or a chart-admission result.

## The exceptional root stratum

The factorized next-row equation gives

```text
S = W-(h/k)T = -(k-h)/(2h) U^2 + c rho^(-2/d).
```

For its homogeneous term to be rational, the existing root-valuation argument
leaves only even `d`, `R=d/2`, and one root of multiplicity `d/2`. Translate
that root to `X=0` and write `rho=c0 X^(d/2)`, `c0!=0`. This stratum meets
`gcd(d,R)>=3` when `d>=6`. Then `rho^(-2/d)` is a nonzero scalar multiple of
`X^(-1)`.

Set `U=0`, `T=0`, and `W=chi/X` with arbitrary `chi in C`. This realizes the
homogeneous term with `S=chi/X`. Since `lambda=(d/2)/X`,

```text
d W' + 2 lambda W = -d chi/X^2 + d chi/X^2 = 0,
```

so the exact next Jacobian row holds. The lifted coefficients are

```text
A=B=D=0,
C=aW = alpha*c0^h*chi*X^(p/2-1),   p=dh.
```

Here `p` is even, and `C` is a polynomial. At the only root of `rho`, the
lift bound is `ord_0(W)=-1 >= -p/2`; `T=0` meets its bound. The only nonzero
coefficient in this correction is the monomial
`X^(p/2-1)Y^(p-2)`, whose weight `2(p/2-1)-(p-2)` is zero. Therefore every
positive-weight q=2 membership condition on `C` holds vacuously; the zero
coefficients `A,B,D` satisfy theirs as well. Thus neither polynomial lifting
nor the complete weight-membership predicate forces `chi=0` at this layer.

## Reach and exact boundary

Take just the top terms and this correction:

```text
P=aY^p + alpha*c0^h*chi*X^(p/2-1)Y^(p-2),
Q=bY^s.
```

with `b=gamma*c0^k X^(s/2)`. The top Jacobian coefficient vanishes by the
common-power relation. The only further nonzero candidate coefficient is the
next row at `Y^(p+s-3)`, and the displayed homogeneous equation makes it
zero. There are no other bracket terms in this two-level array. Hence all
Jacobian rows above the constant row vanish, for every `chi`; this array has
`J=0`, so it is not a Keller pair and does not meet `J_0=kappa!=0`.

Both endpoint conditions can also be imposed without affecting this top-row
calculation. Replace the pair by

```text
P = aY^p + alpha*c0^h*chi*X^(p/2-1)Y^(p-2) - kappa*(X^2Y^2-X),
Q = bY^s + Y.
```

The added polynomials satisfy q=2 membership: `X^2Y^2-X` has its single
weight polynomial `z^2-1`, and `Y` has negative weight. They do not change the
top row or the `Y^(p+s-3)` row because `p,s>=12`. Their low coefficients are
`p_0=kappa X`, `p_1=0`, `q_0=0`, `q_1=1`, so the exact constant row is
`J_0=p_0'q_1-p_1q_0'=kappa`. Thus termination, all membership conditions,
the factorized next row, and both endpoints admit arrays with arbitrary `chi`.
The newly added low terms can create nonzero intermediate Jacobian rows; this
control does not cancel or solve those rows. It isolates the remaining work
to their same-array coupling rather than endpoint or membership forcing alone.

This proves a limited but exact obstruction to the proposed discriminator:
polynomial termination, rootwise lift bounds, all positive-weight membership
conditions, the factorized next row, and the two endpoint rows together still
do not determine the integration constant, even after retaining the full
exceptional root multiplicity. To advance to the requested same-array
intersection, one must show that every completion meeting all intervening
Jacobian rows either forces `chi=0` or is impossible. The present control
does not solve those lower rows and proves neither alternative.
No actual admitted chart, source-to-cover field identification, W16, or JC2
conclusion is claimed.
