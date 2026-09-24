# Same-type trigonal unions: original-source exclusion

Status: AUTHOR-PROOF, independent review pending.
Base: a0e9639ee5278ca8d550477c7e6b098dbde3d757.
This is an assembly of reviewed theorems, not a new complement presentation.

## Exact statement

Let D be the COMPLETE nonproper divisor of a hypothetical polynomial plane
Keller map F of field degree mu>1. Suppose D is a reduced union of k>=2
irreducible polynomial curves D_i of the same coprime coordinate type
(3,s), s>3, in one common target coordinate frame, with pairwise distinct
weighted leading constants kappa_i in the convention of the reviewed R_k
theorem. The polynomial parametrizations are finite birational normalizations.
Assume every D_i has exactly two isolated unibranch A_even cusps (positive
indices), and all its other finite singularities are contacts of exactly
two smooth branches. Every mutual intersection of distinct components has
exactly two smooth branches, avoids their intrinsic singularities, and
has arbitrary finite contact order. There are no triple points.

Under the reviewed actual-plane source interfaces used by the two imported
theorems below, this carrier is impossible. No bound on s, k, contact orders,
mu, residue degrees, or index-one missing primes is imposed.

## Imports and coverage subtraction

R: C_20260924_COPRIME_UNION_SMOOTH_CONTACT_SOURCE_REDUCTION,
research/coord-20260924/coprime-union-contacts/proof.md and
review-luna-low/review.md. This reviewed reduction requires D complete,
same coprime type, distinct weighted ends and only smooth two-branch mutual
contacts. It concludes that exactly one component has nontrivial generic
meridian, and the ORIGINAL action factors through that component complement.

T: C_20260924_R7_SOLE_ACTIVE_TRIGONAL_UNIFORM_EXCLUSION,
research/coord-20260924/r7-nodal-quotient-gate/proof.md, with separate
review-luna-algebra/review.md and review-luna-topology/review.md. It excludes
one active degree-three-projection component with arbitrary inactive
complete-divisor decorations, using the original saturated source.

S: research/connector-20260923/multi-active-saturation/proof.md and its
review-luna/review.md; the local branch-factor details are also in
research/connector-20260923/multi-active-fixed-core/proof.md and its
review-luna/review.md. These are the source interfaces imported by T.

The ordinary/cubic/exact-first-E6 graph-dual all-contact union classes
C_20260921_ALL_FINITE_CONTACT_ORDINARY_UNIONS,
C_20260921_CUBIC_INCLUSIVE_ORDINARY_UNIONS and
C_20260921_ALL_CONTACT_CUBIC_FIRST_E6_UNIONS are already excluded. Their
intersection with this statement is not new. The transverse case also
already follows by composing reviewed R_k with T. The present assembly
makes the smooth higher-contact extension of that composition explicit;
it does not claim novelty for each low-degree or graph-dual member.

## 1. Reduction stays on the original source

Apply R to the complete divisor D. Its conclusion concerns the original
representation rho, not merely the representation constructed on a nearby
translated union. It gives a unique j with nontrivial component meridian
normal image. Filling D_i for i!=j gives a surjective complement-group map
through which rho factors. Consequently the factored action has precisely
the original image and remains transitive on the same mu sheets.

A component's nontrivial generic inertia is equivalent to containing the
image of a ramified missing prime: its inertia permutation consists of
cycles with lengths equal to those primes' normal indices, with their
residue multiplicities. Thus the complete ACTIVE support of the original
finite normalizer is B=D_j. The COMPLETE nonproper divisor is still D.
We do not assert D_j is the complete nonproper divisor and do not produce
a new Keller map by filling components. T explicitly permits this distinction.

## 2. Retained sheets, contacts and Euler budget survive

Keep the original finite normalizer pi:Y->A2 and its marked original
source X=A2. Let U=Et(pi) and let u be the number of index-one missing
primes. S gives chi_c(U)=1+u. Every index-one missing prime is included,
even one mapping to an inactive D_i. In particular U is not relabelled A2.

Over A2 minus B, pi is etale and the same transitive action is defined.
For a generic meridian of B let w be its moved-sheet count. Its fixed
sheets count points of U above the generic point, as required by T; no
unsupported equality between fixed sheets and points of X is used.

At each original two-branch self-contact of B, the actual branch-normal
factors have disjoint supports. They are cyclic because the individual
branches are smooth, so their local defects are zero even at a tangency.
The same is true of a smooth branch of B meeting an inactive component;
after passing to active support this is simply a smooth point of B.
Inactive intrinsic singularities do not become active singularities.
The mutual-contact assumptions ensure that neither cusp of B acquires
another component branch, although T allows arbitrary inactive decorations.

The active-support Euler identity of S therefore specializes, on the
ORIGINAL U, to

    w + delta_0 + delta_1 = mu - 1 - u,
    (mu-w) - delta_0 - delta_1 = 1+u > 0.

Here delta_0,delta_1 are the actual local cusp defects of B. All retained
labels and local actions are those of the original finite normalizer.
Nothing in this identity is evaluated on the translated union used in R.

## 3. Apply the sole-active consumer

B is one of the original D_i. It retains its finite birational degree-three
normalization projection, its two isolated cusps, and its other smooth
two-branch self-contacts. Thus T applies literally, with the inactive D_i
as allowed decorations. Its marked nodal quotient preserves the original
generic support w and both cusp subgroup images. Its all-action inequality
is

    (mu-w) - delta_0 - delta_1 <= 0.

This contradicts the strict positive identity in section 2. Hence the
stated complete-divisor carrier cannot occur for mu>1. QED.

## Scope and first falsifier

The first possible bad bridge would be a version of T requiring B itself
to be the complete nonproper divisor, or a saturation budget dropping
inactive index-one omissions. The frozen T topology review and S explicitly
allow inactive decorations and count those omissions, respectively.
The original-source factorization conclusion of R is essential: an
abstract surviving component action alone would not supply the Euler budget.

No abstract product theorem for the original tangent union is asserted.
The tangent-parabola nonabelian control in R therefore remains valid.
Coincident weighted ends, mixed types, noncoprime type, mutual intrinsic
collisions, triple points, and higher normalization projection degrees
are outside this statement. No arbitrary-source admission is proved.
The use of plane branch curves, the actual plane saturation contract and
the trigonal complement theorem supplies dimension-specific input; no
dimension-free invertibility argument is made. JC2 remains open.

No new computation is load-bearing. The deliverable is this exact
source-contract composition; fresh review must reconstruct its interfaces.
