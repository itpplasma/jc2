# Actual plane Keller sources supply the C31/C126 boundary interface

21 September 2026. Author proof, pending independent review. Consumer:
the disjoint Chebyshev-pair exclusion. This is an actual-source implication,
not a reconstruction theorem for abstract cover data and not a T3 argument.

## Statement

Let F:A2_C -> A2_C be a polynomial map with nonzero constant Jacobian,
of generic field degree mu. Let D be its complete reduced nonproper set.
Then the actual finite normalization and a smooth projective completion
supply the source hypotheses explicitly used in C31 and C126:

1. A normal finite cover pi:Y -> A2 with function field C(x,y), and an
   open immersion X=A2 -> Y whose composite is F.
2. Y minus X is a union of prime divisors, with no isolated omitted points.
3. A smooth projective surface S resolving the projective map to P2_target,
   unchanged on X, with FULL reduced SNC boundary E=S minus X. The boundary
   of a sufficiently small plumbing neighborhood of E is connected and has
   H1(-;Q)=0 (indeed it is diffeomorphic to S3).
4. The restriction over A2_target resolves the finite normalization without
   changing X; all finite missing branches and exceptional curves are in E.

Thus C31/C126 may be consumed for the original source. Neither a guessed
retained filling nor an abstract passport is being substituted for X.

## Finite normalization and the open source

The Jacobian condition makes F etale and quasi-finite. It is dominant and
has a finite extension of function fields. Normalization of the affine
target in C(x,y) is finite over it (finiteness of normalization for finitely
generated complex algebras). The normalization form of Zariski's Main
Theorem factors the separated quasi-finite normal source as an open
immersion into this normalization, followed by its finite map. This is
exactly the actual-source factorization already used in C31.

Both X and Y are affine, so this open immersion is an affine morphism.
Suppose its closed complement has an isolated irreducible component y.
Choose an affine neighborhood V of y avoiding all other components and
all other isolated points. Then X intersect V=V minus {y} is affine.
Normality and dimension two extend every regular function across y, so
Gamma(V minus {y},O)=Gamma(V,O). An inclusion of affine schemes inducing
this isomorphism of coordinate rings is an isomorphism, a contradiction.
The same argument removes every isolated component. The remaining closed
complement is therefore the union of its prime divisors. This argument
does not claim those divisors are smooth or mutually disjoint.

## A completion coming from the SAME polynomial source

Extend F as a rational map P2_source --> P2_target. Its indeterminacy is
supported on the source line at infinity, because F is already regular on
the whole affine source. Resolve it by point blowups over that line, giving
a morphism phi:S -> P2_target with S smooth projective and still containing
the original X as its unchanged affine open subset. Additional blowups
needed for a full SNC boundary can also be made outside X. Starting with
the smooth infinity line, point blowups on the boundary preserve the SNC
property: at a smooth point they add a leaf, and at a crossing they subdivide
the corresponding edge. Use the full reduced total transform, not selected
missing or infinity components. This is E=S minus X.

The Stein factorization of phi has a normal finite middle surface T with
function field C(x,y): its birational factor S -> T does not alter that
field, and the generic finite degree is mu. Consequently T is the
normalization of P2_target in this same field, and its inverse image over
A2_target is precisely Y. The proper birational map S -> T is an
isomorphism over X. Indeed it is locally an isomorphism along X by the
open immersion above; connectedness of each proper birational fibre over
normal T prevents an additional component of a fibre alongside this
isolated open point. Thus all exceptional curves over the finite missing
locus lie in E and no retained affine source point is replaced.

## Boundary homology without a filling model

A tubular neighborhood of the original line at infinity in P2 has boundary
the oriented circle bundle of Euler number +1 over P1, hence S3. A point
blowup on an SNC divisor, retaining the FULL exceptional divisor, preserves
the diffeomorphism type of this outer boundary. Locally the blowup replaces
the interior of the plumbing neighborhood and is an isomorphism outside
that interior. At a smooth boundary point its plumbing move decreases the
vertex weight by one and adds a (-1) leaf; at a crossing it decreases both
weights by one and inserts a (-1) vertex. These are the usual local blowup
and inverse blowdown moves, with the same outer three-manifold.

Inducting through the actual source blowups gives boundary S3 for N(E).
In particular it is connected and H1(boundary N(E);Q)=0. This proves the
boundary premise used by C126 directly from the source plane. It says
nothing about the slopes of any decomposed target-link filling and does
not invoke the demoted zero-framing/disc-cap model.

## Source cover and scope

By the definition of the complete nonproper set, F restricted over
A2 minus D is proper; a proper quasi-finite etale map there is finite etale.
Its source is a nonempty open subset of the irreducible plane, hence
connected, and its degree is mu. Actual retained labels are those supplied
by the open immersion X into Y, not freely selected fixed sheets.

Classical inputs used explicitly: normalization finiteness, Zariski's Main
Theorem, resolution of indeterminacy for projective surfaces, Stein
factorization and connected fibres of proper birational maps to a normal
surface, normal extension across codimension two, and the elementary
boundary plumbing blowup move. The affine-open argument and normalization
interface are also recorded in C03/C31. The review must check their exact
applicability here, not infer them from a PASS label on a downstream lemma.

No polynomial inverse, universal source incompatibility, reconstructed-
source converse, or formal Lean theorem is asserted.
