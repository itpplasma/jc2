# Negative-control replay: exact fiber collision

## Scope and certificate

Use coefficient field `Q`, source variables `(x,y)`, and output coordinates in the displayed order. A proposed noninvertibility certificate is two distinct rational source points with exactly equal images. This is sound: an automorphism is injective on `Q^2`. It is only a sufficient witness; absence of a rational collision does not prove invertibility (or injectivity over an algebraic closure).

## Controls

**Invertible control (negative certificate result).** Let `T(x,y)=(x,y+x^2)`. Its Jacobian determinant is `1`, and its polynomial inverse is `T^{-1}(u,v)=(u,v-u^2)`. Hence no pair of distinct rational points can collide. For an attempted witness `(a,b) != (c,d)`, equality of images forces `a=c` from the first coordinate and then `b=d` from the second. This is an exact rejection criterion, not a bounded search.

**Noninvertible control (positive witness).** Let `N(x,y)=(x^2,xy)`. The distinct points `(1,0)` and `(-1,0)` both map to `(1,0)`. Thus `N` is not injective and cannot be a polynomial automorphism. Its Jacobian determinant is `2x^2`, which is nonconstant, so this control is outside the Keller-source hypotheses; it tests only the collision checker, not the target claim.

**Deliberately mutated witness.** Keep `N`, but change the second point to `(-1,1)`. The images are `N(1,0)=(1,0)` and `N(-1,1)=(1,-1)`, so this proposed certificate fails exact equality and must be rejected.

## First gap and boundary

The collision certificate is an adequate exact noninvertibility witness when found. These controls do not validate any proposed general negative-certificate method for Keller maps: the invertible control is one triangular automorphism, and the noninvertible control violates constant Jacobian. In particular, a search that finds no rational collision is not a universal invertibility test. The dispatched context supplies no more specific certificate construction or source pair to replay, so this establishes only the stated collision-certificate behavior.

## Nonclaims and next distinct test

No claim is made about the admitted native surface ring, a mixed bracket-one pair, or unrestricted JC2. Next, exercise the checker on a Keller map with a known polynomial inverse that is not triangular in the chosen coordinates, and separately test a proposed noninvertibility certificate on an exact Keller-map candidate; do not infer noninvertibility from failed inverse searches or numerical evidence.

## Native-surface decoder double-cover control (lead-provided B2 data)

Use the stated decoder

`φ₂(x,y)=(q,w,r)=(xD,D²,2y+x²y²)`, where `D=1+x²y`, with native relation `q²r=w(w−1)`. The two distinct rational points `p=(1,0)` and `p'=(-1,-2)` give:

- At `p`, `D=1`, hence `φ₂(p)=(1,1,0)`.
- At `p'`, `D=-1`, hence `φ₂(p')=(1,1,0)`.

Thus the decoder itself is not injective. For arbitrary `F,G∈B₂`, the decoded coordinates `P=F∘φ₂/2` and `Q=G∘φ₂` have equal values at `p,p'`, so the decoded plane map has an exact rational fiber collision and cannot have a polynomial inverse. This remains true when the native map `(F,G)` is injective: the collision occurs before applying it, because both points represent the same native surface point. It is a decoder double-cover obstruction, not a native-pair collision, and gives no claim about nonproperness.

If `(F,G)` is bracket-one, the stated bracket-one compatibility applies conditionally to its decoded pair; this control does not construct such a native pair. Existence of a bracket-one native pair remains open. This obstruction can reject any candidate using this decoder, while the earlier controls still test the generic collision checker and its exact rejection behavior.
