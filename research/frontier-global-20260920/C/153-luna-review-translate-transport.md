# Independent audit: ordinary vertical-translate transport

VERDICT: REPAIR (the geometric mechanism is sound after one exact scope
repair and one relative-resolution detail is made explicit).

## REVIEWED SCOPE

Frozen adapter:
/tmp/codex-vertical-translate-transport.md

SHA-256:
432886b09247d69c17cea3f5d942893890dd846f51a3572b8a063f17c2b59aff

I reviewed only the transport adapter: the infinity expansion and contact
order, the finite good locus, simultaneous SNC resolution including the
infinity line, and marked relative pair transport using the previously
reviewed C79--82 construction. I did not review the separated-core Euler
consumer, any product decomposition, or any filling assertion.

## FIRST BAD BRIDGE

As literally written, the definition of T is incompatible with the
infinity calculation in the same packet. Every distinct pair of translates
has contact order 2n at the common point at infinity, so that intersection
is not transverse. For h>=3, all h translates also meet at that point
before resolution. Thus, if “all mutual intersections are transverse” and
“no triple intersections” include the projective infinity point, T is empty,
contradicting the claimed nonempty locus.

This is an exact scope/quantifier defect, not a failure of the finite
transport mechanism.

## INFINITY CALCULATION

The displayed expansion is correct. For a monic degree-n graph dual, in the
chart U=x/y, V=1/y at [0:1:0],

  V=g(U)=a U^n+O(U^(n+1)),   a != 0.

Under y -> y+b,

  U' = U/(1+b g(U)),   V'=g(U)/(1+b g(U)).

Inverting U' as a function of U and expanding gives

  g_b(U)=g(U)+b g(U)(U g'(U)-g(U))+O(U^(3n)).

Since U g'(U)-g(U)=(n-1)a U^n+O(U^(n+1)),

  g_b(U)-g_c(U)
    =(b-c)(n-1)a^2 U^(2n)+O(U^(2n+1)).

Therefore each translate has contact n with V=0 and every distinct pair
has exact mutual contact 2n. The leading coefficient is nonzero, so no
additional infinity degeneracy occurs while the b_i remain distinct.

The Bezout count is also valid after stating the standard homogenization:
the graph-dual closure has degree n and distinct vertical translates have no
common component. Hence two translates meet with total multiplicity n^2,
of which 2n is at infinity, leaving n(n-2) finite intersections counted
with multiplicity.

## EXACT REPAIR OF THE GOOD LOCUS

Replace T by the finite good locus T_fin in the ordered configuration
space Conf_h(C) (and use its finite symmetric quotient only if unordered
parameters are intended):

- b_i != b_j;
- every finite mutual intersection is at smooth points of both components
  and is transverse;
- no finite triple intersection occurs;
- no finite intrinsic cusp or node of one translate lies on another.

The fixed non-transverse infinity contact and the fixed h-fold infinity
incidence are deliberately allowed and are resolved once and for all.

With this definition, the algebraic openness argument is valid. Intrinsic
singularities are finite, and a fixed singular point can lie on another
translate for only finitely many shift differences because a vertical fiber
of the graph dual is finite. At a finite smooth mutual intersection the
normalization parameters t,u give tangent directions (-1,t),(-1,u);
t=u would force b_i=b_j, so all remaining finite intersections are
transverse.

For triples, use the projective intersection family together with the
relative infinity resolution below. After the common infinity part is
removed, each pair-intersection scheme is finite over Conf_h and has
constant length n(n-2). Its finite triple-incidence projection is therefore
closed. Removing these closed incidence images and the finite intrinsic
bad-difference sets gives a Zariski-open T_fin.

The separated configuration exists by induction on h. After choosing the
earlier shifts, their finite pairwise intersection set is finite; for a new
shift, passing through any such point forbids only finitely many values.
The intrinsic singularity conditions also forbid finitely many values.
Choose outside this finite set. Thus T_fin is nonempty. Since it is a
nonempty Zariski-open subset of the irreducible configuration space, it is
connected and, as a complex manifold, path connected.

## SIMULTANEOUS RELATIVE SNC AT INFINITY

The infinity expansion supplies a relative blowup construction. Blow up the
common smooth tangent trunk through the order-n contact with the line
V=0. Continue blowing up the common strict-transform point of the
translated branches until their order-2n coefficients separate them.
At that stage their positions are the distinct values
(n-1)a^2 b_i. The line has already separated at its order-n coefficient.
The remaining terminal blowups, if needed, are the same relative
normal-crossing operations for every point of T_fin.

The centers are holomorphic sections over T_fin, and the resulting full
transform of the line, all D_i, and the exceptional curves is a relative
SNC divisor with constant incidence. This is the needed simultaneous
resolution; it must be stated as a relative blowup, not inferred from the
number 2n alone.

## MARKED RELATIVE TRANSPORT

On the resolved family, finite intrinsic cusps/nodes have the C79--82
ordinary product charts, finite mutual intersections have the standard
transverse XY=0 chart, and the infinity divisor has the relative SNC
charts just constructed. The C79--82 horizontal-vector-field and
partition-of-unity argument then gives a genuine relative embedded-pair
transport along any compact path in T_fin. Choose the fields tangent to the
exceptional fibers; the transport descends through the blowdown, and on the
complement the blowup is an isomorphism.

This transports component labels, positive normal meridians, peripheral
loops, node branch labels, and selected compact witness loops/relations.
Basepoint paths induce only the one simultaneous conjugation expected from
marked pair transport. The argument is about the actual resolved embedded
pair, not about equal singularity counts, and it asserts no commuting
product decomposition and no disc filling or guessed slope.

## REPLACEMENT ARGUMENT

Use T_fin above and explicitly include the relative infinity blowup and
blowdown-compatible horizontal fields. With those two statements inserted,
the claimed transport from a sufficiently separated member to every
ordinary vertical-translate configuration in T_fin follows.

## CONDITIONAL SUFFIX THAT SURVIVES

After this repair, all compact finite-core generators and actual local
node/cusp/retained-test relations available at a separated configuration
transport to every member of T_fin. Any downstream separated-core Euler
contradiction may consume this adapter under its own hypotheses.

## NON-CLAIMS AND REOPENING

No assertion is made for configurations with finite triple/singular
collisions, for higher/nonordinary singularities, or for arbitrary
reducible divisors. Reopen if the relative infinity centers fail to be
holomorphic sections, if residual pair intersections are not finite over
T_fin, or if the C79--82 marked pair fields cannot be chosen tangent to the
exceptional fibers. No repository files were edited.

## FINAL V2 RECHECK

The author clarification
/tmp/codex-vertical-translate-transport-v2.md
has SHA-256
3aff1a9b7bf1f88c228ef7148943c3a692038e8f95e23d9e76a9d6b5e32e349b.

VERDICT: PASS, scoped to v2 and to ordinary vertical translates of one
fixed monic ordinary graph dual.

The v2 text explicitly defines T as the finite affine good locus, so the
prior literal emptiness defect is repaired: the unavoidable infinity contact
and common infinity incidence are allowed rather than incorrectly excluded.
It also explicitly supplies the missing relative-resolution datum: the
successive shared-trunk blowup centers are holomorphic sections, and the
horizontal fields preserve each full exceptional fibre and descend through
blowdown. Together with the checked exact 2n contact expansion, this closes
the prior repair conditions. The finite incidence/properness argument and
C79--82 marked transport are now at the required scope.

The original report's initial REPAIR verdict is therefore superseded by this
scoped PASS. No product assertion, filling slope, or differing-shape
generalization is being imported.
