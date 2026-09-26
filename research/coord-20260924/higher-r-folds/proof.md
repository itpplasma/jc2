# Mixed simple folds and cusps in the higher-degree path frame

24 September 2026. AUTHOR-PROOF; independent review required.
Base: c06ec320ddceb6a1fda3d56d0889cf1467cd7fab.

## Packet and exact claim

Mode REPAIR/extension. Remove the hypothesis that every simple critical
parameter is cuspidal from the reviewed higher-projection Chebyshev theorem.
The original carrier is a finite birational parametrization C=(p,q)(A1).
Fix r>=5, integers a_i>=0 (1<=i<r), A=sum a_i,
N=2A+2r-2, and coprime (r,s) with s>=N+3. Assume deg(p,q)=(r,s)
and p' has r-1 simple roots c_i. If a_i>0 its image is an isolated
A_(2a_i) cusp with no other normalization preimage. If a_i=0 its image
is a smooth point with no other normalization preimage (a simple projection
fold). Every other finite singularity has exactly two smooth branches.
In particular, no fold belongs to another contact.

Claim: the nodal locus has a common based generating meridian frame
(g_1,...,g_r) whose path edges are labelled by the c_i; cusp local images
are <g_j,g_(j+1)> and fold edges satisfy g_j=g_(j+1) in the full complement.
Every transitive finite action of degree mu>1 therefore satisfies

    mu <= w + sum_(a_i>0) delta_i,
    delta_i = |supp(K_i)|-w.

Under the original-normalizer branch-separation and saturated sole-active
source contracts used in the parent theorem, this excludes that carrier as
complete sole active support, retaining inactive decorations and index-one
omissions. Source admission, multiple active components, nonsimple critical
parameters, and folds lying on another branch remain outside this claim.

Established: parent proof/review in
research/coord-20260924/higher-projection-cusp-frame/{proof.md,review-luna-low.md}.
The first gap is whether adding folds preserves the *based* common frame.
The cheapest falsifier is an exact mixed Chebyshev anchor whose fold relation
requires an uncontrolled conjugating word. The full-discriminant repair in
research/unblock-round-20260920/torsion/workers-20260921/R1-fold-inclusive/
03-repair-full-discriminant-tube.md and its review governs all corridors.
No inference from abstract isolated local groups is used.

## 1. Mixed Hermite carrier

Use exactly the labelled base and formal Morse coordinates of parent §1:
p-p(c_i)=k_i z_i², z_i=(t-c_i)+O((t-c_i)²), k_i!=0.
For a_i=0 the odd-jet vanishing list is empty and its nonvanishing
condition is [z_i]q!=0. This says q'(c_i)!=0, precisely smoothness of the
parametrized branch at a simple p-critical point. For a_i>0 retain the
parent cusp equations. Hermite interpolation modulo (t-c_i)^(2a_i+2)
still gives a constant-rank A map and a smooth irreducible kernel bundle.
There is no exceptional rank calculation at zero exponents.

For p=T_r choose distinct real beta_i and prescribe

    q_0(c_i+u)=beta_i+z_i(u)^(2a_i+1) mod u^(2a_i+2),
    R=product_i(t-c_i)^(2a_i+2), q=q_0+R*h, deg h<=s-N.

The case a_i=0 prescribes value and nonzero first derivative. All marked
critical images are separated even over the repeated values +/-1.
Cubic interpolation in h excludes tangential pairs of regular parameters;
quadratic interpolation excludes triple images. Coincidence between a regular
parameter and any marked critical image is a proper hyperplane. Distinct
critical images are separated by beta. At a critical diagonal the nonzero
first odd coefficient excludes nearby equal-image pairs; this also works
for a fold, where q is locally injective. The infinity argument
1-xi^s!=0 for a nontrivial rth root xi is unchanged. Thus a nonempty real
nodal locus exists. Its node count is (r-1)(s-1)/2-A, with zero fold delta.
These are the parent incidence arguments with the zero case now explicit.

The nodal open locus in this bundle is connected. Cusp types, nodes, and
the infinity pair with its marked infinity line are constant. The parent
simultaneous-resolution transport therefore transports the marked embedded
pair and the specified cusp inclusions. Folds are smooth marked points;
they add no exceptional component or local singularity type to the resolution.
Projection-critical values need not remain distinct during this transport:
we transport the plane pair and its based curves, not a fixed discriminant
braid factorization. It suffices to produce the frame at a Chebyshev member.

## 2. The common frame and fold equality

At a real nodal Chebyshev member choose x_0 in (-1,1) outside the FULL
projection discriminant

    Disc_x = {+1,-1} union {x-coordinates of every node}.

All corridor arms and their small bypasses avoid this whole set. Inside
(-1,1) all roots of T_r(t)=x are real, so the moving punctures q(t) are
real except on the small complex bypasses. The parent real-corridor
construction supplies meridians labelled by parameter roots and connectors
on the same side of the real puncture configuration. At each real node two
punctures meet in a two-puncture disk; its commutator relation makes the
Hurwitz exchange transport only their labels in the full complement.
Tracking parameter labels thus preserves the corresponding based generators.
Repeated nodes over one x have disjoint disks. Nonreal node values are
avoided without entering their disks. This uses the full discriminant,
not just the critical values of T_r.

At either endpoint the coalescing parameter pairs are the consecutive
pairs of the ordered roots. Their pairs form exactly the r-1 edges of one
path, as in the parent theorem. The distinct beta_i give disjoint image
disks for all simultaneous endpoint events. The local braid at a cusp is
a half twist to power 2a_i+1 on its two strands and gives the local subgroup
on those same two based generators. At a fold it is a single half twist.
For the Artin action convention

    sigma(u)=u*v*u^(-1), sigma(v)=u,

van Kampen imposes u=sigma(u), v=sigma(v); these are equivalent to u=v.
Using the inverse convention gives the same equality. The disk connector
is exactly the previously transported corridor connector, so there is no
independently chosen conjugation at this step. The other punctures are
outside the disk and acquire no local braid. The presence of folds therefore
changes the local relation but not the construction of the common frame.
The finite-projection van Kampen theorem still makes this generic fibre
generate the full affine complement. This proves the stated frame.

## 3. Support inequality and the original source

Let S_j=supp(g_j) in a transitive action on mu>1 letters. Irreducibility
of C makes all meridians conjugate, so |S_j|=w. Transitivity and generation
give |union S_j|=mu. A fold edge has S_j=S_(j+1), hence contributes zero.
A cusp edge has |S_j union S_(j+1)|-w=delta_i. Adding vertices along the
path bounds the new letters by these edge costs, proving the claim.
This includes the all-fold case: all generators become equal and mu<=w.

For arbitrary allowed smooth two-branch contacts, each normalization
parameter at such a contact is p-regular by the isolated-critical-image
hypothesis. A small generic perturbation R*h resolves an order-n contact
into n nodes while preserving all critical jets and images. The parent's
embedded two-strand disk calculation, with its original connector, yields

    G_nodal = G_original / <<[rho_j,sigma_j]>>.

Branch separation on the same original finite normalizer makes the two
based branch permutations commute. Thus the original transitive action
factors, preserving mu, w, and the actual marked cusp subgroup images.
Smooth folds are smooth points of the curve and create no singular defect.
The original saturated sole-active ledger, with u counting
index-one omissions in its original convention, is consequently

    mu-w-sum_(a_i>0) delta_i = 1+u > 0.

(The term u counts index-one missing primes; saturation fills them in the
same normalizer while recording their original omission.) This contradicts
the support inequality. The perturbed curve is never asserted to be a
Keller image. The source consumer is conditional on the same exact
original-source contracts as the reviewed parent, plus carrier admission.

## 4. Exact mixed control with complete discriminant

For a=(3+sqrt(5))/8 and b=(3-sqrt(5))/8 take

    p=T_5=16t^5-20t^3+5t, q=t^3-3a*t.

The critical parameters +/-sqrt(a) are A2 cusps; +/-sqrt(b) are smooth
folds. The curve has degree pair (5,3), used ONLY as a cheapest topology
falsifier outside the high-degree carrier. Its two residual nodes have
projection values +/-sqrt(-6374-2850sqrt(5)), both nonreal. The exact
resultant F and complete discriminant are printed in check_anchor.log:

    disc_y(F)=879609302220800000
              *(x-1)^4*(x+1)^4*(x²+6374+2850sqrt(5))².

Each endpoint contains one cusp contribution of exponent three and one
fold contribution of exponent one at different y values. No node lies in
the real corridor. Independently, writing v=t+z and u=tz, the divided
q difference forces u=v²-3a. The divided p difference then factors as
-16(v²-4a)(v²+a). The first factor gives only the two critical diagonals;
the second gives exactly two non-diagonal unordered pairs with u=-4a and
(t-z)²=15a. Its roots are simple, proving transverse nodes. Their full
coordinates are printed by reduction modulo t²-v*t-4a and v²+a.
This independently exhausts the off-diagonal pairs and verifies the
resultant's extra discriminant values. The deliberately incomplete
critical-value-only discriminant fails the checker.

This control defeats the proposed missing-node/based-fold falsifier for
one mixed member. The universal result rests on §§1–3 and the reviewed
parent's common-frame construction, not extrapolation from this example.
The changed local fold step and its preservation of the based frame require
fresh independent review before promotion. No authoritative state is changed.
