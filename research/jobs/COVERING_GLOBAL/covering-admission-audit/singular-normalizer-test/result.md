# Singular normalizer test: cusp and two prime labels

**Disposition: scoped no-go.** The conditional “(3,2)” and “(2,1)” prime data, even together with the étale open source, do not force the finite normalizer to be singular over the cusp of `D` or over `D intersect D'`. No specialized (F3) identity follows from these data alone.

## What the data say

The R4 carrier ledger records complete image support `D union D'`, missing normalizer primes `E` and `E'`, with generic `(e_E,f_E)=(3,2)` and `(e_E',f_E')=(2,1)`, and a cusp on `D`. The source `X=A2` is étale over the target and is the open subset of the finite normalizer `Y` supplied by Zariski Main. These facts fix generic divisorial indices/residue degrees and the open-source property. They do not state that the cusp lies in the image of `E`, that either prime passes through a singular point of `Y`, or how `E`, `E'`, and other boundary branches meet there.

A cusp in the image curve is compatible with a smooth normalizer: a finite map from a smooth curve can parametrize a cusp, while the ambient finite surface can be smooth at that curve point. Likewise, a crossing of image curves does not force the finite source surface to be singular above the crossing. Étaleness applies on `X`; it imposes no smoothness at points of `Y\\X`. These are compatibility observations, not constructions of a Keller carrier.

## Why (F3) cannot be specialized

On a resolved same-source model, the full identity is

```text
R_q = K_(W/P2_source) - 3 p^*H_s + 3 q^*H_t,
```

where `R_q` is the full effective divisor of `det(dq)`. For a curve mapping to an affine target curve, its coefficient is `e-1`; for a curve contracted to a point, its coefficient is its actual local Jacobian order, not `e-1`. Components over target infinity retain the `-3 q^*H_t` contribution. Thus the labels give coefficients `2` on the strict transform of `E` and `1` on that of `E'` only if these are the relevant affine-curve components on this resolved carrier. They give no coefficient for exceptional curves contracted to points, no intersection or attachment data, and no infinity-boundary contributions. The full divisor identity cannot be reduced to a singularity contradiction or a carrier-specific equality without that missing geometry.

The missing premise is a single actual source-derived carrier identifying the location and local branches over the cusp and `D intersect D'`, together with its resolution graph, all strict and exceptional components, their maps (including contractions and infinity), local Jacobian orders, and intersections/attachments. The current conditional carrier ledger is not such an admitted actual Keller source. The general actual-source resolution in `source-geometry-imports/singular-resolution/result.md` supplies the universal identity and bookkeeping convention, but explicitly leaves this singular-carrier adapter open.

This is a limitation of the supplied data, not a claim that no such singular carrier exists. No exceptional divisor is counted as a finite-normalizer prime, and no closure or parent status is implied.
