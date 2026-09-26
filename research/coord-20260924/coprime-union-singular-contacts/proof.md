# Coprime unions through arbitrary finite branch contacts

24 September 2026. AUTHOR-PROOF; independent review pending.
Reader: the union-source coordinator and an independent proof reviewer.

## Claim and removed hypotheses

Let D be a reduced union of k>=2 irreducible polynomial curves D_i of one
coprime coordinate type (r,s), 1<=r<s, in one coordinate system, with
pairwise distinct leading constants kappa_i in the reviewed R_k convention.
Allow arbitrary finite mutual contacts: tangencies, triple or higher
points, and contacts at intrinsic singularities of one or several components.
The intrinsic component singularities are unrestricted within R_k's
polynomial-curve contract.

Suppose D is the complete nonproper divisor of an original plane Keller
map, with the reviewed C126 finite-normalization, full-boundary and
no-isolated-omission interface. Then exactly one global component has
nontrivial meridian monodromy. The original action factors through the
original complement group of that component after filling the others.

The same reduction holds for a transitive finite action on more than one
sheet satisfying the full C126 disjoint branch-normal support condition
at every original mutual point. For actual sources the transported retained
local systems also retain their original labels and peripheral markings.

This removes the smooth-two-branch and no-intrinsic-collision restrictions
of the reviewed coprime-union-contacts theorem. It remains a reduction,
not an exclusion of the surviving active component. The original full
complement group is not asserted to be a product. All original nonabelian
branch factors are retained throughout the construction.

## First falsifier: cusp through another component

The smallest test consists of the same-type (2,3) curves

    D_1: y^2=x^3, D_2: (y+2)^2=4(x+1)^3.

Their constants are 1 and 4. D_1 has a cusp at (0,0), lying on the smooth
part of D_2, whose slope there is 3. The other cusp (-1,-2) is off D_1.
On D_1's normalization (x,y)=(t^2,t^3), the intersection equation is

    -t^2(3t^4+12t^2-4t+12)=0.

The polynomial has derivative gcd t: there is intersection multiplicity
two at the cusp and four other transverse smooth intersections. Translating
D_2 vertically by delta=1/100 gives six distinct transverse smooth
intersections and avoids both cusp points. The local cusp piece remains
its original cusp; it is not smoothed or replaced by two analytic branches.

At that cusp-through-smooth point, C168's deletion target is

    K_cusp x K_smooth = B_3 x Z,

not Z^2. On five letters let a=(12), b=(23), c=(45). The cusp meridians
satisfy aba=bab and do not commute; c commutes with both and has disjoint
moving support. Through C168's surjective deletion map this gives a
nonabelian local action satisfying the branch separation needed here.
Thus replacing each analytic branch group by its abelianization would
destroy permitted action data. This is a local control, not a transitive
global Keller action or a Keller source.

A scope witness beyond the ordinary graph-dual cases is

    D_1: y^2=x^5, D_2: (y+2)^2=4(x+1)^5.

Its cusp-through-smooth contact has equation

    -t^2(3t^8+20t^6+40t^4-4t^3+40t^2+20)=0.

The derivative gcd is again t; the other eight intersections are smooth
and transverse, and the other cusp is off D_1. The same delta gives ten
simple intersections. The T(2,5) cusp factor has a nonabelian dihedral
quotient on five letters, disjoint from a smooth transposition on two
more letters. Exact polynomial and permutation checks are in check.py/log.
The check rejects a mutant whose smooth factor overlaps the cusp support.
None of these checks is offered as an actual-source existence test.

## Reviewed dependencies and precise new geometry

R_k and its scoped independent review give the deletion-induced product
theorem for transverse same-type unions with distinct kappa, finite-flat
pairwise intersection length rs throughout the component translation family,
and a nonempty generic transverse/no-triple/no-intrinsic-collision locus.

C168 with local repair C169 gives the actual marked quotient

    q:L -> product_beta K_beta,
    ker(q)=<<[N_beta,N_gamma]: beta!=gamma>>,

where beta ranges over analytic branches at one original contact and K_beta
is the full individual branch knot group. C126's disjoint branch-normal
supports make the original action factor through q. C169 proves retained
invariance under the full own peripheral group and every other branch
factor by actual prime continuation, not by meridian fixation alone.

C170 supplies global action/retained-system gluing once common collars,
individual branch-pair maps and one compatible exterior identification
are given. C171/C172 supplies a reviewed vector-field construction of
such branch maps for its graph-dual geometry. Below that finite construction
is extended to arbitrary translated analytic germs, and the fixed infinity
geometry is supplied by R_k, not by the graph-dual infinity adapter.

## Fixed weighted infinity and translation choice

For translation vectors v_i in C^2 let D_i(t)=D_i+t v_i, 0<=t<=1.
In P(1,r,s), the componentwise translation extends as

    [z:x:y] -> [z:x+t v_ix z^r:y+t v_iy z^s].

It fixes infinity pointwise. The distinct q_i there are smooth ambient
points: their x,y coordinates are nonzero and gcd(r,s)=1. Each D_i closure
is smooth and transverse to infinity at q_i under the R_k contract.
Choose disjoint neighborhoods of the q_i. Only one curve occurs in each,
so its literal translation transports its entire local pair relative to
the fixed infinity divisor. Outside these neighborhoods the curves avoid
infinity. Resolve any ambient weighted quotient singularities once;
they lie away from these q_i and the curve germs. This yields constant
labelled infinity incidence for every sufficiently small translation,
not merely for finite-good parameter values.

The generic translation locus supplied by R_k is nonempty Zariski open in
C^(2k); it is dense in every neighborhood of zero. Choose v in it, small
enough for all constructions below. Its segment need not remain generic.
All pairwise intersection lengths stay rs, and the fixed separated q_i
prevent mutual intersections escaping to infinity. The finite-good-only
infinity shortcut refuted by C186/C187 is therefore not used.

## One common collar, separate singular branch maps

Choose disjoint small closed balls around every original intrinsic
singularity and mutual point. Their boundary spheres meet every analytic
branch transversely, and all boundary link components are disjoint and
labelled by their analytic branch and global component. A singular
irreducible branch contributes one knot even when a transverse slice
contains several meridians.

For sufficiently small v and every t in [0,1], each individual branch
piece is its literal translate restricted to the fixed ball. Its singular
point stays inside. On a fixed thin outer collar, all branch pieces are
smooth, mutually disjoint, and transverse to the boundary. Compactness
makes these properties uniform in t. Their moving labelled boundary link
therefore admits one common ambient sphere isotopy. Extend its velocity
over the thin collar so that the vector (partial_t,V) is tangent to each
moving branch surface and tangent to the fixed sphere. Such extensions
exist in disjoint tubular neighborhoods of the smooth collar pieces;
patch off the pieces. This gives a single chosen collar map for the union.

Fix one original analytic branch beta belonging to D_i. In a small moving
neighborhood of its singular point take the literal translation velocity
V=v_i. This preserves its full analytic germ, with no assumption on its
Puiseux pairs, multiplicity, or knot group. On its remaining smooth
annulus choose any horizontal ambient field for the translated branch.
Near the boundary use exactly the previously chosen common collar field.
On overlaps every field satisfies the same affine linear tangency
condition for the moving smooth branch. A partition of unity preserves
that condition and matches the prescribed fields near the singular point
and outer collar. Its time-dependent flow on the compact ball is an
individual pair isotopy (B,beta(0)) -> (B,beta(t)), equal to the common
collar map on the full collar. There is no singular vector-field extension
problem at the cusp: the field is literally constant translation there.

Do this separately for every analytic branch. Branches of one intrinsic
singularity share their global component's translation, but their pair
maps are only required to agree on the common collar. Different branches'
interiors may intersect or separate differently; no common full-union
isotopy of the balls is claimed. This works equally for cusp-through-branch,
several singular branches at one point, or any finite number of branches.

Because the individual maps equal the same map on the entire collar,
each filling/deletion diagram commutes as a diagram of spaces, with common
basepoint, connectors, positive meridians and peripheral tori. Retain each
individual branch's full knot group K_beta in that diagram. This is the
new geometric input for C168--C170.

## Exterior and global action transport

Remove the ball interiors from the resolved weighted compactification.
The remaining component pieces are smooth and disjoint, with the fixed
infinity incidence just established. These facts persist for the entire
small segment: an unwanted finite collision would have a limit outside
the original contact balls, and a collision escaping compact affine sets
would contradict the separated infinity neighborhoods.

On this compact exterior choose horizontal fields for the disjoint smooth
component pieces, tangent to the fixed infinity divisor and extending
exactly the chosen collar fields. Near q_i use the corresponding weighted
translation field; it fixes infinity. Off the disjoint component pieces
extend and patch the fields. On the fixed ambient resolution use the
identity near its exceptional sets away from the curves. Partition of
unity preserves these tangency constraints. The flow gives one labelled
exterior pair identification, with compatible normal bundles and common
global connectors, whose restrictions are all the chosen collar maps.

At each original contact let bar_rho be the full branch-product action
provided by C168/C169. On the perturbed ball compose this same bar_rho
with deletion to its individually identified branch groups. Deletion is
surjective even though the perturbed branch pieces no longer meet at one
point: filling other pieces is onto by general position, and the normal
closure of a meridian maps onto its whole individual branch factor and
trivially to all others. Thus the perturbed and original local actions
have exactly the same image. Their collar restrictions agree by the
commuting deletion diagrams. Keep the original action on the identified
exterior. C170's van Kampen gluing then gives

    rho_v:G_v -> Sym(Omega), image(rho_v)=image(rho)=H.

C169's full peripheral invariance similarly glues the retained local
systems on the same labelled Omega. This does not assert a polynomial
source for the perturbed target. No Euler characteristic is assigned to
transported cover data, and no abelianization of H has been taken.

## Original component normal images and one active component

Choose a meridian of each global D_i in the common exterior and call its
unchanged image h_i. Its original and perturbed global normal-image
subgroups are the same A_i=<<h_i>>_H, since both representations surject
onto exactly H. At the translated generic union R_k supplies the marked
product with component i's meridian in factor i. Consequently

    [A_i,A_j]=1 for i!=j, H=A_1...A_k,

as statements about the original action too.

Every pair D_i,D_j meets, since its finite intersection length is rs>0.
At any one original meeting choose an analytic branch of each component
and a smooth local knot meridian a,b of those branches in one local frame.
They lie in A_i,A_j and normally generate those subgroups in H. Even if
the branches are singular or other branches meet there, C126 gives
disjoint moving supports for a and b. The element a commutes with all
of A_j. Its fixed set is therefore A_j-invariant and contains supp(b).
Conjugates of b by A_j normally generate A_j, because the other commuting
global factors do not enlarge its conjugacy class. Hence a fixes the
entire set moved by A_j. That set is H-invariant; transitivity makes it
all of Omega whenever A_j is nontrivial. Then a=1 and A_i=1. Thus at most
one A_i is nontrivial; transitivity on more than one sheet gives exactly one.

Filling all other original components kills precisely their meridian
normal closures. The original action therefore factors through the
original surviving component complement. Index-one missing components
remain in the actual finite normalizer; they have not been discarded
from the original source data.

## Scope, controls and provenance

The prior all-contact ordinary and first-E6 graph-dual union results are
subtracted; this theorem extends the same-type coprime reduction, allowing
arbitrary intrinsic analytic germs and singular mutual incidences. The
(2,5) cusp-through-component example is outside the ordinary smooth-contact
reduction and supplies a concrete new incidence, not a Keller realization.
The earlier tangent-parabola countercontrol still refutes a full-product
claim for the original complement. The nonabelian local cusp action above
specifically refutes replacing a singular branch factor by Z.

Same kappa, mixed types, noncoprime infinity, and absence of the C126
actual-source contract remain outside the theorem. The three-dimensional
normalization control has neither this plane-curve boundary nor the C126
plane source interface. No unrestricted JC2 or single-active exclusion
is claimed. The consumer is the original sole-active component sector
with all inactive decorations and retained labels preserved.

freeze.json records the base and exact patch digest, proof/check hashes,
and the pinned R_k, C126, C168--C172, C186--C187 and prior smooth-contact
proof/review inputs. Each computation uses exact arithmetic and runs with
timeout 120. Only this research packet is owned by the author.
