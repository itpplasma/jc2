# Generic ordinary graph-dual unions: marked product and exclusion

21 September 2026. Author repair/composition, independent review required.
Repairs torsion/32 sections 1--3 at 783d36cd, not its peripheral section 8.

## Exact theorem

Fix n>=4 and h>=2. Let f_1,...,f_h be monic degree-n polynomials whose
graph duals D_i=(-f_i', t f_i'-f_i) have only ordinary cusps and nodes.
Assume f_i'' has simple roots, deg(f_i-f_j)=n-1 for each i!=j, all mutual
intersections are transverse at smooth points of both components, and no
three components or intrinsic singularity meet. Then the literal tuple
root map gives

    pi1(C2 minus union_i D_i) ~= product_i B_n.

Consequently this complete union cannot be the nonproper divisor of a
polynomial Keller map of generic degree greater than one.

## Universal space and equal-component removal

Let Z=Poly_n^h, the full affine space of monic degree-n polynomials, and

    Y={(f_1,...,f_h,u,v): every f_i(z)+uz+v is squarefree}.

The invertible algebraic change Q_i=f_i+uz+v identifies Y with
product_i UConf_n(C) times C2, using the coefficient realization of the
unordered root configuration space. Its fundamental group is B_n^h,
with the literal tuple root map and component meridians in their factors.

Every individual graph-dual parametrization is birational: on its smooth
part dv/du=-t, so the tangent function recovers t. Equal embedded graph-dual
images therefore give equal t at a generic smooth point, then equal f_i'
and t f_i'-f_i, hence equal f_i. Thus the only equal-component loci are

    Delta_ij={f_i=f_j}, each of complex codimension n in Z.

Their union Delta is closed. Remove it from Z and Y, obtaining Z^o,Y^o.
The latter removal has the same codimension n: Y is an open subset of
Z times C2, and its fibre over every f-tuple is nonempty. General position
for loops and their filling discs across complex codimension at least two
gives pi1(Z^o)=1 and pi1(Y^o)~=pi1(Y)=B_n^h. No affineness of Z^o is
claimed or needed.

## Directional member identification on the removed base

Choose u=alpha*l, v=t+beta*l with alpha!=0. The product of component
resultants is, after a nonzero constant rescaling, monic of degree h*n
in l. Every parameter of Z^o gives distinct birational components, so a
generic transverse line has h*n distinct intersection points. The degree-n
leading coefficient in each factor is a nonzero constant multiple of
alpha^n; it comes from the degree-n u-term of the polynomial discriminant.
The vertical u-constant projection instead has n-1 punctures per factor
and is not the generic direction being used here. Therefore
no entire t-line over a parameter is contained in the bifurcation support.

Apply the C/122 directional line proof over Z^o. It uses simple
connectedness, divisor-meridian normal generation and a monic outer
section, not affineness itself. Remove the leading-coefficient and reduced
discriminant bad divisor in Z^o; restore its vertical divisors exactly as
in C/122. Any member off this directional bad set has complement group
pi1(Y^o), by the actual slice inclusion.

The stated member is off that set for a generic direction. Ordinary
component cusps/nodes persist; their counts are those of the ordinary
degree-n graph-dual locus. Each pair has the maximal finite intersection
count n(n-2)+(n-1), by the reviewed intersection formula C/86--89 and
deg(f_i-f_j)=n-1. Transversality and the no-triple/no-intrinsic-collision
assumptions make these all distinct singular points. A generic direction
separates their values and all smooth tangencies. Explicitly, each component
contributes (n-2)(n-3)/2 nodes, n-2 cusps, and ONE simple smooth tangency
in a generic nonvertical direction (the tangent slope is -t). Thus the
generic degree of the REDUCED transverse bifurcation polynomial is

    N=h*((n-2)(n-3)/2+(n-2)+1)
      +binom(h,2)*(n(n-2)+(n-1)).

All these N values are distinct for a generic direction of the stated
member. The prescribed maximal pair counts and the fixed ordinary
individual infinity types exhaust the finite events. These events persist
locally, have the full generic count, and their leading coefficients do
not vanish near this member; none escapes to infinity. Hence its reduced
directional discriminant has the generic number of distinct roots.
This is the event-count argument reviewed in the separate torsion/32
group audit, not the false globally constant-leading peripheral argument.

The induced isomorphism is the literal tuple root map, since the universal
product coordinates are exactly f_i+uz+v. Small positive component
meridians map to positive half twists in their one coordinate.

## Actual source contradiction without a peripheral-product hypothesis

Each ordinary degree-n graph dual has (n-2)(n-3)/2>=1 intrinsic nodes.
These remain ordinary nodes of the complete union by the assumptions.
At such a node the polynomial f_i+uz+v has two distinct double roots:
the local branch meridians exchange the two respective root pairs in
disjoint discs. Their tuple-root images are simultaneously conjugate to
standard disjoint half twists in factor i, and trivial in other factors.

For an actual plane Keller source, C4 holds by the reviewed universal
source theorem: filling its source curve in C2 normally kills its retained
component meridians, since C2 is simply connected. This is
UNBLOCK_20260920_MONODROMY_BASIC_CONDITIONS, reviewed in
research/unblock-round-20260920/02-luna-review-monodromy-basic-conditions.md.
It is a property of the actual affine source, not an extra hypothesis
about arbitrary covers or a result inferred from the marked product.

The reviewed total tuple-kernel theorem C/140--141 now applies to any
hypothetical actual Keller source. Its kernel must be transitive on the
source sheets. The literal tuple map is an isomorphism, so its kernel is
trivial and the sheet set has size one, contradiction.

No peripheral-product saturation, Euler descent to blocks, or equality
between retained and fixed sets is used. The theorem covers only the
maximal-intersection ordinary union locus above: not vertical translates,
lower difference-degree strata, tangencies, triple points, nonordinary
components or arbitrary reducible nonproper divisors.
