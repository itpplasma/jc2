# Secant incidence: exact dominance test and remaining obstruction

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Result: genuine narrowing;
the requested line-existence statement is not established.

Let `F=(P,Q): A^2 -> A^2` be the unchanged polynomial Keller pair,
`det DF=kappa != 0`, over `C`. Set

```text
E = {(a,b) in A^2 x A^2 : F(a)=F(b), a != b}.
```

This is the actual unrestricted off-diagonal incidence. Since `F` is etale,
`E` is etale over either source factor and is smooth of pure dimension two
(if nonempty). Its secant morphism
`sigma:E -> G_aff(1,2)` sends `(a,b)` to the affine line through them. The
target also has dimension two. Thus the bound `dim E <= 2` does not prove
that a line lies outside `sigma(E)`.

There is an exact differential criterion. At `(a,b)`, use affine linear
source coordinates in which `b-a=(r,0)`, `r != 0`, and write
`A=DF(a)`, `B=DF(b)`, `C=A^{-1}B`. A tangent vector to `E` is parameterized
by `h=db`, with `da=C h`, because `A da=B db`. In the local line chart
`(slope, intercept)`, the differential of `sigma` has determinant

```text
det(d sigma) = - C_21/r.                                  (1)
```

Indeed, the chord difference varies by `(I-C)h`; its normal component
controls slope, while the normal component of `da` controls intercept.
Their two-row determinant is `r^-1 det(e_2^T(I-C),e_2^T C)=-C_21/r`.
Consequently `sigma` is dominant if and only if some collision pair has
`C_21 != 0` in coordinates adapted to its chord. Equivalently, dominance
occurs exactly when at some collision pair `DF(a)^-1 DF(b)` does not
preserve the chord direction. If that direction is preserved at every
collision pair, the differential has rank at most one everywhere, so
`sigma(E)` has dimension at most one and a line outside its image exists.

The Keller identity gives only `det C=1`; it does not imply `C_21=0`.
No argument from the full polynomial pair has been found that forces
chord-direction preservation at all collisions or otherwise rules out
dominance. Conversely, (1) is only a dominance criterion; it does not
construct a non-dominant secant incidence for a nontrivial Keller pair.
The desired universal line-existence conclusion would give a proper image
for `sigma`, so it must control this unrestricted two-dimensional
incidence, not only its intersection with `V(D_b)`.

This does not infer line injectivity from immersion or degree-one
normalization: a line restriction may have distinct smooth branches meeting
at a target point. For an individual source line, its restriction is
injective precisely when the residual conductor `H(0,t)` in the existing
factorization `phi(P,Q)=sH(s,t)` is a nonzero constant. The preceding
generic separation of the fixed divisor `D_b` does not establish this
condition at the other collision points.

**First unsupported bridge:** ruling out a collision pair for which
`DF(a)^-1 DF(b)` moves the chord direction transversely (the `C_21 != 0`
case). Neither nonzero constant Jacobian nor smoothness/dimension of the
actual fiber product rules that case out. No genus estimate, target
infinity bound, duplicate-image count, or source-to-cover transfer is used.

**Next falsifier:** derive from the full same-pair polynomial equations an
identity forcing `C_21=0` on every component of `E`, or an independent reason
that `sigma` cannot have rank two. A single genuine collision point with
`C_21 != 0` would instead show that the secant map is dominant locally and
falsify this proposed route to an outside line. The algebraic Jacobian
identity alone passes this falsifier: determinant-one matrices can have
`C_21 != 0`, so additional polynomial-pair structure is essential.
