# Same-source power-basis discriminant relation does not close the m=9 cofactor ledger

**Disposition: genuine narrowing, with a precise remaining block.** The common
source field gives an exact higher multiplication / normal-extension identity:
the discriminants of the two primitive-coordinate power bases differ by the
square of their change-of-basis determinant. It applies to an admitted m=9
source and records more than independent marginal root pairings. However, the
m=9 inputs give no valuation of that determinant or either discriminant along
the nodal target curve or its infinity places. Consequently this identity does
not constrain the complete actual cofactor divisor or the forbidden-edge
incidence budget.

## Source-field identity

Let `S=C[x,y]`, `A=C[P,Q]`, `K=Frac(A)`, `L=Frac(S)`, and assume the exact
source condition `J(P,Q)=1`. Put `mu=[L:K]`. Both `x` and `y` are primitive
over `K` in the dispatched setup. In the *same* field `L=K(x)=K(y)`, write

```text
y=T(x),  x=S0(y),  deg(T),deg(S0)<mu,
```

and let `E_x` and `E_y` be their monic minimal polynomials. Let `C` be the
`mu` by `mu` matrix whose column `j` is the coefficient vector of `T(X)^j
mod E_x(X)` in the basis `1,X,...,X^(mu-1)`, for `j=0,...,mu-1`. Multiplication
by `T(x)` has characteristic polynomial `E_y`; its powers give precisely the
power basis `1,y,...,y^(mu-1)`. The discriminant of a basis is the determinant
of its trace-pairing matrix. Changing from the `x`-power basis to the `y`-power
basis therefore gives the exact identity in `K`:

```text
Disc(E_y) = det(C)^2 Disc(E_x).                         (D)
```

Equivalently, at every target prime valuation `v` where these rational
functions are defined,

```text
v(Disc(E_y)) - v(Disc(E_x)) = 2 v(det(C)).
```

This is a normal-extension multiplication relation of the one actual graph
component. It follows from the multiplication table, so it neither pairs
coordinate roots independently nor replaces the source by two unrelated
extensions. Unlike the first differential identities, it is genuinely a
power-basis / trace-form statement.

## Failure of the cofactor adapter

For an admitted m=9 source retain `H=Q^2-P(P+1)^2=product_B h_B` with every
actual factor and `C_B=H/h_B`. On the common graph/normalizer resolution, (D)
may be pulled back as a rational-function identity. But its terms are
valuations of target-field discriminant functions and `det(C)`. None of the
reviewed m=9 records identifies `det(C)` with any `C_B`, bounds its order on
the nodal curve, or gives its local order at the node preimages, the retained
and missing primes, exceptional divisors, or source/target infinity. Thus (D)
adds a common-field relation but no numerical or signed term to the complete
cofactor budget.

The exact missing implication is

```text
(D) plus the admitted m=9 chart/source equations
  -> a bound or fixed order for det(C), Disc(E_x), Disc(E_y)
     on every relevant finite and infinite place
  -> an independent complete cofactor boundary budget or forbidden actual edge.
```
The first arrow is not among the dispatched hypotheses or reviewed results.
Without it, taking valuations of (D) only restates an unknown difference as
twice another unknown. In particular, neither the exact derivative identities
nor the full product rule `dH=sum_B C_B dh_B` supplies those discriminant
orders. The available source ledger fixes the order-three terms at the two
marked primes and retains all other finite intersections plus infinity; it
does not assign the additional terms needed to use (D).

This is a limit of the present adapter, not evidence that higher multiplication
classes are trivial. A useful next input would be a source-derived integrality
or pole bound for the change-of-basis determinant `det(C)` in the actual m=9
carrier, together with its compatibility at all boundary places. The generic
field isomorphism alone supplies none.

**Scope:** one common-field higher multiplication identity and its exact
valuation gap. No actual m=9 source witness, source-specific cofactor bound,
forbidden-edge relation, m=9 exclusion, m=7 result, or parent-consumer
promotion is claimed. Decisive mathematics requires fresh independent review.
