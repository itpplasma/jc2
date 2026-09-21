# Small vertical perturbation: marked exterior and individual-branch pairs

21 September 2026. Author geometry adapter, independent review required.
Consumer: `/tmp/astra-branch-product-perturbation.md`, SHA256
0ddaf7bcc33f78c6317bec43d44ddc2b5c278147537c7bca10c4232cef264bcc.

Fix distinct monic ordinary graph-dual components D_i of degrees n_i>=4.
Allow arbitrary finite mutual tangencies, multiple points and intersections
at their intrinsic ordinary nodes/cusps. Claim: a sufficiently small generic
vertical translation D_i+(0,epsilon_i) supplies the marked exterior/collar
and individual-analytic-branch pair identifications assumed by that packet.
The generic union lies in C/156--159's finite ordinary good locus.

No ambient equivalence between the two full singular unions is asserted.
Only their exterior pairs, boundary collars, and separate individual branch
pairs are identified; mutual contacts INSIDE the balls change.

## 1. Parameter choice and infinity

Use the fixed-shape shift family of C/156--157. Distinctness means the
original tuple belongs to T_0, the complement of component-coincidence
hyperplanes. Its finite-ordinary locus T_fin is nonempty Zariski open in
T_0, hence meets every small complex Euclidean neighborhood of the original
tuple. Choose epsilon there, small enough for the constructions below.
The segment z*epsilon for 0<=z<=1 stays in a small ball in T_0. It need not
remain in T_fin, and no full-pair transport along it is claimed.

C/156's explicit shared-jet blowups at infinity work on ALL T_0, not just
T_fin. The relative smooth infinity branches and their SNC resolution
therefore persist throughout the segment. Their labelled incidence cannot
change: unequal-degree separation precedes every shifted jet; nonconstant
same-degree differences separate before order 2n; constant-difference
classes separate at order 2n off their coincidence hyperplanes. This is
the needed control at infinity, independent of finite singularity changes.

## 2. Finite balls and boundary collars

The original union has finitely many intrinsic singularities and mutual
points. Choose pairwise disjoint sufficiently small closed Milnor balls
around ALL of them, with transverse boundary spheres. Distinct analytic
branches meet the boundary in disjoint smooth knots. Every intrinsic node
has its two branches labelled; a cusp has one analytic branch, not two
slice branches. Include ordinary intrinsic singularities even when they
meet no other global component.

For small epsilon, each branch piece is its literal translate restricted
to the same ball. It meets the sphere transversely and has the same
individual singularity type and normalization labeling. The full union
link on each sphere varies by a smooth isotopy: transversality and pairwise
disjointness on the compact boundary are open conditions. There are no
singular points on a sufficiently thin collar for any segment parameter.
Choose ONE common ambient collar isotopy taking these labelled boundary
links to their perturbed links and preserving their normal orientations.
This follows by extending the motion of the disjoint smooth links to a
vector field on the sphere and a thin collar.

For each analytic branch separately, extend that same collar motion to an
ambient isotopy of its ball pair. Near its singular point use the literal
translation field; along its smooth part choose a horizontal field tangent
to the moving branch. On the collar use the already chosen common field.
The affine conditions on a horizontal field are preserved by a partition
of unity, so these local choices patch. They can be made tangent to the
fixed sphere. Their flows on the compact ball give an individual pair
identification agreeing with the COMMON collar map. For a smooth branch
this is the same construction without the singular chart. The two branches
of an intrinsic node translate by the same component displacement, but
their separate pair identifications still have the same prescribed collar.

Consequently filling all branches except one commutes with these boundary
identifications as maps of spaces. With common connector paths and one
basepoint, it gives the exact deletion/peripheral diagrams required by
the branch-product packet, not merely abstract knot-group isomorphisms.

## 3. Exterior isotopy, including the resolved infinity boundary

Remove the interiors of the chosen balls from the resolved projective
target. Outside them every affine component is smooth and the components
are disjoint. For sufficiently small epsilon this remains true throughout
the segment: otherwise compactness would give a limiting original affine
singularity or mutual point outside the balls. No sequence can escape
through infinity because the relative infinity resolution separates the
strict transforms there and has constant SNC incidence on T_0.

On this compact exterior with boundary use horizontal fields tangent to
the moving smooth components, the labelled SNC infinity divisor and the
boundary collar strata. The prescribed common collar fields in section 2
extend: outside crossings the submersion constraints are linear, at SNC
crossings use the relative coordinate fields, and partitions of unity
preserve tangency. Flow gives a common exterior pair isotopy agreeing with
the selected collar identifications. It preserves the full exceptional
fibre and descends on the target exterior under blowdown as in C/156.
Thus the affine complement exterior, normal bundles, and global connector
paths have the exact compatible identifications required for van Kampen.

Only these exterior and separate-branch identifications are used. Inside
the balls, the full union may have different singularities and its group
need not be preserved. The branch-product construction is responsible for
transporting the ACTION and retained systems there.

## 4. Consumer and limits

At epsilon, C/156--159 supplies actual jointly generating marked ordinary
braid cores. If the branch-product action/retention theorem passes review,
it transports the original source action with its full image and intrinsic
retained tests to this generic complement. Its representation-level core
consumer then uses C/164--165 on the ORIGINAL source to obtain chi(X)<=0.
No polynomial source for the generic target is constructed or assumed.

This adapter alone does not certify that gluing theorem. It covers fixed
monic ordinary graph-dual shapes, not arbitrary component singularities,
nonprimitive infinity, or unrestricted JC2. Its infinity proof is exactly
the already reviewed fixed-shape T_0 resolution, not a general claim that
arbitrary equisingular numerical data imply ambient isotopy.
