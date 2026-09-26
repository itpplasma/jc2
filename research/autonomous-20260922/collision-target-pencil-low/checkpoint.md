# Full-target secant equations: Low checkpoint

22 September 2026. Worker `collision_target_pencil_low`, Astra Low.
Status: **OPEN**, with elementary reductions below; no independent review.
Source revision observed: `c0543bc10febd93180a422ae7bdc968cfc4346c0`.
No authoritative files, index, commits, or external services changed.

## Packet and intended implication

For an actual polynomial pair F=(P,Q):C²→C² with det DF=kappa≠0,
seek one affine source line on which F is injective. The established
source-line consumer then gives inversion. The original carrier is the
entire polynomial source and the full two-equation collision relation.
The extra information beyond the reviewed sheared-surface control is
precisely two globally polynomial output coordinates with constant bracket.
The first checkpoint is whether their divided-difference equations obstruct
surjectivity to the source-line parameter space. They do not yield that
obstruction by local Jacobian or discriminant reasoning alone.

Read dependencies: PLAN/frontier; polynomial-coboundary proof and scoped
review; sheared-coboundary-secants proof and scoped review;
literature-surfaces-topology/audit.md; mathematical-contract transfer and
computation sections; the displayed three-dimensional control. This is a
discovery checkpoint, not a new audit or a literature theorem application.

## Exact equations retaining both outputs

Write a nonvertical source line as y=mx+b and two ordered points as

    z=(t,mt+b),  z'=(t+h,m(t+h)+b).

For R=P,Q define the polynomial

    D_R(t,h,m,b)=[R(z')-R(z)]/h.

Divisibility by h is literal polynomial divisibility. Let

    E={D_P=D_Q=0}⊂A⁴_(t,h,m,b).

There are no points of E with h=0: there the equations say
DF(z)(1,m)^T=0, contradicting det DF=kappa. In particular h is a unit
in O(E), including scheme-theoretically by the Nullstellensatz. Thus E
is exactly the ordered distinct collision relation on the chart where
the two source x-coordinates differ. No saturation, discarded exceptional
fibre, or generic-line replacement is being used.

On h≠0 the change from (t,h,m,b) to (z,z') is an isomorphism onto the
corresponding open subset of A²×A². The differential of F(z')−F(z)
has rank two. Consequently E is smooth of pure dimension two when
nonempty. Multiplication of the defining equations by the unit h does
not change that conclusion. Projection

    pi:E→A²_(m,b)

hits exactly the nonvertical lines carrying a distinct collision.
Vertical lines require the analogous chart with x and y interchanged.
One missed point of this parameter plane already suffices for the
source-line consumer. Neither closure of pi(E) nor dominance determines
whether such a point exists.

## The exact critical determinant

Put v=(1,m)^T, a=DF(z)v, and a'=DF(z')v. On E, differentiation with
m,b fixed gives the two columns

    ∂_(t,h)(D_P,D_Q) = ((a'−a)/h, a'/h).

Therefore

    det ∂_(t,h)(D_P,D_Q) = −det(a,a')/h².             (1)

Since E is smooth of dimension two, pi is unramified at a point if and
only if this determinant is nonzero. Equivalently, critical secants are
exactly collisions whose two image tangent vectors are parallel. With

    T=DF(z')^(-1) DF(z),  det T=1,

equation (1) becomes

    det ∂_(t,h)(D_P,D_Q) = kappa det(v,Tv)/h².        (2)

Both formulas retain the complete output equations. The determinant-one
condition on T does not prohibit v from being its eigenvector. Nor does
having, or lacking, a critical divisor prohibit surjectivity of a smooth
surface onto A². This is the first unsupported bridge in the attempted
discriminant argument. Elimination would in addition have to retain
nonproper values; a discriminant of a finite model is not the actual
image of pi.

## Why the symplectic reformulation is not new target information

Let r=t+h/2 be the midpoint x-coordinate. The midpoint is
(r,mr+b), and the endpoints are that midpoint plus/minus (h/2)v.
On the collision surface the two source area forms agree, so direct
expansion gives

    0=dx'∧dy'−dx∧dy=dh∧db+d(rh)∧dm.               (3)

Thus the secant surface defines a Lagrangian immersion in the cotangent
space to (b,m), with momenta (h,rh); immersion follows because these four
coordinates recover the ordered endpoints. This description is useful
for locating the determinant, but supplies no new source-global
obstruction. The reviewed sheared map to P²W=v(v+4/27) has exactly the
same area-form equality, whole-source polynomial primitive, and
surjectivity to all source-line parameters. It therefore falsifies a
conclusion drawn merely from (3), exactness, and all original source
coordinates. Its lack of two polynomial plane target coordinates is
still the missing hypothesis, not something established by (3).

The local smoothness and tangent-parallelism calculation also has a
dimension-independent formulation for polynomial étale maps. It cannot
exclude the repository's three-dimensional control. The genuinely
two-dimensional feature here is only that both E and the affine-line
parameter space have dimension two; no degree or boundary inequality
has been proved from this equality.

## Precise continuation, and separate target-line obligation

A Max continuation would need a genuinely global theorem using the
simultaneous equations D_P=D_Q and det DF=kappa to prove pi(E)≠A²,
including its nonproper locus. Showing that pi is generically finite,
computing its critical divisor, proving a polynomial primitive, or
showing a generic target-line preimage is connected does not establish
that statement. The useful exact next object is the compactified map
pi with all boundary valuations of the two divided differences retained;
the missing claim is an inequality or forbidden boundary configuration
specific to two global output coordinates. No such claim is established.

The alternative Nollet–Xavier consumer concerns preimages of **target**
lines. The audited global corollary asks for connected rational preimages
for every target line meeting the image; its pointwise theorem uses all
lines through a chosen target point and a rigid-domain hypothesis. None
of (1)–(3) gives rationality, connectedness, or the exceptional-line
conditions. Invoking that consumer here would change both the parameter
space and the unproved quantifier.

Outcome: no universal proof, new excluded class, or counterexample.
The surviving reusable calculation is the full-target smooth secant
surface and exact critical determinant. It is not presented as a new
mechanism defeating the sheared-surface control, and does not warrant
promotion or reopening its review. No executable test was needed or
claimed; the displayed identities were derived algebraically.
