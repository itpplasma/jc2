# Quartic marked frames with arbitrary three even cusp types

24 September 2026. AUTHOR-PROOF; fresh independent review required.
Base: 35d8834cee42a01a10e16f4c198dce18e12fa219. Mode REPAIR.

## Exact statement

Fix positive integers a1,a2,a3, put A=a1+a2+a3 and N=2A+6, and let
s>=N+3 be odd. Let (p,q):A1->A2 be a polynomial parametrization with
deg p=4, deg q=s. Assume p' has three simple roots ci, whose images are
distinct isolated cusps A_(2ai), and all other finite singularities are
contacts of exactly two smooth branches.

Under the reviewed original-plane branch-separation and saturated-source
contracts, this curve cannot be the sole irreducible active support of a
noninvertible plane Keller map. Inactive decorations allowed by that
contract are permitted. Repeated critical values of p are permitted.

The intermediate topological theorem is unconditional: if all the other
finite singularities are ordinary nodes, the full complement has one
four-meridian generating frame with the three based cusp groups equal to
<g1,g2>, <g2,g3>, <g3,g4>, in the cusp-label order chosen below. Every
transitive action consequently has mu<=w+sum_i delta_i.

This removes the A4+2A2 profile restriction from the reviewed quartic
theorems. It does not remove the degree bound, simple-critical-point,
isolated-cusp, or sole-active admission hypotheses.

## 1. Exact cusp equations and constant rank

Use the labelled base B given by pairwise distinct c1,c2,c3, a!=0, b in C,
and p'=a product_i(t-ci), p(0)=b. B is smooth irreducible. At each ci put
u=t-ci, k_i=p''(ci)/2!=0 and define the unique formal series

    z_i=u sqrt((p(ci+u)-p(ci))/(k_i u²))=u+O(u²).

The square root has constant coefficient 1, so its coefficients and those
of its compositional inverse u_i(z) are regular functions on B: only
nonzero k_i and constants are inverted. No choice of sqrt(k_i) or
multivalued coordinate on B is used. The series converges locally and
p-p(ci)=k_i z_i². For q in C[t]_(<=s), set

    L_ij(q)=[z^(2j+1)]q(ci+u_i(z)),  j>=0.

Each L_ij is linear in q and algebraic over B. Subtracting the even part
of q(ci+u_i(z)), an analytic function of p-p(ci), shows that the germ is
exactly A_(2ai) if and only if

    L_i0=...=L_i,ai-1=0,   L_i,ai!=0.                 (1)

Indeed the remaining odd series is z^(2ai+1) times an even analytic unit;
dividing the second coordinate by that unit makes the germ
(k_i z²,z^(2ai+1)). In particular (1) includes q'(ci)=0 and does not
mistake arbitrary ordinary t-jets for cusp equations.

The combined vanishing map has rank exactly A at EVERY point of B.
To prove this, ordinary Hermite interpolation prescribes all q-jets
modulo (t-ci)^(2ai+2) independently at the three distinct ci using a
polynomial of degree <N. Changing each truncated coordinate u to z_i
is an invertible triangular linear transformation on its jet ring.
Consequently all displayed odd coefficients, including the three
nonvanishing coefficients, can be prescribed independently. Since s>N,
these interpolants are in C[t]_(<=s). Thus the kernels of the A equations
form a vector bundle E of rank s+1-A over B, not a possibly rank-jumping
family. Its total space is smooth irreducible. Requiring the three last
coefficients in (1) and the degree-s coefficient of q to be nonzero is
open. The latter requirement is compatible with every jet assignment:
one may add a multiple of t^(s-N) R, where

    R=product_i(t-ci)^(2ai+2),  deg R=N.

This includes every parametrization in the statement with its chosen
labels. Finiteness follows from p, and birationality follows because the
function-field degree divides both 4 and s, which are coprime.

## 2. A nonempty connected nodal locus

Inside the exact-cusp open part of E require distinct cusp images, no
additional normalization preimage at a cusp, and only transverse double
images elsewhere. This is a Zariski open locus U. Here is the boundary
check for the usual algebraic bad-incidence construction. Near a regular
parameter p is locally injective, uniformly on a coefficient neighbourhood,
so regular diagonals and partial triple diagonals cannot acquire distinct
equal-p parameters. Near a critical diagonal, the two local p-sheets have
q-difference 2 L_i,ai z^(2ai+1) times a unit; its nonzero coefficient
excludes new collisions approaching that cusp. Mixed limits at distinct
critical parameters are excluded by distinct cusp images, and limits with
an extra regular preimage at a cusp are among the excluded incidences.
At infinity the four roots of p(t)=x have leading terms proportional to
the fourth roots of x. Their q-values have distinct leading terms because
s is odd; coefficients stay bounded and both leading coefficients stay
away from zero locally. Hence a collision cannot escape to infinity.
These checks in a projective compactification of the incidence show its
bad projection is closed in the exact-cusp locus. They include the regular
diagonal detail required by the previous independent quartic review.

For nonemptiness, fix p0=t^4-2t² and c1=-1,c2=0,c3=1; assign the requested
ai to these labels in this order. Its normalized z_i have real coefficients.
Choose three distinct real numbers beta_i. By Hermite interpolation choose
the real polynomial q0 of degree <N satisfying

    q0(ci+u)=beta_i+z_i(u)^(2ai+1) mod u^(2ai+2).

These jets give exactly the required cusps, with pairwise distinct q-values.
Let q_h=q0+R h, deg h<=s-N. This preserves all cusp jets and images.
Since s-N>=3, h can prescribe arbitrary first jets at any two regular
parameters t,z. Multiplication by R is invertible on those first jets.
On the one-dimensional regular off-diagonal locus p0(t)=p0(z), the equations

    q_h(t)=q_h(z),
    q_h'(t)/p0'(t)=q_h'(z)/p0'(z)

therefore impose two independent affine linear conditions on h. The bad
incidence has dimension at most dim(H)-1. Triple equal-image incidences
also have codimension two over a one-dimensional base, by degree-two value
interpolation. Regular parameters over critical values are finite in
number, and avoiding equality with a prescribed cusp value excludes proper
hyperplanes: R is nonzero there. Distinct cusp images are already fixed.
Thus generic h has nodes elsewhere and no extra cusp preimages. Keeping
the top coefficient nonzero gives degree exactly s. All these dense open
conditions are real-defined; real affine space is Zariski dense, so a real
such h exists. The same incidence argument also proves generic arbitrarily
small perturbations q+Rh nodalize any input of the asserted contact type.

U is now a nonempty Zariski open subset of the smooth irreducible E,
hence path connected over C. This proves connectivity for this explicit
coefficient space, without asserting connectivity of arbitrary cusp moduli.

## 3. One full-complement frame

Apply the real-corridor construction of the reviewed
`quartic-unbounded-marked-transport/proof.md`, section 3, to the real
anchor above. On -1<x<0 the four p0-preimages are real, continuously
labelled -b,-a,a,b. Their q-values are real. Every collision in this
corridor is a node, so its half-twist is supported in a two-puncture disk;
the actual node commutator makes its Hurwitz conjugation trivial in the
full group. Disjoint simultaneous node disks commute. The cusp pair
disks at x=-1 acquire <g1,g2> and <g3,g4>; the cusp at x=0 acquires
<g2,g3>. Outer cusp images are distinct even though their x-values agree.
Higher odd cusp exponents only change each pair disk's internal braid;
they do not change the pair subgroup or the corridor argument. Affine
van Kampen gives generation by this one generic four-punctured fibre,
since bounded x bounds both t and q(t). Thus all three cusp inclusions
are acquired in one based frame, with all other relations retained.

Join any member of U to the anchor inside U. The infinity branch has
coprime pair (s-4,s) and contact s with the marked infinity line. All finite
cusp types are fixed A_(2ai), nodes remain nodes, and no collisions escape.
The locally simultaneous point-blowup resolution of curve plus infinity
line used in the reviewed quartic theorem therefore applies unchanged:
moving centres are labelled sections, resolved divisor strata are smooth
submersions, and a proper stratified trivialization descends through the
exceptional fibres. It transports the whole marked plane pair and the
three actual local inclusions along the path. This is not independent
conjugation of local groups or an abstract group isomorphism.

In any transitive action, the three cusp supports cover all mu letters;
adjacent supports share a meridian support of size w. Therefore

    mu <= sum_i |supp K_i|-2w = w+sum_i delta_i.       (2)

## 4. Original-source contact quotient

For an original input with smooth two-branch contacts, use the arbitrarily
small fixed-jet perturbation q+Rh from section 2. In one transported F4
frame every contact of order n splits into n nodes and adds the based
commutator [r_j,s_j]. Its boundary braid is unchanged. Simultaneous contacts
and cusps in one critical x-fibre use disjoint disks, since their plane
points differ and triple images are excluded. The proof of the reviewed
`quartic-all-contact-source/proof.md`, section 2, gives the marked quotient

    G_nodal = G_original / <<[r_j,s_j]>>.

Nothing in that construction uses the numbers 2,1,1: fixed exact cusp jets
retain their internal braids, now with exponents 2ai+1. In the ORIGINAL
finite normalizer, the reviewed source branch-separation contract makes
the two branch meridians act on disjoint sheet supports. Thus each added
commutator is killed; the SAME action factors through G_nodal with its
image, transitivity and based cusp subgroups unchanged. Apply (2) to it.

The original saturated-source budget, including all index-one omissions u,
is mu-w-sum_y Delta_y=1+u. Each isolated cusp contributes delta_i; every
other branch is smooth and has zero local defect under that same contract.
Consequently mu-w-sum_i delta_i=1+u>0, contradicting (2). No deformed Keller
map or new source normalization is asserted.

## Scope, dependencies, falsifier

The decisive new ingredient is the constant-rank exact cusp-jet bundle and
its real Hermite anchors for every positive triple (a1,a2,a3). There is no
bounded computation or new literature import. The marked corridor,
simultaneous resolution, quotient, and source ledger use the two reviewed
quartic packets and their frozen dependencies. The first falsifiers were
jet-rank jump and absence of real separated anchors; the explicit Hermite
surjections above defeat both. Neighbourhood controls lack full-fibre
generation; dirty-basis controls lack this one common marked frame.

The plane-specific inputs are the plane-curve complement and original-plane
saturated branch budget; no dimension-free normalization argument is used.
Low s, nonsimple p-critical points, cusp images with additional branches,
multiple-active supports, general row 8c and unrestricted JC2 remain open.
