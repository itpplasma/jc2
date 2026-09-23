# Degree-eleven endpoint collisions: exact collapsed-fibre adapter

23 September 2026. AUTHOR-PROOF / source application; independent review required.
Base: 4da77022870789282966614411f775bd970e53a6.
Owner: r7_deg11_endpoint_collision. No authority, index or git mutation.

## Claim, subtraction, and carrier

For p=t^3+t^2 and q=R+aQ, with Q,R exactly as in the reviewed degree-eleven
packet, each of a=57,97 is excluded as the COMPLETE irreducible ACTIVE
support of an original plane Keller map of degree greater than one.
Arbitrary inactive decorations and singular finite normalizers are allowed.
Target affine scalings and shears q -> lambda q+P(p), lambda nonzero,
preserve this conclusion.

This is an exact new application of the already reviewed
C_20260923_COLLAPSED_ACTIVE_TARGET_FIBRE, not a new general group theorem.
Its source and review are
research/connector-20260923/multi-active-fixed-core/collapsed-active-fibre.md
and review-luna/collapsed-active-fibre.md. That theorem already allows
several normalization preimages in the collapsed target fibre. The older
degree-eleven theorem deliberately did not include these two parameters.
The original finite normalizer Y and its etale saturation U stay fixed;
no source deformation or new Keller source is used.

## Exact algebra and full local generation

Write
Q=486t^10+360t^9-1701t^8-2556t^7-980t^6 and
R=10206t^11+89397t^8+129492t^7-100408t^5-50204t^4.

At a=57 the critical parameter c=-2/3 and regular parameter s=1/3 satisfy

    p-4/27=(t+2/3)^2(t-1/3),
    q(c)=q(s)=-814016/729.

At a=97 the parameters c=0 and s=-1 satisfy

    p=t^2(t+1),  q(c)=q(s)=0.

These list ALL roots of the respective projection fibres, with multiplicity.
The normalization is finite, because p is monic, and birational, because
its field degree divides both deg p=3 and deg q=11. The image is therefore
irreducible and its finite normalization is exactly this affine t-line.

The two local branches at the collapsed point are one A6 cusp and one
smooth branch. The slopes q'/p' at c,s are respectively
(-15136,-15154) at 57 and (0,-18) at 97. They differ, so the smooth
branch is transverse to the cusp tangent. The exact local involution
oracle checks cusp difference order seven directly from p and q; none
of these local-type refinements is needed for the collapsed-fibre theorem.

Here is the full-group step explicitly, retaining one frame. Choose a
sufficiently small Milnor ball about the collapsed target point P. For x
sufficiently close to x(P), the three roots of p(t)=x are two near c and
one near s, and ALL three q-values approach y(P). Thus on a nearby
regular vertical line a disk inside that ball contains every curve
puncture. (The whole unbounded vertical line is of course not in a ball.)
Take a basepoint on this disk away from the curve and a geometric system
of three meridians with paths in the disk. Its inclusion into the whole
punctured vertical line gives generators of F3. Two meridians encircle
the cusp branch and one the smooth branch; all use this SAME basepoint
and these SAME paths. They lie in the image of the local complement
fundamental group at P.

The reduced affine curve equation is monic in y, since q is integral over
C[p]. The reviewed monic affine Zariski--van Kampen argument says the
regular vertical fibre group SURJECTS onto the full affine complement
group G. In detail, away from finitely many discriminant x-values it is
a punctured-line bundle; the base lassos are killed upon restoring those
fibres, using sections at large y on compact base disks. All remaining
generators come from the fibre. There is no projective infinity relation
or extra stable letter. Consequently the local group at P surjects onto
G, as an ordinary group, not merely by normal generation. This is exactly
the already reviewed collapsed-fibre proof, with its hypothesis now
verified by the displayed identities.

## Original-source contradiction, in two equivalent forms

Apply the banked collapsed-active-fibre theorem directly. The full finite
normalizer of an original noninvertible plane Keller source has at least
two points over every target point. Its proof uses the whole original
boundary Euler budget, including index-one omissions. But a surjective
local group at P would be transitive on the globally connected covering
sheets, making the full normalizer fibre a singleton. Contradiction.

For this two-branch endpoint there is also a shorter OB proof, using
multi-active-fixed-core/proof.md sections 1--3 and its scoped Luna review.
On the SAME original saturated action, local branch-factor images H_c,H_s
have disjoint permutation supports, and the local image is H_c x H_s.
Each factor contains a generic meridian conjugate in G to an active
meridian of this irreducible curve. Both factors therefore have nonempty
support. Their disjoint nonempty supports are invariant under the full
local image. Because that local image IS the full global image by the
surjection just proved, the global image cannot act transitively.
This contradicts connectedness of the finite cover over the COMPLETE
active complement. No separate rewhiskering, or alignment of factors
after generation, is made. Mere commutation would not suffice here;
OB supplies disjoint supports, which is stronger.

Inactive components are retained through the original-source saturation
U=Et(pi), with chi_c(U)=1+u. They need not avoid P and are not additional
branch punctures: index-one omissions are etale. Neither proof assumes
u=0 or treats U as a new affine-plane source. The direct OB proof needs
no numerical Euler inequality; the alternate banked theorem uses the
original whole-boundary Euler budget, never a deformed one.

## Exact check, controls, and limits

check.py works over Q with variables t,y,z. It checks the parameter fibre
factorizations and slopes. Independently of the labelled preimages it
eliminates t from p-x0,y-q and obtains -(y-y0)^3 at each endpoint; this
is a behavioral collapse oracle. Replacing q by q+t produces two distinct
fibre ordinates and is a negative mutation. A raw local involution oracle
checks cusp order seven. A finite S5 disjoint-support check calibrates the
support argument but is not its universal proof. All computations finish
under timeout 120; check.log and results.json preserve output.

No braid computation is required or claimed: the full local-group
surjection bypasses a nodal quotient altogether. In particular, a
same-F3 quotient preserving two separated cusp groups has not been
asserted at these collisions. The third strand is in the same local ball,
which is precisely the stronger fact used here.

Closest hostile controls are those of the reviewed collapsed-fibre packet:
the fold-cusp finite map has a singleton normalizer fibre but its etale
source has Euler characteristic zero, not the original-plane budget;
the dimension-three normalization control lacks the positive finite-point
boundary budget and the plane OB interface. No dimension-free Keller
exclusion is claimed. Additional active components invalidate the
three-puncture complete-support entrance unless their full fibre collapses
to the same point as well.

First gap: none claimed in this source application, pending independent
review. Combining its two endpoints with the reviewed degree-eleven
packet removes that packet's endpoint-image-unibranchness exception
within its literal polynomial normal form. Higher degree, arbitrary R7
admission and unrestricted JC2 remain open. Historical novelty is not
claimed; this application is subsumed by an existing reviewed criterion.
