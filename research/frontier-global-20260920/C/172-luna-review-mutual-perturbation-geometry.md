# Independent audit: mutual-contact perturbation geometry

VERDICT: PASS, scoped to the stated exterior/collar and individual-branch
interface. The construction does not identify the two full singular-union
complements, and it makes no source-transport claim.

## REVIEWED SCOPE

Frozen candidate:
`/tmp/codex-mutual-contact-perturbation-geometry.md`

Candidate SHA-256:
`677438419c2b3fe15b64c7626b9a68e41a10ea5d1461e933d632a5ce071c06f2`.

Consumer:
`/tmp/astra-branch-product-perturbation.md`, SHA-256
`0ddaf7bcc33f78c6317bec43d44ddc2b5c278147537c7bca10c4232cef264bcc`.

The committed fixed-shape resolution/density input C/156--157 was checked at
SHA-256s `78b4c9ebd54b6e1abfdbdee5af7193bd048d378ff3b6cda135b7b7abb84133c1`
and `76a919bc300b97804d8657d4a912e2498dfde0bf382940353b3f75a74515d06c`.
I reviewed only the geometric adapter, not the branch-product action theorem
or the downstream Euler/source consumer.

## FIRST BAD BRIDGE

None in the stated scope. The potentially delicate implication—one common
boundary-link isotopy can be extended to compatible pair isotopies for each
analytic branch—is supported by the packet's relative vector-field
construction. It must be read as an individual branch-pair identification
agreeing with the common collar, not as an isotopy of the full singular union.

## PARAMETER AND INFINITY CONTROL

Distinct original components put the starting tuple in `T_0`. Since C/156
proves `T_fin` is a nonempty Zariski-open subset of `T_0`, it is Euclidean
dense; a sufficiently small generic epsilon can be chosen in `T_fin`. A
small convex ball around the original tuple lies in `T_0`, so the segment
`z epsilon` stays in `T_0` even though it may cross finite bad strata. No
full-pair transport is claimed along that segment.

C/156's relative blowups apply on all of `T_0`. Unequal-degree branches,
nonconstant same-degree differences, and constant-difference classes have
the fixed shared-jet partitions described there; the last class stays away
from its coincidence hyperplane. Thus the resolved infinity divisor has
constant labelled SNC incidence throughout the segment. A finite affine
singularity or mutual contact cannot appear outside the selected balls by
compactness; a putative escaping sequence would limit to the resolved
infinity divisor, where the strict transforms remain separated.

## BALLS, COLLARS, AND INDIVIDUAL BRANCH PAIRS

The original union has finitely many finite intrinsic and mutual points.
Choose disjoint small closed balls with transverse spheres, including balls
at intrinsic nodes/cusps even when no other component passes through them.
Each analytic branch meets its sphere in a labelled smooth link component.
For all sufficiently small segment parameters, translated branch pieces stay
inside the corresponding balls and remain transverse to the spheres. The
full labelled link on each sphere therefore forms a smooth family of
disjoint links. Isotopy extension gives one common sphere/collar isotopy,
preserving complex/normal orientations.

For one branch, use literal vertical translation near its singular point,
and a branch-tangent horizontal field on the smooth annulus. On the outer
collar use the already chosen common field. The restrictions agree along the
branch link, so a partition-of-unity interpolation (or a tubular extension
of the normalization) gives an ambient ball isotopy preserving that branch
pair and agreeing with the common collar. This applies separately to the two
branches of an intrinsic node, to a one-branch cusp, and to every branch at
a mutual tangency or multiple point. It does not require the separate maps
to preserve the perturbed mutual union inside the ball.

Because all branch maps agree on the same collar, filling every branch except
one commutes with the boundary identifications. With one basepoint and common
connector paths, the deletion maps, meridians, peripheral tori, and intrinsic
branch labels form the marked diagrams required by the consumer. The cusp is
treated as one analytic branch; its two slice views are retained as local
tests, not mistakenly promoted to two analytic components.

## COMMON EXTERIOR ISOTOPY

Remove the ball interiors from the resolved projective target. The remaining
affine pieces are smooth and mutually disjoint for the whole small segment;
the infinity part is the fixed relative SNC family from C/156. On this compact
manifold with boundary/corners, choose horizontal fields tangent to the
smooth component strata, the labelled infinity divisor, and the prescribed
collar fields. At SNC crossings use relative coordinate fields; the linear
tangency conditions survive partition-of-unity patching. The resulting flow
preserves the full exceptional fibre and descends through the infinity
blowdown. It agrees with every selected individual branch map on the common
collar.

Thus the affine exterior, oriented normal bundles, and global connector paths
have actual compatible identifications. The exterior map is precisely what
van Kampen needs for gluing; it does not imply an isomorphism of the full
singular-union groups, because the local mutual-contact complements inside
the balls are deliberately replaced by the branch-product action data.

## CONDITIONAL SUFFIX THAT SURVIVES

At the selected generic epsilon, C/156--157 supplies actual marked jointly
generating ordinary cores. The present adapter supplies the missing common
exterior/collar and individual-branch marked diagrams. Therefore the separate
branch-product packet may glue its transported permutation action and actual
retained systems, subject to its own review, and apply its representation-
level consumer on the original source.

## NON-CLAIMS / REOPENING

No global pair equivalence through the singularity-changing segment, no
generic Keller source, no source-cover transport, no product decomposition,
and no conclusion from equal link or singularity counts alone. Reopen if a
common collar map cannot be extended branchwise with the prescribed singular
translation, if infinity strict transforms meet during the segment, if the
exterior flow cannot be made boundary-compatible, or if deletion/peripheral
maps fail to commute in the common collar frame.
