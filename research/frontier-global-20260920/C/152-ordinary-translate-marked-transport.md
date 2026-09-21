# Relative transport for ordinary vertical graph-dual unions

21 September 2026. Author adapter, pending independent review.
Consumer: transport the separated-core source contradiction to every ordinary
vertical-translate configuration; no marked direct-product assertion.

Fix one monic degree-n polynomial f, n>=4, whose graph dual D has only
ordinary cusps and nodes. For b=(b_1,...,b_h), put D_i=D+(0,b_i), h>=2.
Let T=T_fin be the ordered locus of distinct b_i such that all FINITE
mutual intersections in C2 are transverse at smooth points and there are
no FINITE triple intersections or finite intrinsic singularities on
another component. The inevitable common nontransverse infinity point is
allowed; the relative resolution below treats it separately.

Claim: T is a nonempty connected Zariski-open subset of the configuration
space of the b_i. Along any compact path in T, the projective pairs
(P2, line at infinity union D_1 union ... union D_h) admit relative embedded
pair transport, with component, normal-meridian, peripheral and local
branch markings. Consequently compact component-core generators and their
local node/cusp/retained-test relations transport from a sufficiently
separated configuration to every member of T.

## The infinity calculation

In the chart at [0:1:0], write U=x/y, V=1/y. The projective normalization
of D is smooth there, with U a local uniformizer and

    V=g(U)=a U^n+O(U^(n+1)), a!=0.

Indeed x=-f'(t), y=t f'(t)-f(t), so U is a nonzero constant times 1/t
to first order and V has order n. Translation by b acts as

    (U,V) -> (U/(1+bV), V/(1+bV)).

Solving for the image branch as V=g_b(U) gives

    g_b(U)=g(U)+b g(U)(U g'(U)-g(U))+O(U^(3*n)).

Only the leading coefficient of the displayed correction is needed:

    g_b(U)-g_c(U)
      =(b-c)(n-1)a^2 U^(2*n)+O(U^(2*n+1)).

For bounded b along a compact path, all expressions are holomorphic in b
on a uniform small U-disc. Thus distinct translates have exact mutual
intersection multiplicity 2*n at infinity; each has contact n with the
line at infinity. Their shared jets through order 2*n-1 are independent
of b. Repeated blowups of the shared smooth-branch trunk separate the
branches at the order-2*n coefficient, where their positions are the
distinct numbers (n-1)a^2 b_i. Further terminal normal-crossing blowups,
if required, have the same pattern throughout T. This gives a simultaneous
relative SNC resolution at infinity along the path, without assuming a
disc cap or any filling slope.

## The finite parameter locus

Bezout and the exact infinity multiplicity give n(n-2) finite mutual
intersections for every distinct pair, counted with multiplicity. At a
mutual smooth point with parameters t,u, the tangent directions are
(-1,t),(-1,u). Equality t=u would force b_i=b_j, so every intersection
away from the intrinsic singularities is transverse.

A translated intrinsic singularity of D can lie on another translate
only for finitely many differences b_i-b_j: its x-coordinate is fixed,
and -f'(t) takes that value at finitely many t. Exclude those differences.
Triple intersections form a closed algebraic subset over the distinct-shift
space: the finite mutual intersection schemes have constant degree and
cannot escape to infinity locally while b_i-b_j stays nonzero, by the
preceding uniform infinity calculation. Their finite projection supplies
closed triple-incidence images. Equivalently one may use the projective
incidence scheme and remove its fixed resolved infinity part.

The excluded subsets are proper. Choose b_i inductively: intrinsic
collisions exclude finitely many differences; existing intersections of
the earlier components form a finite set, and each of their x-values
allows only finitely many shifts of the new component through that point.
One may choose each b_i arbitrarily far from earlier choices while avoiding
these finite values. Thus T contains separated configurations. Being a
nonempty Zariski-open subset of the irreducible affine space C^h, T is
path connected.

## Marked pair transport

Along a compact path in T the intrinsic cusps/nodes are merely translated,
the transverse mutual nodes have the ordinary relative charts, and there
are no collisions. The simultaneous infinity resolution above makes the
full boundary a relative SNC divisor with unchanged incidence. The
relative horizontal-vector-field construction used in C/79--82 therefore
gives an isotopy of the resolved pairs along the path. Use the successive
relative blowups along the holomorphic shared-trunk sections described
above, and choose the horizontal fields tangent to the exceptional divisor
and its fibre components. They preserve the full exceptional fibre over
the common infinity point; the resulting transport descends under blowdown.
On the complement the blowup is an isomorphism. This transports the
complement, smooth normal-circle bundles and chosen local branch paths.
This is an argument with the actual embedded pair, not just an assertion
that equal singularity counts imply equal groups.

Choose all finite compact witness loops, relation discs, node/cusp paths
and own-centralizer loops at a separated configuration. Pair transport
carries their inclusions and relations to every parameter in T. If their
component subgroups generate the complement group initially, they continue
to generate it. Normal meridians and the two branches at every node stay
marked; group conjugations from changing global paths are simultaneous.

The transported groups need not commute: C/99 remains valid. This adapter
does not prove a product isomorphism. It only transports the exact finite
core hypotheses needed by the source Euler/disjoint-label contradiction.
No arbitrary nonordinary translate configuration, unequal component shape,
or general reducible divisor is covered.
