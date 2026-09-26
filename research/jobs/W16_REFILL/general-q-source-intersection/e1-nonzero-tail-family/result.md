# Exact nonzero-tail intersection for q >= 3, e = 1

26 September 2026. Conditional algebra calculation in the chart embedding
`X=u^(-q)`, `Y=u*(u^q*c-a(X))`, where `a(T) in C[T]`, `a(0)=1`, and
`m=deg(a)>=1`. This proves the candidate formula in both directions. It
does not establish chart admission or a source-wide conclusion.

## Result

Put

```text
H(X)=(-1)^q*(a(X)^q-1)/X in C[X],
F=Y^q-H(X),
nu=(q-1)*m-2.
```

Then

```text
I_beta = C[F]  if (q,m)=(3,1),
I_beta = C      otherwise.
```

In particular there is no missing tail-degree exception. The candidate
`F` is regular in the exceptional case; outside it only constants in
`C[X,Y]` are regular in the chart ring.

## Exact cancellation criterion

Set `t=X=u^(-q)` and `D=t^(-1)c-a(t)`, so `Y=uD`. Direct expansion gives

```text
F = (-1)^q*t^(-1)
    + sum_(k=1)^q binom(q,k)*(-1)^(q-k)*a(t)^(q-k)*c^k*t^(-k-1).
```

The `k=0` term of `Y^q=t^(-1)(t^(-1)c-a(t))^q` has canceled against
`H(t)`. The `k=1` term has largest t-exponent
`nu=(q-1)m-2` and coefficient
`q*(-1)^(q-1)*lambda^(q-1)*c`, where `lambda` is the leading coefficient
of `a`. For `k>=2`, the exponent is at most
`(q-k)m-k-1 < nu`; the remaining `k=0` term has exponent `-1`.
For every `q>=3,m>=1`, `nu>=0`, with equality exactly at `(3,1)`.
Thus `deg_t(F)=nu` in `C[c][t,t^(-1)]` and its leading coefficient is
nonzero.

Every source polynomial has a unique expression

```text
P = sum_(epsilon=0)^(q-1) Y^epsilon*A_epsilon(X,F),
                 A_epsilon in C[X,F].                 (1)
```

Indeed, `Y^q=F+H(X)` gives the reduction to (1). For uniqueness, the map
`C[X,F,Y]/(Y^q-F-H(X)) -> C[X,Y]`, fixing `X,Y` and sending
`F -> Y^q-H(X)`, is an isomorphism; the quotient is free over `C[X,F]`
with basis `1,Y,...,Y^(q-1)`. This also proves that the displayed direct
sum is not an assumed normal form.

For nonzero `A=sum a_(ij) X^i F^j`, the exact degree is

```text
deg_t A = max_(a_(ij)!=0) (i+nu*j).                    (2)
```

At the maximal weight, terms with distinct `j` have leading coefficients
`a_(ij)*kappa^j*c^j`, where `kappa=q*(-1)^(q-1)*lambda^(q-1) != 0`;
these distinct powers of `c` cannot cancel. For a fixed weight and `j`,
`i` is fixed. This proves (2), including the `nu=0` case.

The chart image of the epsilon term in (1) is
`u^epsilon*D^epsilon*A(t,F)`. Distinct epsilon occupy distinct Laurent
exponent classes modulo `q`, so terms from different epsilon cannot
cancel. If `epsilon>0` and `A!=0`, its t-degree is
`epsilon*m+deg_t(A)>0`: the leading coefficient of `D^epsilon` is
`(-lambda)^epsilon`, and `deg_t(A)>=0` by (2). The resulting leading
Laurent power is `u^(epsilon-q*(epsilon*m+deg_t(A)))`, which is negative
since its t-degree is a positive integer and `epsilon<q`. Hence no
nonzero epsilon component is regular. For epsilon zero, regularity is
exactly `deg_t(A)<=0`.

This is the all-residue-class criterion: in the unique decomposition (1),
regularity holds iff `A_epsilon=0` for `epsilon>0` and every monomial
`X^i F^j` appearing in `A_0` satisfies `i+nu*j<=0`. Since `i,j>=0`, if
`nu>0` this leaves only constants. If `nu=0`, it leaves precisely
`C[F]`. As `nu=0` iff `(q,m)=(3,1)`, the claimed membership test follows.

For the reverse inclusion, constants are always regular. When `nu=0`,
the expansion above has no positive t-exponent, so `F in C[u,c]`; thus
`C[F]` lies in both rings. This proves equality in both cases.

## Boundaries and scope

The hostile q=2,m=1 control has `nu=(q-1)m-2=-1`; the leading degree of
`F` is negative, allowing `F` to lower the degree of positive powers of
`X`. Accordingly the reviewed ring is the larger `C[F,FY,FY^2]`, not
covered by the nonnegative-degree argument here. Its reviewed
Jacobian-exclusion conclusion remains distinct and is preserved.

The m=0 pure-beta orbit also violates the key `m>=1` premise: `D` then
has no positive t-degree. Its separately reviewed all-degree ring is
`C[Y,Z,B]`, `Z=XY^q`, `B=X*(Z-(-1)^q)`, with
`Y^q B=Z*(Z-(-1)^q)`. The present proof neither substitutes for nor
changes that result.

All claims concern only the specified conditional chart family and the
intersection in `C(u,c)`. No chart admission, source-coordinate claim,
source-wide coverage, Keller-pair construction or exclusion, W16 closure,
or JC2 conclusion follows.
