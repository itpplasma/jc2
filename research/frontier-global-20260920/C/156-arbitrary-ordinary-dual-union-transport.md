# Ordinary graph-dual unions: transport for fixed different shapes

21 September 2026. Repaired author generalization; fresh independent review required.
Consumer: the generating-core Euler theorem, not a product-group claim.

Fix monic polynomials f_i of degrees n_i>=4, 1<=i<=h, h>=2. Each graph
dual D_i=(-f_i',t f_i'-f_i) is ordinary, with simple f_i'' roots. Allow
different degrees and different shapes. Set D_i(b_i)=D_i+(0,b_i).
Let T_fin consist of tuples b for which the curves are distinct and all
FINITE mutual intersections are transverse at smooth points, with no
FINITE triple point or intrinsic singularity on another component.

Claim: T_fin is nonempty and connected. The full embedded pairs with the
line at infinity admit marked relative transport along paths in T_fin.
In particular every member of this locus has jointly generating marked
ordinary braid cores with the geometric data available for sufficiently
separated translates of these fixed shapes. This would exclude every
such complete union as a nontrivial Keller nonproper divisor, using the
separately reviewed generating-core Euler consumer.

## Constant infinity incidence, including the non-generic mixed cases

Every projective D_i(b_i) has degree n_i and one smooth branch at [0:1:0].
In coordinates U=x/y,V=1/y, its local graph is V=g_i,b_i(U) with
ord_U(g_i,b_i)=n_i. These graph germs depend holomorphically on b_i;
the translation formula is (U,V)->(U/(1+b_i V),V/(1+b_i V)).

If n_i!=n_j, their exact mutual intersection order at infinity is
min(n_i,n_j), since their first nonzero powers of U differ. If n_i=n_j=n,
put k_ij=deg((f_j-b_j)-(f_i-b_i)). Equality of the two polynomials is
excluded. C/86--89 gives exact finite intersection multiplicity
n(n-2)+k_ij, so Bezout gives exact infinity intersection order

    n^2-[n(n-2)+k_ij]=2n-k_ij.

For nonconstant f_j-f_i, k_ij is constant under ALL vertical shifts.
For constant f_j-f_i, it remains zero except at the excluded coincidence
hyperplane. Equality of dual images is equivalent to equality of their
polynomials: the tangent slope recovers t, then the two coordinates
recover f' and f. Thus these are precisely the coincidence exclusions.
Intersection with the line at infinity has order n_i in every case.

Hence every pairwise contact order of the labelled smooth infinity
branches, including the line, is constant on the complement T_0 of those
coincidence hyperplanes. This covers lower difference-degree strata and
vertical translates; no maximal-intersection or product assertion occurs.

For clarity the vertical-shift change starts exactly at order 2n_i:
if g_i(U)=a_i U^(n_i)+..., then
g_i,b(U)-g_i,0(U)=(n_i-1)b a_i^2 U^(2n_i)+higher terms.
Consequently unequal-degree separation occurs before either shifted jet;
equal-degree nonconstant-difference separation occurs by order 2n-1,
also before any shifted jet. Only constant-difference classes separate
at order 2n, with nonzero effective shift differences on T_0.

There is an explicit simultaneous resolution. In the common U-chart,
the graph coefficients are holomorphic in the parameters. Blow up a shared
point and divide the graph differences by U. Branches stay together
exactly while the corresponding initial graph coefficients coincide.
The constant pairwise contact orders make these partitions independent of
the parameters; choose the coefficient of one labelled branch to define
each common centre as a holomorphic section. At the separating order the
distinct coefficients cannot collide without raising a pair contact order.
Continue through the finite shared-jet tree, including V=0 for the line
at infinity. Terminal normal-crossing blowups have the same incidence.
On compact parameter paths all charts and separation radii are uniform.
This constructs a relative SNC boundary; it is stronger than an assertion
that the abstract singularity counts are the same.

## The finite good locus and separated points

The relative resolution separates the fixed common infinity contributions.
After the separating blowups, each pair of strict transforms is disjoint
on the entire infinity divisor. This holds in every fibre over T_0: the
separating coefficient is a unit locally on T_0, by the preceding jet
calculation. The intersection of the two strict transforms in the resolved
projective family is therefore closed and has no point over infinity.
It agrees with the original affine intersection scheme. It is proper over
T_0, and all its fibres are zero-dimensional since the components are
distinct. Proper plus quasi-finite makes it finite. This directly proves
no escape without assuming flatness or openness of the good locus.
For unequal degrees its length, by Bezout and the exact infinity contact, is

    I_fin(i,j)=n_i*n_j-min(n_i,n_j).

For equal degrees it is n(n-2)+k_ij as above. These lengths are constant.
Intersections of residual pair schemes remain proper; hence triple-incidence
images and finite intrinsic-singularity collision images are therefore
closed algebraic subsets.

Tangencies are excluded by finitely many conditions on differences of the
b_i. At a smooth mutual point with normalization parameters t,u, the
tangent directions are (-1,t),(-1,u). Tangency requires t=u and
f_i'(t)=f_j'(t). If f_i'-f_j' is nonzero, it has finitely many zeros,
each giving one forbidden b_i-b_j. If it is identically zero, the shapes
differ only by a constant; distinct translates then have no such point.
An intrinsic singular point has fixed x-coordinate, so lying on another
translated component likewise allows only finitely many shift differences.

Thus T_fin is Zariski open in T_0. It is nonempty: choose b_i inductively,
arbitrarily far from the earlier ones. The pairwise singular/tangency and
coincidence exclusions give finitely many forbidden values. Earlier finite
pair intersections are finite; a new component can pass through one of
them for only finitely many shifts, since its x-projection is finite.
Avoid these values as well. This gives arbitrarily separated points of
T_fin. A nonempty Zariski open subset of C^h is path connected.

## Markings and the separated-core input

Finite intrinsic cusp/node charts are translated copies of the fixed
ones, and mutual intersections have relative transverse charts. Together
with the constructed relative SNC boundary at infinity, C/79--82's
horizontal-vector-field construction gives embedded pair transport.
Fields preserve the labelled exceptional components and the full infinity
fibre, so the transport descends under blowdown. In the affine complement
the blowups are isomorphisms. This transports actual normal bundles,
positive meridians, local branch paths and finite presentation witnesses.

At a sufficiently separated tuple choose a common generic vertical
x=a_0 fibre and a finite compact presentation/peripheral/local-path
witness for EACH fixed ordinary D_i. There are finitely many shapes, so
one common separation bound makes every other shifted curve miss each
witness polydisc. In the common fibre, all punctures lie in disjoint
shifted discs; their meridian bases jointly generate the fibre group.
The union discriminant is monic in y, so that fibre group surjects onto
the entire union complement group. These are the component B_(n_i)
cores of the separated-core construction, now with different fixed f_i.
Pair transport carries exactly those data to every b in T_fin.

The single-component marked theorem applies also when f_i is not depressed.
To make its normalization explicit, write t=z+c and
f_i(z+c)=g_i(z)+A*z+B, with g_i monic, depressed, and with zero linear
and constant coefficients. Then the graph-dual target coordinates satisfy
x=x_g-A and y=y_g-c*x_g+c*A-B. This is an invertible affine target map;
translation of roots by c transports the literal root marking. Thus no
unproved extension of the single-component coefficient normal form is used.

No source is transported by an arbitrary target homeomorphism: the
transport constructs the required marked target cores, and the source
Euler/branch-separation theorem is then applied to the actual hypothetical
Keller source over the given target. No source action factors through a
tuple quotient by assumption. A proof of this adapter and its separated
core input would cover ordinary graph-dual unions, not arbitrary reducible
curves, nonordinary intersections or non-graph-dual components.
