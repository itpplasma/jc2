# Separate composition: complete literal shared-end cubic-pair class

Status: AUTHOR-PROOF composition, independently reviewable from Theorem Ω.
Theorem source snapshot: `0ca981ca5228eb4310b478a2107fa0f99d3c490f`.
Exact patch/freeze base: `008ccc7c5b396f4910d3e938f1f2c3f15261c4b1`.
This file is not a premise of proof.md. Its conclusion requires Theorem Ω
and the exact reviewed exclusions named below. Complete active support and
arbitrary inactive decorations are retained throughout.

## Disjoint partition of the displayed two-parameter family

Write D={ABT=0}. The entire parameter plane is the disjoint union of:

1. D, with no further restriction. The corrected reviewed Delta theorem
   (research/autonomous-20260923/campaign-r7-delta/proof.md and
   review-astra/{review.md,addendum-v2.md}) excludes every such point.
   This includes all intersections with e=0 and b=-2/3, and all pairwise
   A/B/T intersections. At (0,0) the curves coincide; the theorem explicitly
   handles the single nodal active support there.
2. Ω: e≠0, b≠-2/3, ABT≠0. The new Theorem Ω applies.
3. e=0, ABT≠0, b≠-2/3. On e=0, D consists exactly of
   b∈{0,-1,-2,-4/3}. Thus this cell is exactly reviewed U5:
   b∉{0,-1,-2,-4/3,-2/3}. Use N3 plus its certified-topology replacement
   and their Luna reviews, as pinned in proof.md.
4. b=-2/3, e≠0, ABT≠0. Substitution gives
   A=4(e²+1/27), B=8(e²+2/27), T=108(e²+2/27).
   Consequently 27e²∉{-1,-2}. This is exactly the nonexceptional scope
   of reviewed Theorem M in
   research/coord-20260922/bl3-r7-iii-star-mixed-line-b23/proof.md and
   review-opus/review.md. Its central nodal meridian and Lemma N exclude it.
5. b=-2/3,e=0 (outside D). Translate X=x+2/3. The cusp becomes y²=X³;
   the nodal cubic becomes y²=(X-2/3)(X+1/3)²
   =X³-X/3-2/27. This is reviewed (L) with a=2/3 in
   research/coord-20260922/bl1-r7-L-deck-budget-lemma/proof.md and
   review-opus/review.md plus review-luna/review.md, at every degree.

For explicit boundary accounting, D∩{e=0} is the four b-values in item 3;
D∩{b=-2/3} is 27e²∈{-1,-2}; e=0 and b=-2/3 meet at item 5, not D.
Within D, A∩B is (0,0); A∩T has b=-8/9,e²=-16/729;
B∩T has b=-8/3,e²=16/27 or b=-2/3,e²=-2/27.
The reviewed Delta packet explicitly covers these via its LG/M* consumers;
none is silently assigned an abelian complement group. Thus no parameter
stratum of this normalized family remains.

## From the displayed family to literal shared-end cubic pairs

The literal class here means two distinct (2,3) rational polynomial plane
cubics with one place at infinity each and the same infinity point, exactly
as defined in the reviewed bb6 normal form. It does not mean all degree-three
plane curves, other singular partners, or a subset of a larger active support.

The reviewed normal form and Theorem SE application in
research/coord-20260922/bb6-shared-end-cubic-pairs/proof.md and
review-luna/review.md already exclude this class outside III*. In III*,
if either component is nodal, label it C1. Its normalization is
(t²,t³+αt) with α≠0; rescaling t and x,y over C makes α=1. The III*
condition on the partner then gives exactly c1=1+3b/2 and the displayed
family. The five-cell partition above excludes it, including a cuspidal
partner at b=-2/3.

If both components are cuspidal, take α=0. The III* condition is c1=3b/2;
cuspidality of C2 says c1=0, hence b=0. Distinctness leaves e≠0, so the
pair is y²=x³, (y-e)²=x³, precisely (V). The all-degree reviewed Theorem V
in research/coord-20260922/bb7-iii-v-nodal-commutation/proof.md and
review-opus/review.md excludes it by its three mutual-node source rule.
This completes the literal shared-end two-(2,3)-cubic class conditional only
on independent acceptance of the new Ω theorem and this scope composition.
There is no additional discriminant stratum in this class. Separated ends
are not asserted here; they require their separately scoped existing theorem.
No arbitrary R7 admission, larger active support, or JC2 conclusion follows.
