# Three-root scalar image on the full localized locus: dominance criterion, unresolved

**Disposition: precise unresolved full-array block with an algebraic discriminator.**
Consumer: `W16_INTEGRALITY`. Capsule:
`W16_REFILL/delayed-cohomology-return/correction-to-period-map`.

## Retained finite locus

Fix one actual three-distinct-root polynomial `R`, the assigned degree profile,
and the same finite source arrays in
`I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s^3*t+s`. Let `X_R` be the
locally closed affine coefficient locus cut out by every row of
`B^2-A^3=z^D G`, both complete membership substitutions (including `s=0`
and `u=0`), every coefficient of `J_(s,t)(P,Q)=kappa`, and the open
condition `kappa!=0`; retain `A0=R^2`, `B0=R^3` and all specified bounds.
The scalar `lambda` is the fixed linear coordinate on the one-dimensional
zero-infinity quotient, applied to the first-return class of that same array.
No generic-rank assumption or source/cover transfer is used.

## Exact consequence of finite type

The complete row set is finite, so `X_R` is a finite-type locally closed
complex algebraic set. The scalar map `lambda:X_R -> A^1_C` is regular. By
Chevalley its image is constructible; since `A^1_C` has no infinite proper
constructible subset, the image is either finite (possibly empty) or cofinite.
Equivalently, after decomposing `X_R` into finitely many irreducible
components, the image is infinite/cofinite exactly when `lambda` is
nonconstant on at least one component. If it is constant on every component,
the image is the finite set of those component values. This criterion retains
rank-drop components automatically and gives a concrete discriminator: decide
componentwise constancy on the *full localized* row ideal, not on its
`tangent`, order-two, or `kappa=0` relaxation.

## What the actual arrays establish, and what they do not

The supplied complete power-plus-membership family
`U=L_d(R)+L_(d-2)(S)`, `P=U^2+a`,
`Q=U^3+(3a/2)U`, `a^2=-4/3`, satisfies all power and endpoint rows and spans
the scalar as `S` varies. But `P,Q` are both polynomials in `U`, hence its
Jacobian is identically zero. It contributes no point or component to `X_R`.
For an arbitrary point of `X_R`, a correction `(X,Y)` must satisfy the exact
linearized Jacobian row

`X_s Q_t + P_s Y_t - X_t Q_s - P_t Y_s = 0`,

and higher power and membership rows still constrain the same coefficients.
No finite `kappa!=0` family with nonconstant scalar has been constructed, and
no exact relation on all components of `X_R` forcing componentwise constancy
has been derived. Linearized solvability alone does not decide componentwise
constancy; the known positive-genus period coordinate prevents replacing this
question by residues or endpoint poles.

Therefore the requested scalar image for three roots remains **undetermined**:
this work proves only the finite/cofinite dichotomy and its exact algebraic
criterion, not which alternative holds. For two roots the quotient is zero, so
that first-return scalar is identically zero wherever the full locus exists;
this supplies no obstruction and says nothing about solvability of its other
rows. The next decisive calculation is an irreducible-component/dominance
analysis of the complete localized coefficient ideal for fixed `R` and degree
profile, or an explicit same-array family proving dominance. No universal
W16 or JC2 conclusion follows.

## Provenance

This is a mathematical consequence of the finite-array formulation, not a
numerical search or verifier result. Fixed-profile finite-type constructibility
applies with `kappa!=0` encoded as a principal open condition. No behavioral
oracle is claimed because no candidate pair was produced.
