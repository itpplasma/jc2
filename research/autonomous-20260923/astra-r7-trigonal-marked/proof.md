# Two order-seven cusps: the complete trigonal complement at every index

23 September 2026. AUTHOR-PROOF; independent review required. No authority
files changed. Owner: astra_r7_trigonal_marked_generation. Base:
`4e601b78827b83f23b7fc3112a83a352ccf6854a`. Freeze metadata accompany this packet.

## Claim, carrier, and exact scope

Let p=t^3+t^2 and q be a complex polynomial of degree at most ten with
q'=h p' for a polynomial h. Suppose the parametrization is birational and
both critical places t=0,-2/3 have transverse unibranch cusp order at least
seven (Puiseux type (2,n), n>=7). Then its image curve C satisfies FF(C)
at EVERY finite index: for every transitive action of
G=pi_1(C^2 minus C) on mu>1 letters,

    D = mu-w-delta_0-delta_1 <= 0,

where w is the support size of a meridian and delta_i is the support size
of the local cusp image minus w. No node rule is required for this inequality.
Every such curve has precisely two A6 cusps and three ordinary nodes.

Original carrier: the actual affine polynomial curve and its FULL affine
complement, with based cusp images from certified braid monodromy. The
consumer is the separately reviewed frame-free defect reduction
C_20260923_FRAME_FREE_DEFECT_REDUCTION, E3(c). Under its same-source complete
irreducible active-support contract this rules out this C as active support
of a noninvertible plane Keller pair, allowing inactive decorations and a
singular finite normalizer. The source budget D=1+u is imported only at
that explicitly conditional source adapter.

This extends the C25 marked-generation calibration from A4+A2+one node
to the entire degree<=10 two-cusp-order>=7 class. It is not a classification
of all trigonal curves or all realizations of the live mu=10 profile. It
asserts no historical novelty relative to every older source exclusion.
In particular the PRE-LAT datum 7.7.7+7.7.7 in the live census specifies
local permutation possibilities, not q or its full complement. No claim
that an actual Keller source or even that full-complement action realizes
the census datum is made. Higher q degrees and higher cusp orders remain
outside this theorem.

## 1. Exact classification of the carrier

Put

    Q=486t^10+360t^9-1701t^8-2556t^7-980t^6.

Every q in the theorem has the form

    q=lambda Q+P(p),    lambda != 0,    deg P <= 3.       (1)

Proof. Write h=sum_(j=0)^7 c_j t^j. Near either a=0 or a=-2/3,
p(t)-p(a) has order two. The condition that q has no first transverse
odd term of order three or five is linear: subtract a unique linear
combination of (p-p(a)),(p-p(a))^2,(p-p(a))^3 to kill the even terms
of degrees two, four and six, and set the remaining coefficients of
(t-a)^3 and (t-a)^5 equal to zero. Solving these FOUR linear equations gives

    c1=0, c2=c3,
    c4=c6-49c7/27, c5=2c6-14c7/5,

with c0,c3,c6,c7 free. Therefore

    h = c0+c3 p+c6 p^2
        +c7(t^7-(14/5)t^5-(49/27)t^4).

The last summand equals (c7/1620) Q'/p'. Integrating gives (1), with
lambda=c7/1620 and P of degree at most three. If lambda=0, the image
is the smooth graph y=P(x) and the parameter has field degree three,
contrary to birationality and the cusp assumption. Conversely lambda!=0
has degree ten, hence its field degree divides gcd(3,10)=1 and is
birational. The triangular affine-plane automorphism

    (x,y) -> (x,(y-P(x))/lambda)

takes its pair (C^2,C) to that for Q. It preserves the complement and
local cusp meridians; this is an actual polynomial target shear and
scaling, not replacement of an abstract nodal coordinate ring.

`check.py` derives the four equations independently from the two local
Taylor jets; it does not encode the displayed solution as constraints.
The following global collision calculation is a second geometric oracle.

## 2. Singularities of the normalized representative

Since p is monic, the parametrization is finite. Coprimality of degrees
three and ten makes it birational, so it is the normalization map.
At a=0, subtracting -980p^3 from Q leaves first transverse odd coefficient
384t^7 after lower terms vanish. At a=-2/3, in z=t+2/3 and
P_a=p(t)-p(a), subtract

    (-704/9)P_a - 560P_a^2 -1540P_a^3

from Q(t)-Q(a); coefficients of z^2 through z^6 vanish and that of z^7
is -384. Thus both germs have type (2,7), i.e. A6.

For distinct parameters s,t, set u=s+t,v=st. Equality p(s)=p(t) gives
v=u^2+u. Reducing the divided difference of Q on that locus gives

    (Q(s)-Q(t))/(s-t)
      = -u^3(3u+2)(3u+4)^3(6u^2+8u+3).                (2)

The factors u=0 and u=-4/3 give diagonal pairs, because
(s-t)^2=-u(3u+4). The three remaining simple roots of
N(u)=(3u+2)(6u^2+8u+3) give distinct off-diagonal pairs. Their common
x-coordinate is -u(u+1)^2. The polynomial of these abscissae is, up to
a nonzero constant,

    (27x-2)(216x^2-32x+3).

It is squarefree and avoids the cusp abscissae 0 and 4/27. Hence there
are no triple coincidences and no node incident to a critical parameter.
With H=Q'/p', the slope-difference quotient on the same locus is

    (H(s)-H(t))/(s-t)
       =12u^2(3u+4)^2(15u^2+20u+7),                   (3)

which is coprime to N. The three double points are therefore transverse
ordinary nodes. The only failures of immersion occur at p'=0, already
accounted for. Finiteness and normalization exhaust the singularities.

## 3. The complete affine complement and its marked cusp images

The replay uses the same audited `bm2gap.sage` pipeline as the independently
reviewed C25 theorem: exact resultant of p-x,Q-y, certified Sage/sirocco
braid continuation, affine Zariski--van Kampen relations x_j^beta=x_j,
and the conjugate-positive decomposition for local subgroup markings.
The script's source SHA256 is frozen with this packet. Command:

    timeout 120 sage research/coord-20260922/existential-generation/bm2gap.sage \
      research/autonomous-20260923/astra-r7-trigonal-marked/a6a6 \
      't^3+t^2' '486*t^10+360*t^9-1701*t^8-2556*t^7-980*t^6'

The completed run exited zero and produced `a6a6.g` and `topology.log`:
three fibre generators, five critical values, three node events of exponent
two and two cusp events of exponent seven. The log includes an internal
“Sirocco” abort diagnostic before the successful final output; it is not
being suppressed or treated by itself as success. The final presentation
was written and the complete event summary was returned. Fresh independent
review should replay this geometric computation, as in the C25 review.

Write a=g[1], b=g[2], c=g[3]. The two exponent-seven events in the frozen
full presentation have marked local generator lists

    (c,c^-1 a c),       (b,c).                          (4)

Consequently their images are

    K0=<a,c>,          K1=<b,c>.                       (5)

They contain the SAME actual meridian c and together generate G. This
conclusion needs no simplification of the group presentation or guessed
identification with a known group. All relators, including the three
node events and their connectors, are retained in `a6a6.g`.

Why this is the full complement: projection to x is finite of degree
three (the resultant is monic in y up to scalar), with no vertical component.
The ordinary affine Zariski--van Kampen theorem thus presents pi_1 of the
whole affine complement on the three fibre generators, by exactly the
finite critical-fibre braid relations. No projective relation at infinity
is imposed, and no independent neighbourhood stable letter is left out.
This supplies a generation certificate stronger than writing a single
eliminated connector: every global connector is an element of the group
on a,b,c, each of which already belongs to one of (5). We do NOT claim
an explicit dictionary from every particular NG stable-letter convention
to a word in this presentation.

The topological claim is exact-computation-scoped through certified
continuation, not a formalized theorem about that software. Section 2's
independent algebraic singularity count verifies its event types and
completeness; it does not by itself verify the braid conjugating words.
Those exact words and their geometric provenance are the decisive new
review input, not the algebraic event counts alone.

## 4. All-index inequality

In any transitive G-action on Omega with |Omega|=mu>1, let A,B,C be the
supports of a,b,c and w=|C|. All three are positive meridians of the same
irreducible curve, so their support sizes equal w. The two cusp-group
supports are A union C and B union C. Thus

    |A union C|=w+delta_0,    |B union C|=w+delta_1.

The union A union B union C is Omega: an omitted letter is fixed by all
three generators and hence by the transitive group. The two cusp supports
intersect in a set containing C. Inclusion-exclusion yields

    mu <= (w+delta_0)+(w+delta_1)-w,

which is D<=0. This argument is uniform over all finite indices, all
cycle types and arbitrary kernels. No enumeration, node disjointness,
Keller budget or unproved common-tube rewhiskering enters the inequality.
Conjugacy invariance of local support size transfers it under the actual
pair automorphism (1).

## 5. Closest controls and remaining producer

The hostile neighbourhood-group N1 model in the defect packet has
mu=4, meridian (34), cusp image S3 on {2,3,4}, and a stable-letter image
(13)(24). It satisfies the node rule and has D=1. Its stable letter is
outside the cusp/meridian subgroup; generation (5) fails. The E6 NG
family has the same obstruction. Neither is a representation of the
complete affine presentation certified here. This is precisely the extra
information beyond local cusp and node relations.

The three-dimensional normalization control in docs/control-normalization.md
is not excluded. It has a complement group, but its branch locus is a
surface and supplies neither the plane-curve local support decomposition
nor the reviewed saturated Euler identity D=1+u. The set-theoretic
inequality itself is dimension-free; the same-source plane budget that
turns it into an obstruction is not.

The live mu=10 7.7.7+7.7.7 permutation profiles still require their own
actual polynomial carrier. The theorem excludes any such actual complete
support IF it lands in the degree<=10 class above; it does not show every
live profile lands there. General h, higher degree, and a universal
trigonal shared-meridian generating arrangement remain OPEN. The scoped
class theorem and its exact full-group marking are the deliverable; no
self-promotion, registry update, commit or push has been performed.
