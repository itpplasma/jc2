# Same-type coprime unions with smooth mutual contacts: source reduction

Status: AUTHOR-PROOF; fresh independent review required.
Base: 0a1a239997ab16068ce03f3622cc853ceff9be40.

## Claim and precise scope

Let D be a reduced union of k>=2 irreducible polynomial curves D_i of
one coprime coordinate type (r,s), 1<=r<s, in the same coordinates and
with pairwise distinct leading constants kappa_i, in the exact convention
of the reviewed R_k theorem. Suppose every mutual intersection has exactly
two smooth analytic branches belonging to different D_i; its contact order
may be arbitrary finite. Thus mutual points avoid intrinsic singularities
and there are no triple points. Intrinsic singularities are unrestricted
within the R_k component contract.

Suppose D is the COMPLETE nonproper divisor of an actual plane Keller map,
with the reviewed C126 branch-separation interface. Let rho be its
transitive action on mu>1 sheets. Then exactly one component has nontrivial
meridian monodromy, and rho factors through the original complement group
of that component after the other components are filled.

More generally, the proof applies to any transitive finite action satisfying
C126's disjoint branch-normal supports at the mutual points. It proves
commutation of the images of the global component meridian normal closures.
It does not prove that pi_1(C^2 minus D) is a product, nor does it exclude
the remaining one-active-component configuration by itself.

Removed hypothesis of R_k's source reduction: mutual transversality.
New information beyond the local tacnode control: the actual source kills
cross-branch commutators, and distinct weighted infinity points supply
marked global transport to the reviewed transverse product theorem.
Consumer: the one-active-component sector with inactive decorations.

## Coverage subtraction and falsifier

C_20260921_ALL_FINITE_CONTACT_ORDINARY_UNIONS and its cubic-inclusive
extension concern ordinary graph-dual components. The subsequent first-E6
extension also has a prescribed intrinsic-singularity contract. Those
classes remain already excluded; this packet makes no claim of novelty
there. The present reduction allows, for example, intrinsic T(2,5) cusps
and other nongraph-dual coprime components. It is weaker than exclusion.

An explicit new carrier is

    D_1: y^2=x^5,
    D_2: 8(y+1)^2=(x+1)^5.

Both have coprime type (2,5), with distinct kappa 1 and 1/8. Their cusp
points (0,0),(-1,-1) lie off the other component. Substitution
(x,y)=(t^2,t^5) gives

    8(t^5+1)^2-(t^2+1)^5
      =(t-1)^2 (7t^8+14t^7+16t^6+18t^5+10t^4
                 +18t^3+16t^2+14t+7).

The gcd with its derivative is t-1. Thus (1,1) is one ordinary tangency
of order two and the remaining eight mutual points are transverse;
all are smooth points of both components. This is a scope witness, not a
Keller realization or new exclusion.

The cheapest falsifier kills the stronger proposed topological conclusion:
D_1={y=x^2}, D_2={y=2x^2} have distinct type-(1,2) constants. Their union,
after y'=y-x^2, is y'(y'-x^2)=0. Weighted radial retraction gives the
T(2,4) link group <a,b | abab=baba>, which is nonabelian, whereas each
individual complement group is Z. Nonabelianity is witnessed by the
dihedral quotient a=(12)(34), b=(13), where ab has order four. The actual
source interface excludes this overlapping-support action. Thus a
whole-complement product assertion is false even within the broad carrier;
only the source-image reduction below is claimed.

## Reviewed inputs

1. R_k and its one-direction source reduction:
   research/coord-20260922/r3-r6-union-reduction-k/proof.md,
   review-opus/review.md. In the transverse stratum the deletion-induced
   group map to the product of individual complement groups is an
   isomorphism. Its weighted infinity geometry and cone proof are used.
2. C168 local branch-product action construction, its repaired local review
   C169 and global marked-gluing review C170, in
   research/frontier-global-20260920/C/. In particular the deletion maps
   at a contact give the product of individual branch groups, and the
   actual action factors through that product. Common collar and individual
   pair identifications allow gluing with unchanged total action image.
3. C171/C172 explain the collar/exterior construction for their graph-dual
   carrier. Here that construction is supplied afresh using R_k's distinct
   weighted infinity points; their graph-dual infinity assertion is not
   applied to arbitrary polynomial curves.

The finite-good-only infinity shortcut refuted in C186/C187 is not used:
fixed distinct weighted infinity points and the relative resolution below
are the specific additional geometric input.

## 1. A marked small translation

Translate each component by v_i in C^2. In P(1,r,s), these translations
extend as [z:x:y] -> [z:x+v_ix z^r:y+v_iy z^s]. They fix infinity pointwise.
The k infinity points q_i are distinct, and each component is smooth and
transverse to infinity in its local weighted chart, as in R_k. At each
q_i only that component occurs. The local translated pair is the image
under the displayed automorphism of its original pair. Consequently any
resolution of that local pair and the fixed ambient quotient singularity
transports relatively. Since the q_i have disjoint neighborhoods, these
resolutions coexist without shared branch-contact centers or changing
incidence. There is no infinity collision along any sufficiently small
translation segment.

R_k's finite-flat pair intersection argument gives length rs for every
pair throughout the translation space, and the good transverse, no-triple,
no-intrinsic-collision stratum is a nonempty Zariski open subset. It meets
arbitrarily small neighborhoods of zero even when zero is outside it.
Choose v in this stratum, sufficiently small for the following markings.

Choose disjoint balls around all mutual contacts and intrinsic singularities
of D. Their boundary links are transverse and disjoint. Small translations
preserve those boundary properties throughout the segment tv. A single
collar isotopy moves the labeled links. In each contact ball the individual
pieces are smooth disks, and the literal translation near each disk extends
to an individual pair isotopy agreeing with that common collar map. The
horizontal-field and partition-of-unity construction of C171 section 2
applies verbatim: each individual pair is treated separately; no isotopy
of the full singular union inside the ball is claimed. Intrinsic balls
contain only one global component and its literal translate; they can be
identified as entire component pairs, without resolving their singularities.

On the resolved compact exterior of these balls the components are smooth
and disjoint, meeting the fixed infinity boundary with constant resolved
incidence. Relative horizontal fields, extending the chosen collar fields,
give one exterior pair isotopy. Compactness excludes new finite crossings
outside the balls; the relative infinity construction excludes escaping
crossings. Common global connectors, component labels and branch-deletion
maps are thereby fixed. These are exactly C168 sections 4-5's marked data.

## 2. Transport of the action and component normal closures

Write H=rho(pi_1(C^2 minus D)). At a changed contact the two individual
branch groups are Z. C126 supplies disjoint supports for their branch
normal images, so C168/C169 factors the local action through Z x Z.
Compose that same product action with the perturbed deletion maps.
On the common collar it agrees with the original action. Keep the original
action on the exterior and identify intrinsic balls by translation.
C170's van Kampen gluing yields rho_v on the transverse union with

    image(rho_v)=H.

Every global component has a smooth meridian chosen in the common exterior.
Its image h_i is unchanged. For any surjective representation onto H,
the image of the normal closure of that meridian is precisely its normal
closure in H. Thus the original and transported component normal images
are the SAME subgroups A_i=<<h_i>>_H, not merely conjugate abstract groups.

By reviewed R_k, the perturbed complement is the product of the individual
complement groups with its meridians in their labeled factors. Therefore
[A_i,A_j]=1 for i!=j and H=A_1...A_k. This conclusion concerns the original
source action too, by the preceding exact equality of the A_i.

## 3. Only one active factor

Every pair D_i,D_j meets because its finite intersection length is rs>0.
At one such original contact choose the two local meridians a in A_i and
b in A_j. C126 gives disjoint moving supports. Each normally generates its
respective A_i or A_j inside H. Since all other factors commute with A_j,
its normal closure under H equals its normal closure under A_j itself.
The element a commutes with every element of A_j. Hence disjointness of
a and b implies that a fixes the moving support of every A_j-conjugate of
b. Those conjugates generate A_j, so a fixes every point moved by A_j.

The set of points moved by A_j is H-invariant because A_j is normal in H.
If A_j is nontrivial, transitivity implies that this set is all sheets.
Then a is trivial, so A_i is trivial. Consequently two distinct A_i cannot
both be nontrivial. Since H acts transitively on mu>1 sheets, exactly one
is nontrivial. Filling all other components kills precisely their meridian
normal closures by general position and van Kampen. The original rho
therefore factors through the original surviving component complement.

## Boundary, dimension and next gap

The argument consumes the original plane source only through its C126
branch-separation interface. Purely topological actions need not satisfy
it, as the tacnode falsifier shows. It makes no dimension-free invertibility
claim and supplies no contradiction to the three-dimensional control.

Same kappa, mixed coprime types, noncoprime infinity data, mutual intrinsic
collisions and triple points are outside this statement. Some of those
may admit broader adapters; they have not been proved here. No generic
Keller map is constructed. No Euler ledger is evaluated on the perturbed
union. The remaining original single-active component, with its inactive
decorations, still needs an applicable independently reviewed consumer.
