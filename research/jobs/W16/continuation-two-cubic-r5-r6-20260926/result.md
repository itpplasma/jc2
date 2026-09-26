# Two-cubic R5 threshold and R6 boundary at the cubic root order

26 September 2026. Coefficient-carrier result for the selected q-chart 1
profile `h=2,k=5`, `d=2n>=4`, over characteristic zero. For cap-compatible
same-array data, R5 forces `ord_r(A1)>=3n` at each marked root. At equality,
R5 itself is regular. R6 imposes an exact cubic jet condition on arbitrary
`A2`; the two top membership caps leave enough freedom to satisfy it at both
roots. This is a coefficient statement only.

## Frozen carrier and applicability control

Use `R=(s-a)^3(s-b)^3`, `a!=b`, `A0=alpha*R^(2n)`,
`B0=beta*R^(5n)`, `p=4n`, `q=10n`, `D=14n-2`, with nonzero constants and
`beta^2=lambda*alpha^5`. Coefficients `Ai,Bi` are polynomials in the same
array, and the power identity is `B^2-lambda*A^5=z^D*G`. Since `D>=26`, R1
through R6 are the unshifted binomial rows of

```text
B/B0=(1 + sum_(i>=1) x_i z^i)^(5/2),  x_i=A_i/A0.
```

The reviewed R5 packet proves failure for its one first-jet family
`nu=ceil(9n/4)<3n`; it explicitly leaves other orders open. The R4 control
only excludes `nu<9n/4`, and the hostile top-membership control only rules
out `A2=0`. Here the argument uses arbitrary polynomial `A1` and `Ai`; it
does not transfer those family-specific failures. The queue scopes this
profile as a conditional q=1 coefficient carrier and keeps source admission
separate. No source/chart hypothesis is used or inferred.

## R5: a universal necessary order

At either marked root `r`, write `nu=ord_r(A1)` and
`ord_r(A0)=ord_r(B0)=6n,15n`. For all `i>=2`, polynomiality gives
`ord_r(x_i)>=-6n`, while `ord_r(x_1)=nu-6n`. In the degree-five binomial
coefficient the pure term is

```text
(3/256)*x1^5,       ord_r(B0*x1^5)=5*nu-15n.
```

Every other degree-five monomial has strictly larger order when `nu<3n`.
The gaps above the pure term, in order for
`x1^3*x2, x1*x2^2, x1^2*x3, x2*x3, x1*x4, x5`, are bounded below by

```text
6n-2nu, 12n-4nu, 12n-3nu, 18n-5nu, 18n-4nu, 24n-5nu,
```

all positive for `nu<3n`. Thus the nonzero pure term cannot cancel. If
`nu<3n`, its order `5nu-15n` is negative, so the forced `B5` is not a
polynomial. Hence any same-array polynomial R1-R5 prefix has
`nu_r>=3n` at each marked root. This implication uses no A2 membership or
J2 hypothesis; in particular it applies to every cap-compatible first jet.

At `nu=3n`, the same six gaps are nonnegative, and the pure term has order
zero after multiplication by B0. R5 then has no pole and yields no further
boundary condition.

## R6: exact boundary condition at `nu_r=3n`

Assume `ord_r(A1)=3n`. Then `x1` has exact pole order `3n`, `x2` has pole
order at most `6n`, and

```text
y = x2/x1^2 = A0*A2/A1^2
```

is a regular germ at `r`. In the degree-six binomial coefficient, the only
monomials that can have order below `-15n` (and therefore produce a pole
after multiplication by B0) are `x1^6, x1^4*x2, x1^2*x2^2, x2^3`. Their exact
sum is

```text
x1^6*f(y),
f(y) = -5/1024 + (15/256)y - (15/64)y^2 + (5/16)y^3
     = (5/1024)*(4*y - 1)^3.
```

Every other degree-six monomial, after multiplication by B0, has order at
least zero for arbitrary polynomial A3,...,A6. Since
`ord_r(B0*x1^6)=-3n`, the exact R6 polynomiality condition at this root is

```text
ord_r(f(y)) >= 3n.
```

The cubic has a triple root, so this is equivalently

```text
y == 1/4  mod (s-r)^n,
ord_r(A0*A2-(1/4)*A1^2) >= 7n.
```

This retains arbitrary A2 rather than setting it to zero; the same residue
`1/4` is required at both marked roots.

## Both top membership caps remain compatible

Under the reviewed exact top-cap locus, the two highest coefficients of A2
are forced by the P row, while all lower coefficients form an arbitrary
`C(s)` of degree at most `12n-6`. With

```text
K_P=s^4*A2-(p-1)s^2*A1+p(p-1)/2*A0,
K_Q=s^4*B2-(q-1)s^2*B1+q(q-1)/2*B0,
B1=(5/2)(beta/alpha)R^(3n)A1,
B2=(5/2)(beta/alpha)R^(3n)A2
   +(15/8)(beta/alpha^2)R^n*A1^2,
```

the reviewed top-coefficient calculation gives `deg(K_P)<=3p-2` and
`deg(K_Q)<=3q-2` for every such C; the Q cancellations depend only on the
two forced top coefficients, not on the lower coefficients. The R6 boundary
asks for a prescribed n-jet of A2 at each of a,b. Polynomial interpolation
with multiplicity n at two distinct points is surjective for polynomials
of degree at most `12n-6`, since `12n-6 >= 2n-1`. Thus the free C can meet both local jet conditions while
preserving the two forced top coefficients and both membership caps. This
shows the R6 boundary is a genuine restriction on A2 but is not empty by
itself under the two top caps.

## Scope

The result proves a universal R5 necessary condition and an exact R6
boundary at roots with `nu=3n`. It does not classify R6 when `nu>3n`, couple
these local congruences to J2 or later rows, construct a full finite array,
or establish chart/source admission, W16, or JC2. The exact coefficient
verifier checks the degree-five and degree-six binomial expansions and the
cubic boundary polynomial; the valuation and interpolation arguments above
are the uniform proofs.
