# Full projective-pair transport on the generic nodal III* locus

Status: AUTHOR-PROOF, awaiting independent review.
Theorem source snapshot: `0ca981ca5228eb4310b478a2107fa0f99d3c490f`.
Exact patch/freeze base: `008ccc7c5b396f4910d3e938f1f2c3f15261c4b1`. Owner: r7_cubic_pair_omega_transport_low.
No authority files changed. The separate composition.md is not a premise.

Let C1:y²=x(x+1)² and C2:(y-e)²=(x-b)(x+1+b/2)². Put
A=b³+b²+4e², B=b³+2b²+8e², T=(3b+4)³+108e², and
Ω={e(3b+2)ABT≠0} in C².

**Theorem Ω.** Ω is path-connected. The labeled projective pair
(P²,C1∪C2∪L∞) has constant full embedded contact tree on Ω and locally
trivial complements preserving labeled meridians. Its affine complement
group is Z². No nontrivial plane Keller map has exactly C1∪C2 as its
complete active nonproper support, with arbitrary inactive decorations.

The removed hypothesis is the earlier N3 requirement that the chosen
x-projection have distinct critical values. The carrier remains the whole
projective pair, with L∞ retained. The consumer is original-source OB,
not a bare permutation condition. The first checkpoint is the exact complete
singularity census below. The closest hostile control is the Delta A4
node-tangency point; it is explicitly outside Ω.

## Exact finite geometry

C1 has normalization (x,y)=(w²,w³+w), with its sole affine self-node
(-1,0) and preimages ±i. C2 is a translated scaled nodal cubic: its node
is (-1-b/2,e), and its two slopes are ±sqrt(-1-3b/2), distinct since
b≠-2/3. Both cubics are irreducible. Substitution in C2 gives

h(w)=-2ew³+b(3b+4)w²/4-2ew+b(b+2)²/4+e².

Direct exact polynomial identities are

disc_w(h)=-B²T/64,
Res_w(h,w²+1)=A²/16,
f1(-1-b/2,e)=B/8.

Since eBT≠0, h has exactly three distinct finite roots. Since A≠0,
none is a node preimage of C1, so its normalization is an immersion and
injective at those three points. Since B≠0, none is the C2 node.
A simple zero of h on the smooth C1 is intersection multiplicity one;
therefore the three mutual points are transverse. Both self-nodes are free.
This exhausts all affine singularities of the union. Independently eliminating
y in the plane equations gives a cubic resultant R(x) with

disc_x(R)=-e²A²B²T/256.

This is an independent plane-elimination check of the mutual-intersection
census. Neither calculation excludes a collision with a projection-critical
value which remains a smooth point of the actual curve.

## Infinity and transport

In coordinates u=X/Y,v=Z/Y, both branches are smooth by the v-derivative
of their homogeneous equations at (0,0). Those equations are
v=u(u+v)² and v(1-ev)²=(u-bv)(u+(1+b/2)v)². Their expansions are

v1=u³+2u⁵+5u⁷+O(u⁸),
v2=u³+2u⁵+2eu⁶+(5-b(3b+4)/4)u⁷+O(u⁸).

Thus contacts with L∞ are 3 and 3 and mutual contact is exactly 6.
Together with the finite census, these give the full embedded contact tree:
two self-nodes, three transverse mutual crossings, and the three smooth
branches at infinity with contacts (3,3,6). All component labels are retained.

Ω is a nonempty complex hypersurface complement and is path-connected:
for any two points, the affine complex line joining them is not contained
in the excluded hypersurface, because its endpoints are outside it. It
meets that hypersurface finitely, and the complex line minus finitely many
points is path-connected. Nonemptiness also follows from the anchor below.

Locally on Ω, the three simple roots of h can be labeled analytically.
Consequently the moving intersection points, self-nodes, and infinity are
disjoint local sections. Along any compact parameter path use finitely many
such charts; a global labeling of the three intersections is unnecessary.
Blow up these sections and the successive infinitely-near sections dictated
by the fixed contact tree. At the nodes one blow-up separates the two
branches. At infinity the contacts (3,3,6) dictate the fixed sequence of
centers; the final separation coefficient 2e never vanishes. This is exactly
the full-projective-pair resolution construction of the reviewed corrected
Delta proof, Section 1, now with only ordinary affine crossings. It produces
a relative normal-crossing divisor in a proper smooth family, locally on
the parameter path. Stratified isotopy, as in that reviewed construction,
preserves every component and exceptional marking and descends to the
projective pair. In particular it gives isomorphic full affine complements,
not merely a bounded-cylinder complement or a quotient by extra relations.
The intersection points may permute around a parameter loop; the component
labels C1,C2,L∞ do not. Meridian conjugacy classes are preserved, which is
all the consumer requires.

The reviewed exact analytic N3 replacement proves the complement group at
(b,e)=(1/3,2/5) is Z² without numerical braids. That point lies in Ω (all
three A,B,T values are nonzero). Transport therefore gives Z² on all Ω.
This uses that certified theorem as anchor; no new unverified sample is used.

## Original-source consumer and controls

Assume C1∪C2 is the complete active support of an actual plane Keller map.
Reviewed S6 purity factors its full sheet action through the complement
of these two curves, including all retained and missing sheets; inactive
meridians vanish. The two based branch meridians at C1's self-node are
conjugate component meridians and hence equal in the abelian full complement
group. Original-source Theorem A/OB makes their permutation supports disjoint.
Equality plus disjointness forces the component permutation to be identity,
contradicting activity. This is precisely reviewed N3 Lemma N. No inference
identifies a fixed sheet with a retained sheet.

The lines b=0,-1,-2 are included whenever eABT≠0; for example e=2 works
on each. The other old projection artifacts are likewise included. At the
hostile point b=-8/9,e=4i/27, A=T=0; its nonabelian A4 quotient violates
none of the theorem's claims. Allowing T=0 without stratification would
invalidate the proof at the simple-root census. The three-dimensional
normalization control in docs/control-normalization.md has a discriminant
surface and no plane self-node OB or plane-curve pair; this argument does
not apply to it. Other R7 supports and unrestricted JC2 remain open.

## Evidence and provenance

Dependencies (all relative to repository root):
- research/autonomous-20260923/campaign-r7-delta/proof.md, Section 1,
  and review-astra/review.md plus addendum-v2.md (corrected transport).
- research/autonomous-20260923/n3-certified-topology-low/proof.md and
  review-luna/review.md (exact Z² anchor).
- research/coord-20260922/bl2-r7-nodal-iii-star-deck-lemma/proof.md and
  review-luna/review.md (Lemma N, OB/S6 source scope).
- research/autonomous-20260923/r7-delta-components-low/proof.md and
  review-luna/review.md (A4 hostile control).

check.py uses exact Q-polynomial identities and homogeneous infinity
substitution; the independent plane resultant checks the normalization
calculation. check.log records its successful run. During development a
symbolically unexpanded zero and an accidentally nongeneric trial point
(-2,1) caused assertion failures; expansion and trial e=2 corrected the
checks, without changing any theorem identity. Fresh review should attack
local-to-global projective-pair transport and the complete-support adapter.
If transport fails, the algebraic census and certified anchor survive but
the Ω-wide group/exclusion suffix becomes conditional.
