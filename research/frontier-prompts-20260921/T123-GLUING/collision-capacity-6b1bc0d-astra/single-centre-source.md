# A source-global single-centre exclusion, with an all-degree polynomial consumer

21 September 2026. AUTHOR-PROOF; independent reconstruction PENDING.
Source dossier 6b1bc0d7851b33180d379e5db2aaa7f7b637ea27, compared through
ea6fd09e17c89a851d3ba74bfdd24577352d8a64. Same owned directory as proof.md.
The scoped theorem below is finished at author level; unrestricted JC2 is not.

## EXACT TARGET

Theorem SC. Let F:A2_C->A2_C be a polynomial Keller map of field degree
mu>1. Its COMPLETE reduced nonproper divisor D is assumed irreducible with
finite normalization nu:A1->D. Suppose z is a finite point of D with at
least two analytic branches and nu is an immersion at every normalization
point not lying above z. Then such a Keller map does not exist.

No coprime normalization degrees, one-Puiseux-pair hypothesis, missing
residue degree one, smooth missing curve, cyclic-quotient classification,
Seifert exterior, cap equation, cap slope, or polar-loss bound is assumed.
Smooth branches outside z may have arbitrary mutual contacts. The condition
is not that D has only one singular target point: nodes and tangencies
elsewhere are allowed.

Theorem SC is a general composition of the same source ledger already used
for the specific 31/1728 member and the reviewed missing-degree-one gate.
Those ingredients are reused, not claimed as new. The explicit all-degree
family in Section 5 is a new source-applicable consumer within this packet.
The universal geometric producer and unrestricted inverse identities remain
open.

## FIRST SOURCE BRIDGE AND REVIEWED INPUTS

Take the SAME finite normalization pi:Y->A2 in the source field C(x,y),
with original open X=A2 and missing set Y\X. C/201--202 supplies this actual
normal finite factor, divisorial omissions, its source-plane SNC boundary,
and the connected original finite cover over A2\D. C/126 then gives local
missing-branch separation and the actual distinguished-branch orbit rule.
We need no converse from a proposed surface or filling to a Keller source.

The candidate does not promote these inputs beyond their stated scopes.
Fresh review must check their composition here, in particular that all
codimension-one branch values of a local missing summand have the one
selected analytic image branch. This follows from the separation argument
in Section 1, not from a guessed meridional framing.

## 1. A smooth selected branch contributes zero local defect

Let y be a missing point over a finite point w of D. The normal local
surface germ (Y,y) is irreducible, so its punctured-divisor complement is
connected and determines one transitive local monodromy orbit O_y. The
actual separation theorem leaves exactly one missing analytic branch at y;
its image is one branch beta of (D,w).

All ramification outside that missing branch is impossible: pi is etale on
X, and no other missing branch passes through y. Equivalently, meridians of
all other target branches act identically on O_y, as in C/126 (L). Thus the
same finite local summand can be regarded as branched only along beta;
other target branches have not been relabelled or assigned a new action.

Suppose beta is smooth. In a small target bidisc straighten beta to {u=0}.
The local cover over {u!=0} has cyclic fundamental group. A connected finite
cover of this punctured bidisc is the cyclic cover associated to one cycle
of length n. Its explicit finite normal extension is

    (s,t) -> (s^n,t).

The actual extension is this same germ. To justify uniqueness, identify the
two covers over the complement. Local coordinate functions in either finite
extension satisfy monic equations over the target and are locally bounded
by the root bound. Their transported holomorphic functions extend across
the divisor on the other normal space by the normal removable-singularity
property. Apply this to coordinates in both directions; all defining
relations and inverse compositions persist by density. This constructs the
normal-extension isomorphism over the same target.

Its inverse image of beta has only one branch. Since that branch is the
actual missing branch, no retained sheets in this orbit lie over beta.
Therefore its local retained defect is zero. The argument includes an
unramified missing one-cycle (n=1); it does not declare that sheet retained.
It also shows why a tangency between different smooth target branches does
not create a positive defect in a local summand distinguished by just one.

Consequently any target value all of whose analytic branches are smooth
has Delta_w=0. Neither a global residue-degree-one condition nor smoothness
of the original missing prime was used.

## 2. Reconstruct the original-source identity

Let d be the generic retained degree along D and E=mu-d>0 the TOTAL
missing sheet degree. E is the sum of ramification times residue degrees,
not the index of one prime. Choose a finite set S containing z and all
singular/stratification values. If b_w is the number of analytic branches
at w and n_w the number of actual source points over it, define

    Delta_w = mu-b_w E-n_w.

The branch-retained sets have size d and, by C/126, pairwise disjoint
missing complements. Counting their intersection and separating the retained
local orbits gives Delta_w>=0 and identifies it with the sum of local
retained defects from Section 1. The exact stratum Euler formula is

    1 = d + sum_(w in S) [n_w-b_w d+(b_w-1)mu]
      = d - sum_(w in S) Delta_w.

For completeness the curve normalization gives
chi(D\S)=1-sum b_w and chi(A2\D)=sum(b_w-1); the finite complement cover
has degree mu and the retained smooth-stratum cover degree d. These are the
original source strata, so the equation is not transferred to a quotient.
It follows that

    E + sum Delta_w = mu-1.                          (1)

Subtract the definition at z, without dropping the constant term:

    n_z = 1-(b_z-1)E+sum_(w!=z) Delta_w.              (2)

This is exactly the location-sensitive single-centre formula already
recorded in rational-exceptions-4a1f75f3/proof.md Section 4.

## 3. Why total missing degree one is impossible here

Completeness of D implies E>0. Every generic retained sheet is fixed by a
component meridian, so that permutation can move at most E sheets. If E=1,
a permutation cannot move only its last possibly nonfixed sheet: it is
identity on the entire original carrier.

The complement group of a reduced irreducible affine plane curve is
normally generated by one positive smooth meridian. One direct proof fills
a loop by a disk in the simply connected ambient A2 and makes the disk
transverse to the smooth curve, avoiding its finite singular set; punctures
give products of conjugate meridians. All smooth meridians are conjugate
along the connected smooth locus of the irreducible D. Consequently the
entire monodromy action would be trivial. Its connected cover is transitive,
so mu=1, a contradiction. Thus

    E>=2.                                           (3)

This is the reviewed BP21-01 gate, reproduced to keep its total-degree and
complete-irreducibility hypotheses visible. It is not the invalid assertion
that normally generating nontrivial subgroups ordinarily generate.

## 4. Finish Theorem SC

The hypothesis that nu is immersive away from nu^(-1)(z) says every analytic
branch at every other finite value is smooth. By Section 1 all its defects
vanish, even at smooth-branch self-intersections or tangencies. Equations
(2)--(3) therefore give

    n_z = 1-(b_z-1)E <= -1,

because b_z>=2. This contradicts n_z>=0 and proves SC.

This excludes all degrees and all actual missing residue maps in the stated
class. It avoids every unreviewed T123 cap/collar hypothesis used by CI2.
It does not cover the case of a single intrinsically singular UNIBRANCH
value: then b_z=1, and (2) gives n_z=1 rather than a contradiction. It also
does not cover two or more intrinsic target values. Those are real residuals,
not omitted exceptional parameters.

## 5. Explicit all-degree polynomial family

For EVERY integer a>=2 put

    u_a(t)=(t^2-1)^a*(t-2),
    v_a(t)=t*(t^2-1)^(a+1).                           (4)

Its coordinate degrees are p=2a+1 and q=2a+3, which are coprime. The map
from A1 to its image is finite because u_a is a nonconstant polynomial.
Its degree to the normalization divides both p and q, hence is one. Thus
(4) is the actual finite birational normalization of an irreducible plane
curve D_a; no characteristic-zero parameter exceptions are suppressed.

Differentiate:

    u_a'=(t^2-1)^(a-1)*[(2a+1)t^2-4at-1],
    v_a'=(t^2-1)^a*[(2a+3)t^2-1].                    (5)

An additional common zero would satisfy

t^2=1/(2a+3) and t=-1/[2a(2a+3)], hence 4a^2(2a+3)=1.
This is impossible for a>=2. The only nonimmersive parameters are therefore
+1 and -1. At each, the two coordinate orders are a and a+1, so the branches
are primitive cusps with exactly one Puiseux pair (a,a+1).

They both map to (0,0). There are exactly two preimages of that value:
u_a=0 has zeros +1,-1,2, whereas v_a=0 has zeros +1,-1,0. Their intersection
is {+1,-1}. Therefore the origin has precisely two analytic branches, both
intrinsically singular, and every branch at every other point is smooth.
Theorem SC applies to D_a for every a>=2.

Conclusion: NO D_a is the complete nonproper divisor of a degree-mu>1
polynomial Keller map. There is no cap, quotient-order, map-degree, infinity
fibre-degree or polar-loss restriction in this conclusion.

The natural coordinate-zero fibres do NOT collapse: u_a(2)=0 but
v_a(2)=2*3^(a+1)!=0, and v_a(0)=0 but u_a(0)=-2*(-1)^a!=0. Thus the immediate
zero-fibre C/267 argument does not supply this composition. We do not claim
that every other possible projection or fibre is noncollapsed.
For a=2 this includes degrees (5,7) and T=2, removing the cap hypotheses
from that concrete CI2 consumer. For a>=3 the intrinsic defect T=2a-2 is
unbounded. The curves exist; their Keller-source realization is excluded.

## 6. Controls, attribution, and remaining universal implication

An arbitrary finite curve cover, a reducible divisor, or a selected abstract
Euler assignment is not a source for (1)--(3). The polynomial example
u=t^3-3t, v=3t^5/5+6t^4/5-t^3-12t^2/5 has cusps at t=+/-1 but a cusp-smooth
collision only at one of their values. The other intrinsic value contributes
a potentially positive Delta_out. It must NOT be discarded in (2).
The degree-528 scalar control in this directory likewise retains two
separate intrinsic values and is not contradicted by SC.

This universal source composition generalizes the already reviewed
31/1728 calculation; it does not claim first discovery of the underlying
Euler or missing-degree-one identities. The source class (4), its exact
all-a derivative calculation, and the cap-free composition are the deliverable.

Used repository proofs/reviews:
- C/202-luna-review-actual-keller-source.md, blob
  e6c763738a67c59bb47d75887cf32fa24b9e2dea;
- C/126-luna-review-t123-branch-separation.md, blob
  ee7313cd1d7a4da094d91d0278128519ec0edad7;
- INFINITY-CORE/rational-exceptions-4a1f75f3/proof.md, blob
  e8537b8222bad2ee59caff8de0e7b38c8b7433be, Section 4 (identity reused);
- BP21-ea118a91/review-e1-gate-04b870fa/review.md and the independent Fable
  review recorded in PLAN (the argument (3) is reproduced, not self-reviewed).
Normal-extension uniqueness uses only locally bounded extension on a normal
complex space, with the same explicit argument as the existing R1 local
normalizer packet. No fresh classification or abstract-source reconstruction
is imported. Novelty of the general formulation is unresolved.

Fresh review must reconstruct the actual smooth-selected-branch zero defect,
source Euler, total missing-degree gate and family normalization separately.
No independent review is claimed. No shared authoritative file is edited.
The universal remaining implication is a source obstruction when positive
defects are genuinely distributed among several intrinsic target values
(or concentrated at one unibranch value), including the full reducible and
special-infinity scope. SC does not supply it or any unrestricted inverse.
