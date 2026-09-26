# Unrestricted secant incidence is dominant when collisions exist

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Result: scoped no-go for
proving an outside line by a dimension drop of the unrestricted secant map.
The actual image may still omit exceptional lines; no surjectivity claim is
made.

Keep the unchanged hypothetical polynomial pair
`F=(P,Q): A^2_C -> A^2_C`, `det DF=kappa in C*`, and the full incidence

```text
E = {(a,b): F(a)=F(b), a != b}.
```

If `E` is nonempty, it is smooth and pure of dimension two: the map
`F x F` is etale, and `E` is the inverse image of the diagonal with the
source diagonal removed. Let `sigma:E -> G_aff(1,2)` send a pair to its
joining affine source line. I show every fiber of `sigma` is finite. Since
both source and target have dimension two, this forces `sigma` to be
 dominant. In particular, the generic affine source line is in the secant
image. Thus a proof that the secant image has dimension at most one cannot
follow from the full pair under the stated hypotheses unless `E` is empty.

## A fixed line has finitely many collisions

Fix any affine source line `ell` and an affine parameter `t`. Write
`F|ell = (p(t),q(t))`; its derivative is nowhere the zero vector, since
`DF` is invertible and the line tangent is nonzero. Let `Gamma` be its
reduced image curve and `nu:Gamma_tilde -> Gamma` its normalization. The
map `ell -> Gamma` is finite: its coordinate ring `C[p,q]` contains a
nonconstant polynomial `b(t)`, and `C[t]` is finite over `C[b(t)]`, hence
finite over `C[p,q]`. It therefore factors as a finite dominant morphism
`h:A^1 -> Gamma_tilde` followed by `nu`.

The map `h` is unramified. If `dh` vanished at a point, then the chain rule
would make the derivative of `F|ell = nu o h` vanish there, contrary to
`(p',q') != (0,0)`. A finite unramified morphism of smooth complex curves
is finite etale. For its degree `d`, compactly supported Euler
characteristic gives

```text
1 = chi_c(A^1) = d * chi_c(Gamma_tilde).
```
Both Euler characteristics are integers, so `d=1`. Hence `h` is an
isomorphism onto the normalization. Distinct parameters with the same
`F`-image can therefore occur only where `nu` identifies distinct points.
Those are singular points of `Gamma`, a finite set on an affine curve, and
`nu` has finite fibers. Thus the off-diagonal collision set on `ell` is
finite. This argument uses immersion and normalization but does not infer
that `F|ell` is injective: distinct smooth branches can meet at a node.

## Dimension consequence and limit

For a fixed affine line `ell`, the fiber `sigma^{-1}(ell)` is exactly the
ordered off-diagonal collision pairs lying on `ell`; it is finite by the
preceding argument. If `E` is nonempty, all fibers are finite, so the
fiber-dimension theorem gives `dim closure(sigma(E))=dim E=2`. Therefore
`sigma` is dominant and Chevalley's theorem implies its image contains a
nonempty Zariski-open subset of the affine-line variety. Ordered reversal
and multiple collision pairs on the same line affect fiber cardinalities,
not this dimension conclusion; no image contribution is counted twice.

This does **not** prove `sigma(E)` is the whole line variety. A dominant
constructible image can omit a proper exceptional subset, so the existence
of an outside line remains unresolved. What is ruled out is the proposed
unrestricted-incidence dimension-drop mechanism in the noninjective case:
any such outside line must be exceptional, not obtained by showing the
secant image has dimension below two. The alternative `E=empty` is exactly
the injective case and is not derived here. No genus or target-infinity
bound, chart transfer, or source replacement is used. The actual Keller
source and full off-diagonal pair incidence are retained; the surrounding
complete finite `P,Q` arrays and actual missing-prime data are not altered
or used to infer a new bound.

**Next discriminator:** determine whether the dominant constructible secant
image can omit any affine line under the full polynomial-pair hypotheses,
or derive an independent source-regular restriction on such exceptional
lines. The present result does not settle that question.
