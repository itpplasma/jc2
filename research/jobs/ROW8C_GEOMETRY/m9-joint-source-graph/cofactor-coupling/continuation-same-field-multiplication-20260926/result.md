# Same-field multiplication coupling: exact relation, no cofactor bound

26 September 2026. Consumer `ROW8C_GEOM_CONSUMPTION`. This continuation
extracts the generic multiplication relation forced by the *same* source
field for the two coordinate eliminants. It couples their root pairings, but
its coefficients have no derived valuation control on the full m=9 nodal
cofactor. It is therefore a precise scoped block, not a new m=9 exclusion.

## The graph selects one field isomorphism

Let `S=C[x,y]`, `R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`, and
`J(P,Q)=1`. The horizontal primitivity argument for the primitive source-
coordinate eliminant applies to `y`; applying the same argument with `x,y`
swapped shows that `x` is also primitive. Thus

```text
K(x)=L=K(y),       [K(x):K]=[K(y):K]=mu.
```
Let `E_x(U,V,X)` and `E_y(U,V,Y)` be their monic minimal polynomials over
`K=C(U,V)`, of degree `mu`. In the one unchanged field `L`, there are unique
polynomials `T(X),S(Y) in K[T]` of degree less than `mu` representing
`y=T(x)` and `x=S(y)`. The coupled multiplication relations are

```text
E_y(U,V,T(X)) = 0 mod E_x(U,V,X),
S(T(X)) = X mod E_x(U,V,X),
E_x(U,V,S(Y)) = 0 mod E_y(U,V,Y),
T(S(Y)) = Y mod E_y(U,V,Y).                         (M)
```
These congruences encode the actual generic graph component: they rule out
independent pairings of roots of `E_x` and `E_y`. They are identities in the
function field of every exact Keller source where both coordinates are
primitive. The coefficients of `T,S` are rational functions in `(U,V)`.

## Why (M) does not yet constrain the m=9 cofactor

For an admitted m=9 pair keep the complete source factorization

```text
H=Q^2-P(P+1)^2=product_B h_B,       C_B=H/h_B,
```
on its actual graph. Pull it and (M) to one common resolution of the graph,
the full normalizer, and `H`; retain every actual factor and cofactor, all
retained and missing primes, every exceptional divisor, both node preimages,
and source and target infinity. The reviewed m=9 boundary record includes the
three unramified poles over target infinity in its specified pencil
normalization; the individual boundary maps and local intersections remain
part of the open ledger. The product-rule identity
`dH=sum_B C_B dh_B` pulls back on that same resolution. Relation (M) lives
over the generic target field. No calculation here bounds the poles, zeros,
or specialization behavior of its rational coefficients `T,S` along the
target nodal cubic, at its node fibers, or over infinity. Without that adapter,
(M) only identifies the correct generic sheet pairing; it gives no order for
any `C_B` and no restriction on the complete cofactor divisor. The marginal
eliminants and factor-gradient equations remain necessary and are not
strengthened into an incidence or boundary-budget inequality by (M).

This locates the missing bridge more precisely: it is a source-admitted
valuation/module theorem for the coefficients of the field isomorphism (or an
equivalent normal-extension multiplication class), after specialization to
the complete nodal curve and accounting for every finite prime and infinity
place. Such a theorem is not supplied by generic field generation alone.

## Arbitrary-degree hostile calibration

For every `n>=2`, take the single polynomial automorphism pair

```text
P=x, Q=y+x^n, J=1, mu=1,
E_x=X-U, E_y=Y-V+U^n,
T(X)=V-X^n, S(Y)=U.
```
All four congruences (M) hold exactly. Its full nodal pullback
`H=(y+x^n)^2-x(x+1)^2` is irreducible, so its only actual source factor has
cofactor `1`; the same graph is used throughout. The existing exact sparse
oracle was rerun at `n=19` and passed: it checks `J=1`, the same-graph mixed
determinant, the complete six-term pullback, and both cofactor-gradient rows.
The full pullback is irreducible by the nonsquare discriminant at `x=0`, so
there is exactly one retained affine source prime and its cofactor is `1`; the
source automorphism gives no missing affine prime. Both normalization branches
over the target node belong to this same source factor. For a complete infinity
frame, compactify the source by transporting the target `P²_[U:V:Z]` along this
affine isomorphism. The boundary is the single line `Z=0` on both sides, and
`V²Z-U(U+Z)²=0` meets it only at `[0:1:0]`, with multiplicity three
(restriction to `Z=0` is `-U³`). Thus `div(G)=Gbar-3L∞` on this common
compactification; no boundary component is omitted. The displayed formulas
establish persistence for every `n`, while the oracle is the finite exact
check at degree 19. A capsule-local standard-library sparse-polynomial oracle
`verify_coupling.py` also checked all four congruences (M) exactly at n=19.
This is not an admitted m=9 source and does not falsify a theorem using m=9
chart data. It does show that generic field-isomorphism
coupling by itself can coexist with an irreducible complete pullback and
supplies no forbidden cofactor order.

## Disposition

The same-field multiplication congruences are an exact mixed relation beyond
independent marginal root pairing, and their derivation uses one source field.
Their universal form is tautological at the field level and has no established
m=9 divisor consequence. No source-admitted higher multiplication relation
with controlled specialization, no full cofactor obstruction, and no exact
m=9 finite witness were obtained. This is a precise block at the valuation
adapter, not a claim that higher graph or normal-extension data are trivial.
No m=7 or parent-consumer conclusion follows. Fresh independent Luna review
is required before promotion.
