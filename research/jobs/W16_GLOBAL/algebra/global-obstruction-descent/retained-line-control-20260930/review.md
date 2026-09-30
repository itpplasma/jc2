# Independent Luna/MAX review: retained-line Laurent control

## Verdict

**PASS WITH SCOPE.** This is a valid exact no-go for the weakened structural consumer that omits the whole-polynomial-source condition. It is not a counterexample to the source-flow theorem under `S=C[x,y]`, not an admitted actual reciprocal chart from such a source, and not a U3 or JC2 result.

Requested review setting: **gpt-6-luna, MAX**. Serving identity was not independently queried.

## Independent reconstruction

Let `P=u+c^2`, `Q=uc+(2/3)c^3`. The Jacobian in `(u,c)` is `u`, so the pair is dominant and `P,Q` are algebraically independent. The identity `c^3-3Pc+3Q=0` and `u=P-c^2` give `T=C[u,c]=R[c]`, finite over `R=C[P,Q]`. The cubic is irreducible over `C(P,Q)`: in `C[P,c,Q]` it is linear in `Q` with unit coefficient, and its quotient is `C[P,c]`; the map of this quotient to `C[u,c]`, `P -> u+c^2`, `c -> c`, is an isomorphism. Since `T` is normal and has the same fraction field, it is the integral closure of `R`; the generic degree is three.

Remove `M=(u=0)` and take `X=D(u)`. The source-coordinate change

`x=u^(-2)+u*c`, `y=u`, with inverse `u=y`, `c=(x-y^(-2))/y`,

identifies its full ring with `S'=C[x,y,y^(-1)]=C[u,u^(-1),c]`. The determinant `J_(u,c)(P,Q)=u` and `J_(u,c)(x,y)=-u` give `J_(x,y)(P,Q)=-1` throughout this Laurent source. The map on `X` is etale because `u` is a unit there.

The finite completion maps the missing line by `(P,Q)=(c^2,(2/3)c^3)`, with image the irreducible cusp `Gamma: 9V^2-4U^3=0`. This is exactly the nonproper value set of `X -> A2`: points of `M` are limits of `X`, giving nonproperness at every point of `Gamma`; off the closed image `Gamma`, the finite map's preimage lies wholly in `X`, so the restriction is proper there. The cusp is not an affine line (it is singular at the origin).

Direct substitution yields `H(P,Q)=-u^2(4u+3c^2)`. On `X`, `u^2` is a unit and the retained factor `b=4u+3c^2` is crossed by `D=partial_c`, since `D(b)=6c` is nonzero modulo `b` on `X`. In `(x,y)`, `D=y*partial_x`; its complete action is `(x,y) -> (x+t*y,y)`. It preserves `dx wedge dy` (the coordinate Jacobian is one) and translates the missing line on the finite completion. The boundary map `A1_c -> M` is the identity.

The primitive identity also holds on `X`. For `G=-1/u+(2cu^2+3PQ)/5`, differentiation gives `G_u=x+P Q_u` and `G_c=P Q_c`, hence `dG=x dy+P dQ`. Equivalently, `d(x dy+P dQ)=dx wedge dy+dP wedge dQ=0` using the full determinant `-1`.

## Exact source failure and scope

The source ring is Laurent, not the target's required `S=C[x,y]`. In those original-plane symbols,

`P=y+(x/y-y^(-3))^2`, `Q=x-y^(-2)+(2/3)(x/y-y^(-3))^3`.

At the retained divisor `y=0`, the valuations are `nu_y(P)=-6` and `nu_y(Q)=-9`. Thus neither target generator belongs to `C[x,y]`; the model has deleted precisely the source line across which the actual plane contract requires extension. Also `ker(D|S')=C[y,y^(-1)]` and `y` is a nonconstant unit, unlike the polynomial-plane kernel `C[y]` and its constant units. Polynomial automorphisms of source or target cannot erase this membership failure, by applying their polynomial inverses.

This explicitly defeats the weakened implication from “finite normalizer + missing affine line + complete volume-preserving shear translating it + constant source Jacobian + transverse retained branch” to properness/contradiction when Laurent sources are allowed. It identifies a necessary missing premise for that argument: extension across the retained plane line (or another premise that supplies the original polynomial source). It does not refute the source-flow theorem with `S=C[x,y]`, and Chau's affine-line obstruction does not apply because this actual nonproper image is a cusp. The 18 exact symbolic checks corroborate the identities; the conclusion above comes from the reconstruction, not from the verifier alone.

The prior integral-coordinate attempt remains a precise block, not a refutation or theorem. This control provides no original-plane Keller pair, no reciprocal-chart selector, no literal-`R` integrality producer, and no U3/JC2 closure.

## Reopening condition

Any proposed consumer using these structural premises must retain a proof that the maps and derivation extend across the original retained coordinate line in `C[x,y]`, or add another genuinely source-specific hypothesis violated here. No conclusion is drawn about methods that use such a premise.
