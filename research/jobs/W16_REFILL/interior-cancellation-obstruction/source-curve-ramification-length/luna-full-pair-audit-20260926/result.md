# Full-pair secant incidence audit

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Result: scoped block at the
unrestricted-incidence domination step; the actual outside-line claim is not
proved. This audit uses the unchanged hypothetical polynomial Keller pair
`F=(P,Q): A^2_C -> A^2_C`, `det DF=kappa in C*`, and its complete collision
incidence

```text
E = {(a,b): P(a)=P(b), Q(a)=Q(b), a != b}.
```

No chart, Kummer cover, substitute source, or incomplete prime array enters.

## What follows from the full pair

At every point of `E`, both projections to `A^2` are etale locally: their
differentials are invertible because `DF` is invertible. Thus `E` is smooth
of pure dimension two when nonempty. The secant map
`sigma:E -> G_aff(1,2)` is regular, and both sides have dimension two. This
gives only `dim(im sigma) <= 2`; it does not give a line outside the image.

There is a precise criterion for the missing dimension drop. For a collision
`(a,b)`, choose affine coordinates with `b-a=(r,0)`, `r != 0`, and put
`C=DF(a)^(-1)DF(b)`. A tangent vector to `E` is `(C h,h)`. In the line chart
whose coordinates are slope and intercept, differentiating the chord yields

```text
det(d sigma) = -C_21/r.
```

Hence `sigma` has rank two at this collision exactly when the derivative
transport `DF(a)^(-1)DF(b)` moves the chord direction transversely. If every
collision on every component has `C_21=0`, then `sigma` has rank at most one
and its image closure is proper, proving existence of an affine source line
outside the secants. If `C_21 != 0` at even one collision, the image is
2-dimensional and the proposed outside-line argument fails.

The full same-pair polynomial equations give the collision equalities and
`det C=1`. These do not force `C_21=0`: determinant-one matrices with nonzero
lower-left entry satisfy the Jacobian constraint. The equations also yield
no further identity in this audit that excludes such a collision. This is the
first unsupported bridge; replacing it by the fixed-divisor slice is invalid,
since that slice has dimension at most one while `E` may have dimension two.

## Image multiplicities and exact scope

The map uses ordered pairs. Reversing `(a,b)` does not create a second
geometric secant line, and several distinct pairs may map to the same line.
Neither fact changes the rank criterion or the dimension upper bound. For a
line `ell`, membership in `im(sigma)` means there is at least one distinct
same-image pair on `ell`; it does not assert that every point of `ell` lies in
a multiple fiber. No collision is counted as ramification, and no coincident
image is assigned a multiplicity contribution here.

The established result is conditional: if full-pair structure forces
`C_21=0` on all of `E`, an outside line follows. What is not established is
that condition, its alternative, or any universal line avoiding `im(sigma)`.
This preserves the unchanged Keller pair over `C`, the actual affine source,
and all complete arrays/missing-prime data in its ambient W16 carrier; no
q=1-to-q>1 or source-to-cover transfer is made. No genus or target-infinity
bound is invoked.

**Next discriminator:** derive an identity from the full same-pair equations
that makes `C_21` vanish identically on each component, or prove another
rank/dimension constraint for `sigma`. Alternatively, an exact admissible
Keller pair and a collision with `C_21 != 0` would show local dominance, but
would not itself settle the universal JC2 question. Until one of these
inputs exists, the request to derive an outside line from the unrestricted
incidence is blocked at this precise bridge.
