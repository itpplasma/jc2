# W16 q>1 source/chart intersection and Jacobian

25 September 2026. `AUTHOR-DERIVATION / CONDITIONAL`. Inputs are frozen in
`freeze.json` at dispatch base `13e9475e0559624a7f0b8c7684cb8c14caa5e6a9`. This is a
scoped q>1 chart calculation; it is not a W16 promotion or a JC2 conclusion.

## Claim and admitted scope

Let an actual plane Keller pair have source ring `S=C[x,y]`, Jacobian
`Jac_(x,y)(P,Q)=kappa in C*`, and an actual missing prime `M` in its finite
normalization. Use the singular-normalizer adapter only under its stated
source hypotheses: `V=X union M` is connected, affine and normal with
`M_red=A1`, and the characteristic-zero BGV normalized Kummer base change
supplies the whole retained chart. The current Luna review gives this adapter
`REPAIR (then PASS WITH SCOPE)`: for a standalone application its three repairs
must be retained (a source coordinate with negative M-valuation exists, an
interior beta coefficient is recorded before defining its stabilizer, and
the `g<=e-1` bound is restricted to `g>=2`). No smoothness of `V` is assumed.

For its selected source coordinates, write `q>=2` for the pole order,
`e>=1` for the original normal ramification index, `n=q+e`, and
`beta(w)=sum_k b_k w^k in w C[w]`. On the Kummer source and retained chart
the transition is

```text
x = w^q,                 u = w^(-1),
c = w^n y + beta(w),      y = w^(-n)(c-beta(w)).
```

Keep the two fields distinct:

```text
K_source = C(x,y)=C(w^q,y)  subsetneq  K_cover=C(w,y)=C(u,c),
[K_cover:K_source]=q,
S_cover=C[w,y],             T=C[u,c]=C[w^(-1),c].
```

The full deck group `mu_q` acts on `(w,y)` by `(w,y)->(zeta*w,y)` and
`S_cover^(mu_q)=C[w^q,y]`, the image of the original source ring. It need not
preserve the selected chart `T`; only the stabilizer of its retained boundary
component acts by regular automorphisms on that chart.

## Exact two-chart intersections

First take the genuine same-field overlap on the Kummer cover,
`I_cover=S_cover intersect T` inside `K_cover`. For a chart polynomial
`G(u,c)=sum_(j=0)^d p_j(u)c^j`, direct substitution gives

```text
G(w^(-1), w^n y+beta(w)) = sum_(ell=0)^d a_ell(w)y^ell,
a_ell(w) = w^(n*ell) * sum_(j=ell)^d binom(j,ell)
                                  p_j(w^(-1))*beta(w)^(j-ell).
```

Thus the exact cover overlap is

```text
I_cover = {G in C[u,c] : a_ell(w) in C[w] for every 0<=ell<=d}.
```

This is necessary and sufficient because the displayed `y`-coefficients are
unique Laurent polynomials. It retains every coefficient of the actual beta,
including terms of degree above `n`; it makes no beta normalization.

The actual source/chart intersection is the smaller ring

```text
Phi_q:S -> K_cover,  F(X,Y) |-> F(w^q, w^(-n)(c-beta(w))),
I_source = Phi_q(S) intersect T
          = I_cover intersect S_cover^(mu_q)
```

inside `K_cover`. Here the invariant condition is on the source-side
polynomial in `(w,y)`, not an assumption that `mu_q` acts on all of `T`.
There is also the following direct source-coefficient predicate, which can be
used without first finding generators of `I_cover`. For
`F(X,Y)=sum_(j=0)^d f_j(X)Y^j in C[X,Y]`, set

```text
J_ell,F(w) = sum_(j=ell)^d binom(j,ell) f_j(w^q)
             * (-beta(w))^(j-ell) * w^(n*(d-j)),   0<=ell<=d.
```

Each `J_ell,F` is an ordinary polynomial in `w`. The coefficient of `c^ell`
before factoring is

```text
sum_(j=ell)^d binom(j,ell) f_j(w^q)(-beta(w))^(j-ell) w^(-n*j).
```

Factoring the common denominator `w^(n*d)` gives the expansion

```text
F(w^q, w^(-n)(c-beta(w)))
       = sum_(ell=0)^d c^ell * w^(-n*d) * J_ell,F(w).
```

Consequently the exact original-source intersection is

```text
I_source = {F(w^q,w^(-n)(c-beta(w))) : F in C[X,Y],
             deg_w J_ell,F <= n*d for every 0<=ell<=d},
```

The zero polynomial is included vacuously; a zero `J_ell,F` has degree
`-infinity`. This is an all-degree
criterion: it checks every chart coefficient, and cancellations inside each
`J_ell,F` are retained. It is derived here from the q>1 source map; no q=1
same-field membership theorem is used.

The invariant condition is essential. For example `u^q` is fixed by the
stabilizer and lies in `T intersect K_source`, but it is not in `image(S)`:
it is `1/x`. Thus neither the stabilizer-invariants `T^H` nor
`T intersect K_source` can replace `I_source`. In particular `u` is not in
`K_source` for q>1, while `u^q=1/x` is in that field.

## Transformed Jacobian and the two ramification loci

On the dense overlap, differentiating the actual source transition yields

```text
dx wedge dy = -q*u^(n-q-1) du wedge dc
            = -q*u^(e-1) du wedge dc.
```

For `A=P o lambda` and `B=Q o lambda`, the actual whole-chart morphism gives
`A,B in T`; the original Keller identity therefore gives the polynomial
identity

```text
Jac_(u,c)(A,B) = -q*kappa*u^(e-1).
Jac_(c,u)(A,B) =  q*kappa*u^(e-1).
```

In particular `A,B in I_source`, and their source-coefficient predicates
above hold for every `ell`. The exponent `e-1` is the normal different from
the original finite normalization at `M`; the coefficient `q` comes from
the selected source coordinate and the chart order.

The Kummer cover itself is
`rho_q:A2_(w,y)->A2_(x,y)`, `(w,y)->(w^q,y)`, with
`Jac_(w,y)(x,y)=q*w^(q-1)`. For q>1 it is ramified to index q along the
actual source line `w=0` over `x=0`. That line is outside this retained chart:
on `u!=0` the chart lies over `x!=0`, and `u=0` maps to `M`. Equivalently,
the chart-to-cover transition has determinant `-u^(n-2)` and the cover-to-
source determinant is `q*u^(-(q-1))`; their product is
`-q*u^(e-1)`. This factorization prevents the source-line ramification from
being confused with the retained-boundary exponent. Even if `e=1` makes
`(A,B)` a constant-Jacobian polynomial pair on this cover chart, the chart
does not identify the original source with a polynomially equivalent source,
and no inverse or source-coordinate identity descends from it.

## Stabilizer and isolated singular point

The repaired singular-chart adapter records an interior nonzero coefficient
`b_k` with `1<=k<n`. Set

```text
g = gcd(q, {n-k : b_k != 0}).
```

The stabilizer of the retained component has order `g`. Generic etaleness in
the normal direction forces `gcd(g,n)=1`; since `g|q` and `n=q+e`, also
`gcd(g,e)=1`. In coordinates `(u,c)` its action is

```text
(u,c) -> (epsilon*u, epsilon^(-e)*c), epsilon^g=1.
```

For `g=1` this quotient stabilizer is trivial. For `g>1`, the only point of
the chart fixed by a nonidentity stabilizer element is `(u,c)=(0,0)`, so the
quotient singularity is isolated and has type `1/g(1,-e mod g)`. On the
retained line `u=0`, the map to `M` has tangential degree `g`; it is etale
away from `c=0` and can ramify at the image of this isolated point. Thus the
normal cover chart is smooth even when its image `V` has this quotient
singularity. It is not valid to replace the actual source by the quotient
chart or to discard the point `c=0`.

For completeness, since `A,B` descend from `V`, their chart monomials are
`H`-invariant. The exact-J invariant-monomial argument then gives `e>=g+1`
when `g>1`. A nonzero `c^0` term of the Jacobian must pair, up to swapping
`A,B`, a pure-`u` monomial `u^r` with a linear-`c` monomial `u^(r')c`, with
`r+r'=e`. Invariance gives `g|r` and `r' = e (mod g)`; both exponents are
positive, so `r>=g` and `r'>=1`. This bound is not strict for `g=1`
(notably `g=e=1` is allowed). No residue-degree-one assumption is used.

## Consumer, first gap, and falsifier

**Consumer:** `W16_SCOPE_ASSEMBLY`.

**First gap:** the exact predicates on `P,Q` plus
`Jac_(u,c)(A,B)=-q*kappa*u^(e-1)` do not yet imply that `u` is integral over
the literal `C[A,B]`. No source-wide q>1 coverage or inverse composition is
proved here. If a separate consumer establishes that literal integrality,
then `u^q` is integral over the normal ring `image(S)` and lies in its
fraction field; normality would force `1/x` into `S`, a contradiction. This
uses `u^q`, not `u`, and preserves the q>1 field distinction.

**Predicate-level falsifier:** for a proposed source polynomial `F`, one
coefficient index `ell` with `deg_w J_ell,F>n*d` falsifies membership of its
pullback in `T`; conversely, any claimed membership for which the direct
substitution has a positive power of `w` contradicts the displayed exact
criterion. For an actual Keller pair, either output failing its criterion,
or a direct chain-rule computation disagreeing with the displayed Jacobian,
falsifies that chart application. The quotient part is falsified by an
admitted chart whose stabilizer fails `gcd(g,e)=1` or has a nonisolated fixed
locus while retaining the stated generic-etale and exact-J hypotheses.

**Output / return condition:** this result and `freeze.json` are the owned
artifact. Return the scoped q>1 identity and the stated first gap to the W16
lead; any continuation must establish a new full-polynomial implication from
these q>1 predicates, not transfer the q=1 membership or admission result.
