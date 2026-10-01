# The boundary orbit is global and amplifies every retained-line fiber

1 October 2026. Controller supplementary candidate, independent review pending.
Same actual-source contract and notation as arbitrary-frame-orbit.md.
Assume its theorem. This is a necessary global constraint, not a JC2 proof.

## Statement

Write D_0 for the actual source line x=0 and C_j for its t transported
height-one prime closures in the finite normalizer Z, including C_0=D_0.
Every C_j is an entire closed affine line in Z; the t lines are pairwise
disjoint, and pi:Z -> Spec(R) is etale at every point on their union.
For any target point p, if nu_p is the number of points of D_0 above p,
then

    mu >= t*nu_p.

An actual missing divisor excludes automorphy of F. Gwozdziewicz's reviewed
actual-source retained-line inverse criterion then gives some nu_p>=2.
Consequently mu>=2t, and mu/t is an integer >=2. Thus an extra symmetry
t>1 requires mu>=4, as well as at least t-1 missing unramified divisors.
The selected ramified prime may lie over a different curve; no contribution
from it is added to this pointwise bound without an incidence premise.

## Proof

The original source line is not merely a generic retained valuation.
At least one of P(0,y),Q(0,y) is nonconstant. Hence C[y] is finite over
C[P(0,y),Q(0,y)]: y satisfies a monic equation over the subring generated
by either nonconstant component. Its actual map D_0 -> Z is finite, since
R acts through that line-image ring and the finite generators for C[y]
over R also generate it over N. It is already a locally closed immersion
through the actual open source X. A finite immersion is a closed immersion.
Therefore D_0 is closed in all of Z and is entirely contained in X.

Sigma is an automorphism of Z over the original target. Its translates
C_j are closed affine lines, and pi is etale everywhere on them, because
pi is etale on D_0 and etaleness is invariant under this automorphism.
Every nonidentity translate has the missing generic prime identified in
the orbit theorem. Such a prime is outside X, so the whole translate is
disjoint from X: if it met the open X, its generic point would lie in X.
Thus D_0 is disjoint from every C_j for j!=0. Transporting these
nonintersections by powers of sigma proves pairwise disjointness.

The automorphism commutes with pi, so each C_j has exactly nu_p distinct
points above p. Their disjointness gives t*nu_p distinct etale points in
one target fiber. This many etale points cannot exceed the generic degree
mu. For example, choose disjoint complex analytic neighborhoods at these
smooth points, each mapped biholomorphically onto a neighborhood of p.
Their common target neighborhood meets the dense generic finite-etale
locus, whose fibers have exactly mu points. Every local inverse branch
contributes a distinct point there. This proves mu>=t*nu_p without a
flatness or ramification assumption at any other point of Z.

Finally, if F were injective on D_0, the reviewed Gwozdziewicz criterion
would make F an automorphism, contradicting the actual missing prime.
Hence some finite nu_p>=2, and the claimed lower bound follows.

## Dependencies and scope

The orbit theorem is frozen in orbit-freeze.json. The retained-line inverse
criterion was checked at Theorem 1.1 in the local 1993 primary paper and
independently reviewed in the sibling retained-line-jet packet. This proof
uses only that exact unrestricted plane Keller criterion, not a criterion
for arbitrary curves. Birationality of the line normalization does not imply
injectivity; the noninjective fiber is kept explicitly.

This gives no upper bound on mu, no contradiction for mu>=2t, and no
obstruction to primitive h=s with t=1. Unrestricted JC2 remains open.
