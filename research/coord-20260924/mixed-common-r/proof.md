# Mixed second degrees with a common projection degree

24 September 2026. AUTHOR-PROOF, not yet independently reviewed.
Base: 22ab5f66124dcb48d133a94acf256a33e9284522.

## Claim, source contract, and first falsifier

Fix an integer r>=4 and finitely many finite birational polynomial
normalizations D_i=(p_i,q_i)(A1) in ONE target coordinate frame, with
(deg p_i,deg q_i)=(r,s_i), s_i>r, gcd(r,s_i)=1, and pairwise distinct s_i.
Put G_i=pi_1(C² minus D_i), with compatible basepoints and positive meridians.

(T) If all mutual intersections are transverse smooth branch intersections,
away from intrinsic singularities, with no triples, the deletion map

    pi_1(C² minus union_i D_i) -> product_i G_i

is an isomorphism preserving component meridians and boundary inclusions.
Consequently generic translates of every fixed tuple have commuting
component meridian normal closures in their full affine complement.

(R) Under the FULL reviewed C126 and C168--170 actual-source/retained-label
interfaces, an arbitrary-contact COMPLETE original Keller nonproper divisor
of these types has exactly one active component. The original transitive
nonabelian action factors through that original component complement,
retaining every missing-prime and peripheral marking in the same normalizer.

(E) For r>=5, impose on EVERY component the admitted mixed-fold/cusp carrier:
p_i' has r-1 simple roots c_ij; each critical image has exactly one
normalization preimage and is either a smooth fold (a_ij=0) or an isolated
A_(2a_ij) cusp (a_ij>0). Every other intrinsic singularity has exactly two
smooth branches. Require s_i>=2 sum_j a_ij+2r+1 for every i. Then (R),
under the reviewed saturated-source and same-normalizer branch-separation
contracts of higher-r-folds, excludes this complete original divisor.
All intrinsic isolation conditions are within D_i: another component may
pass through a fold or cusp, and arbitrary mutual multiple contacts remain
allowed. No admission of an arbitrary source to these component profiles
is asserted. The mixed-fold consumer is reviewed only for r>=5: this packet
proves (T),(R) at r=4 but does not manufacture a quartic fold consumer.

This is the common-r extension of the repaired mixed-trigonal product.
The removed hypothesis is r=3, not coprimality or distinct second degrees.
The first falsifier is a noncommuting global action of generic cones
(4,5)/(4,7), or a failure of the genuine divisor-meridian filling for r>3.
A local tube group or finite action census would not decide (T).
The calculation below tests the exact global construction with symbolic r;
it uses no computation whose cutoff is promoted to a theorem.

## 1. Infinity geometry and nonempty generic loci

At the common projective infinity point use u=x/y,z=1/y. The i-th branch
has primitive orders (s_i-r,s_i), since gcd(r,s_i)=1. This is its single
Puiseux pair (possibly a smooth branch). Different s_i give different
slopes, so

    I_infinity(D_i,D_j)
      = min(s_j(s_i-r),s_i(s_j-r))
      = s_i s_j-r max(s_i,s_j).

Its intersection with the infinity line has order s_i. Hence individual
branch types, all pairwise contacts, and contacts with that line are fixed
under translations and the weighted degeneration in section 3. The quoted
labelled equisingular triviality/plane embedded classification in the pinned
SE and mixed-trigonal proofs supplies the simultaneous marked infinity
identification. This uses those exact reviewed topology inputs, not an
inference from finite-goodness. Bezout leaves r max(s_i,s_j)>0 affine
intersection multiplicity for each pair.

For cones K_i={y^r=c_i(x-a_i)^(s_i)}, take nonzero c_i and distinct a_i.
Generic choices give only mutual transverse nodes, avoid other apices and
avoid triples. Indeed the graph equation has degree max(s_i,s_j), and a
multiple root away from apices must satisfy

    s_i/(x-a_i)=s_j/(x-a_j).

This fixes one candidate x and a proper algebraic condition on parameters.
Triple incidences are proper by varying the third centre. The good locus
is a nonempty Zariski open of (C*)^k x Conf_k(C), hence connected. The
constant infinity calculation makes the full marked group constant there.

## 2. Full mixed cone group for arbitrary r

Order s_1=S>s_2>...>s_k. Choose a_1=0,c_1=1 and c_j=epsilon d_j for
j>1. Choose distinct nonzero a_j and nonzero d_j generically so
 e_j=epsilon d_j(-a_j)^(s_j) are distinct nonzero heights. On a sufficiently
small fixed strip |x|<delta each lower graph B_j=c_j(x-a_j)^(s_j)
is close to e_j relative to their gaps and misses 0 and other lower graphs.
Flatten B_j to e_j linearly. The S roots of x^S=B_j,t stay in the strip
and simple: Rouche counts S roots of size comparable to epsilon^(1/S),
and Sx^(S-1) dominates B_j,t'=O(epsilon) there. Since s_j<S these are all
roots. This entire step is independent of r.

The COMMON cover Y=y^r makes the downstairs divisors graphs
D={Y=0}, A={Y=x^S}, B_j={Y=c_j(x-a_j)^(s_j)}. Let U be their complement.
A full regular x-fibre generates pi_1(U) by monic affine van Kampen.
The strip contains that fibre, so its group surjects onto the full group.
After flattening it has the group of

    N={Y!=0,e_2,...,e_k; x^S!=Y}.

All critical x-values of this constant-height model are inside the strip.
Project N to B=C minus {0,e_2,...,e_k}. The fibre group is F_S; the global
section x=0 splits the extension over the free group F_k. Let gamma,h_j
be its lifts about 0,e_j. The h_j centralize F_S because the bundle AND
section extend across e_j over C*. Gamma links both D and A and MUST NOT
be used as a D-meridian for filling. Choose instead a genuine D-meridian
g at (x_*,0), x_*!=0, with projected access stem that of the base generator
about zero. It differs from gamma by a fibre element. Since the base is
free, g,h_j still define a splitting. The g-action differs from rotation
by an inner automorphism; only its preservation of F_S is needed.
The h_j are actual lower graph meridians. Strip isotopy preserves these
labels and the genuine D-meridian. This retains the repaired decisive map.

The unramified cover away from y=0 is classified by D-linking modulo r.
Restoring y=0 yields

    Gbar=pi_1(U)/<<g^r>>, M=ker(Gbar -> C_r).

The normal closure of g^r within the original linking kernel is the same
as in pi_1(U): its coset representatives are powers of g, which commute
with g^r. Thus this is precisely the full upstairs complement group M.

Let A_0 be the image of F_S in Gbar. It is normal. Let B_0 be generated
by g^m h_j g^(-m), 0<=m<r, j>1. The homomorphism

    Q=C_r * F_(k-1) -> Gbar

sends the named generators to g,h_j; it need not be injective. The kernel
of Q -> C_r has Schreier generators exactly those g^m h_j g^(-m), with
transversal 1,g,...,g^(r-1). The remaining Schreier transition is g^r=1.
Thus B_0 is normalized by g and every h_j. Each generator centralizes
A_0, since h_j does and A_0 is g-invariant. It is therefore normal in
Gbar. A_0 B_0=M: their quotient leaves only g of order r, whose order is
exactly r by the linking map. These are exactly the meridian normal
closures of K_1 and the combined lower cones in the upstairs group.

Deleting components gives M/B_0=L_1=T(r,S) and M/A_0=M_rest. Inductively
M_rest=product_(j>1) L_j, with L_j=T(r,s_j); the case k=1 is the torus
knot complement. Thus the full deletion map is onto with central kernel
Z=A_0 intersect B_0. It induces the identity on labelled H_1=Z^k.
The central-extension five-term sequence identifies Z with the cokernel
of H_2(M)->H_2(product_i L_i). Each torus knot group has H_2=0; Kunneth
gives one cross-meridian generator per component pair in the target.
Every pair has r max(s_i,s_j)>0 actual transverse nodes. Its node torus
maps to that cross generator and zero in other factors. Hence this H_2
map is onto, Z=0, and the full marked cone product follows.

As the first r=4 diagnostic, y^4=x^7 and y^4=(x-1)^5 have graph contacts
x^7=(x-1)^5. A multiple root must be x=7/2, which fails the equation
(7^7 != 4*5^5); 0,1 are not roots. Thus there are seven simple nonzero
heights and 28 transverse upstairs mutual points, away from both apices.
The preceding full-group argument gives T(4,7) x T(4,5) and rules out
any noncommuting global action of this diagnostic. This conclusion uses
the global argument, not the contact count alone. No primality of r was
used anywhere; composite r is covered by the same Schreier calculation.

## 3. Fixed shapes and compatible boundary maps

Write leading coefficients alpha_i,beta_i. In one fixed plane use the
polynomial family

    eta_i,epsilon(t)=(epsilon^r p_i(t/epsilon)+a_i,
                     epsilon^(s_i) q_i(t/epsilon)+b_i).

For epsilon!=0 each component separately is an affine dilation/translation
of D_i. This is a family of unions, not a common ambient automorphism.
Its good mutual-node locus in C* x C^(2k) is nonempty Zariski open and
connected. Intrinsic singularities keep their types. At infinity the
leading coefficient in u as a function of z is alpha_i beta_i^(-r/s_i);
the epsilon powers cancel. Thus section 1 fixes the entire labelled
infinity resolution. The same reviewed equisingular transport identifies
all full complements and deletion markings on this good locus.

At epsilon=0 choose b_i=0 and generic distinct a_i. The cone coefficients
are c_i=beta_i^r/alpha_i^(s_i). Take disjoint small weighted balls about
the apices with respective weights (r,s_i). Only that component meets
its ball. Outside them, sufficiently small epsilon preserves all mutual
nodes and the smooth pieces; the constant simultaneous infinity resolution
controls the end. Their r max(s_i,s_j) intersections exhaust Bezout, so no
extra mutual intersection can escape. The inner group is G_i: inverse
individual dilation identifies the fixed ball with an expanding weighted
ball for D_i, and the reviewed coprime tame end gives the meridian-preserving
surjection L_i=T(r,s_i)->G_i. This single-component input was already
proved for general coprime (r,s), not only for trigonal types.

Gluing the interiors to the cone exterior therefore gives

    (product_i L_i)/<<ker(L_i->G_i) in factor i>> = product_i G_i.

The boundary maps are the coordinate inclusions: delete other cones to
identify boundary i with L_i, while deletion of i kills its meridians in
each other factor. This is the marked full deletion map in (T).
The common cyclic cover, infinity contact formula, simultaneous union family,
and these boundary maps explicitly account for every occurrence of r.

## 4. Arbitrary mutual contacts and the original source

For arbitrary original finite contacts translate the components slightly
into the good locus. Use the reviewed singular-contact construction's
common labelled contact collars and individual analytic-branch pair maps.
Near a singular branch its map is literal translation; maps agree on the
whole common collar. This local construction has no numerical dependence
on the projection degree. At infinity use section 1's simultaneous marked
resolution rather than distinct weighted points of one fixed type.

Under the exact C126/C168--170 contracts, transport the original action
and retained/peripheral systems to the perturbed complement with identical
nonabelian image H. The normal closures A_i of original component meridian
images are unchanged. By (T) they commute pairwise. Every pair of original
components has positive finite intersection length by section 1. The full
C126 finite-normalizer branch separation gives disjoint local branch
supports at such a meeting, including singular or multiple contacts.
The reviewed one-active group argument, with these full interfaces, leaves
at most one nontrivial A_i. Transitivity on mu>1 sheets leaves exactly one.
Filling inactive components factors the original action through the original
surviving D_i complement. This proves (R) and supplies the consumer without
constructing a new source or abelianizing its action.

For clarity, the source rings and spaces are the original
R=C[P,Q] inside S=C[x,y], A the integral closure of R in Frac(S), and
Y=Spec(A). Keep pi:Y->Spec(R), U=Et(pi), and all missing primes fixed.
The comparison of complement actions does not replace Y or manufacture
retained labels from a finite permutation representation.

Under (E), whichever component survives meets EVERY hypothesis of the
reviewed higher-r-folds theorem: common r>=5; coprime pair; exactly r-1
simple projection critical points; intrinsic isolated folds/cusps; all
other intrinsic singularities two smooth p-regular branches; and the
component's bound s_i>=2 sum a_ij+2r+1. The intrinsic isolation forces
p-regularity at remaining selfcontacts. Another original component through
a critical image becomes an inactive decoration, which the original
sole-active source contract permits. No perturbation is used to decide
which source primes are retained or omitted.

That theorem gives, for the unchanged action on the surviving component,

    mu <= w + sum_(a_ij>0) delta_ij.

It includes arbitrary allowed smooth selfcontacts through its marked
contact quotient. Fold edges contribute zero. Its original saturated
source identity, on the same Y and counting all index-one omissions u, is

    mu-w-sum_(a_ij>0) delta_ij = 1+u > 0.

This contradiction proves (E). The auxiliary translated union is never
asserted to be a Keller image and receives no Euler budget. The component
hypotheses apply to all components so they apply to the unknown survivor;
one could instead assume them only after independently identifying it.

## 5. Controls, scope, and review handoff

The equal-slope C186/C187 family is a concrete hostile control: good finite
mutual geometry does not fix infinity contact. Here pairwise different s_i
makes the first differing order unavoidable, giving the exact formula in
section 1. The earlier local-section error is excluded explicitly by the
global zero section and its corrected D-meridian lift. The r>=5 fold proof's
full-discriminant control still governs its component path frame; no tube
frame is substituted for a full complement group. Pairwise commutation is
proved in one full group, not inferred from unrelated local products.

(T) and (R) have no upper bound on r, s_i, number of components, contact
orders, sheet degree, or missing-prime indices. (E) adds the explicit
component profile and degree bounds. Equal s_i, unequal first degrees,
noncoprime types, nonsimple critical points, and intrinsic fold collisions
are outside this packet. At r=4 the topological theorem remains valid;
applying any separate quartic consumer requires that consumer's exact
profile and degree hypotheses. General source admission remains open.

The dimension-two feature is the plane curve/link and one-dimensional
projection-fibre geometry together with the original planar saturated
source budget. Nothing supplies these interfaces for the three-dimensional
control. No unrestricted JC2 closure follows.

The proof depends on the pinned reviewed mixed-trigonal cone construction,
general coprime single-component tame ends, labelled infinity transport,
arbitrary-contact source transport, and the higher-r fold consumer.
The generalization changes the decisive cover to degree r, its Schreier
kernel, its infinity slopes, and its source application; it needs fresh
independent review. freeze.json records exact base, patch, and dependencies.
No authoritative documents, commits, or pushes are made by this packet.
