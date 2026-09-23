# An active vertical line through the node preserves the C1 obstruction

23 September 2026. **AUTHOR-PROOF; fresh independent review pending.**
Base: `3b450b37f4eb5cf7e227326eb9d2e531506301ee`.

## Claim and scope

**Theorem VLN.** No actual plane Keller map has ramified target support
exactly

    C1: y²=x(x+1)²,
    C2: (y-1)²=(x+2/3)³,
    L: x=-1,

or an affine image of this union. The degree is unrestricted. Additional
inactive components are permitted only through the already reviewed purity
reduction [S6]. L is retained as an active component throughout the argument.

The new implication is that OB at the ordinary triple point makes the
line meridian central in the represented group. More precisely, if a,b
are the two C1 branch meridians there, then

    π1(C²\(C1∪C2∪L)) / <<[a,b]>>
          ≅ π1(C²\(C1∪C2)) × Z_L.                       (1)

This is an isomorphism with meridian markings, not an assertion that the
unquotiented complement splits. The Z_L factor is not killed. Reviewed
centrality of the C1 meridian in the pair complement then makes a=b in
(1). Actual OB gives disjoint supports, hence their common image is 1.

The original carrier is the finite normalization Y of C[P,Q] in
C(source), containing the actual source X=C². The only source-specific
input is Theorem A through OB. No abstract permutation action is promoted
to a source. The complete source budget remains an additional necessary
constraint, recorded below; contradiction occurs before it is needed.

## Pinned inputs and closest control

- [TA] `research/coord-20260922/genus-drop-attack/proof.md`, section 2,
  Theorem A, and `review-theoremA-sonnet/review.md`: missing curves in Y
  are pairwise disjoint, analytically unibranch, with normalization A¹.
- [OB] `research/coord-20260922/bm1-r7-iii-star-e0-special-deck/proof.md`,
  section 1, and `review-opus/review.md`, section 1: on every local orbit
  at most one target analytic branch acts nontrivially.
- [M] `research/coord-20260922/bl3-r7-iii-star-mixed-line-b23/proof.md`,
  section 2, and `review-opus/review.md`: at e0=1 the marked pair group
  is `<m> × <p,q | pqp=qpq>`, with every C1 meridian conjugate to central m.
  Only this exact point is used; no family-constancy extension is needed.
- [S6] is used at precisely the purity scope stated in [M]'s review,
  section 1: inactive components do not obstruct factoring the actual
  monodromy through the complement of the ramified support.
- Closest control: `research/coord-20260922/w4r1-mixed-type-union-product/proof.md`,
  Theorem G and its three-concurrent-line control. That theorem cannot
  peel L: L meets C1 at a singular point. In addition, its infinity
  condition is not available for this vertical line. Here splitting is
  proved only after a specific OB commutator is imposed.

`freeze.json` records full hashes of these source inputs and this packet.
No status file, plan, graph, or route ledger has been changed.

## Exact geometry and complete singular list

Put D=C1∪C2 and f=f1 f2, monic of degree four in y. Its x-projection has
six exceptional values: -1,0,-2/3 and the three simple roots of

    M(x) = -4x³ -(71/9)x² -(362/81)x +361/729.

The discriminant of M is -305935616/531441. None of its roots is
-1,0,-2/3. The singular values represent, respectively, the C1 node,
the C1 vertical tangency, the C2 cusp, and three transverse C1–C2 nodes.
This is also the exact reviewed geometry of [M]. At x=-1,

    f1(-1,y)=y²,          f2(-1,y)=y²-2y+28/27.

The two C2 roots are distinct and nonzero. At n=(-1,0), writing u=x+1,
C1 has equation y²=-u²+u³ and two smooth branches with slopes ±i.
L has tangent u=0, distinct from both. Therefore n is an ordinary
triple point of the complete union, with branches C1+, C1-, L.
L meets C2 in two other ordinary nodes, at y=1±i/(3√3).
There is no cusp or other singularity on L.

For independent algebraic checks, `check_geometry.sage` uses both
elimination and the polynomial parametrizations

    C1(t)=(t²,t(t²+1)),       C2(t)=(t²-2/3,t³+1).

These locate the two different C1 normalization points over n and the
two distinct C2 intersections with L without identifying the C1 branches.

## Full presentation with the vertical line retained

This derives (1) topologically, with all connector relations. Let B be
the six exceptional x-values and choose a base x* outside B. A generic
fibre is C minus four points, with group F4. Take a geometric set of
base lassos δ_j around B. Choose the section outside a disc containing
all four roots over these finitely many paths and discs. A continuous
section over all x can alternatively be chosen with positive real
y(x)>1+sum of absolute values of the coefficients of the monic f;
the root bound keeps it disjoint from D. This fixes the splitting and
based braid actions, with no hidden section twist.

Write β_j∈Aut(F4) for these based monodromies. Over C\B the group is
F4 semidirect the free group on δ_j, with the relation

    δ_j^-1 v δ_j = β_j(v)        (v in a free basis of F4).    (2)

Filling every exceptional fibre in C²\D kills every δ_j and gives the
usual complete affine van Kampen presentation

    G0 = <F4 | β_j(v)=v, every j and every basis v>.           (3)

Monicity is important: the four roots do not escape at a finite x,
and no finite vertical-asymptote relation is missing. This is affine
space, so no projective relation at infinity is imposed.

For C²\(D∪L), fill all fibres except x=-1. The lasso δ_-1 survives;
call its section lift t. It is a meridian of L at the section point,
transported along the same base path. The complete presentation is

    G+ = <F4,t | β_j(v)=v (j≠-1), t^-1 v t=β_-1(v)>.         (4)

In particular the cusp, the C1 tangency, and all three mutual-node
relations from (3) are retained exactly, with their original connectors.

Choose the fibre basis adapted to the lasso to -1. In a small disc about
that value, the two roots approaching 0 lie in one small y-disc; the
two C2 roots lie in disjoint discs outside it. The C2 roots are analytic
single-valued functions across this disc. Their motions are contractible
inside those disjoint discs. The nodal braid is thus a full twist on
exactly the two C1 punctures, supported in the first disc; it fixes the
complement. Transport this whole picture and its paths back along the
same lasso tail. The resulting free basis is (a,b,c,d), with a,b the two
C1 puncture meridians and c,d the C2 puncture meridians. In one Artin
convention, writing h=ab, its automorphism is

    β_-1(a)=h a h^-1,   β_-1(b)=h b h^-1,
    β_-1(c)=c,          β_-1(d)=d.                           (5)

The inverse convention replaces h by h^-1 and has the same normal
closure of relations. Equations (4) and (5) include the two L–C2 node
relations: t commutes with c and d in this adapted basis. They have
not been dropped or inferred from deletion of L.

The a,b just used really are local C1 branch meridians at the triple
point: keep x at a nearby point on the local lasso, take the small
meridians in its y-fibre, and use their common tail from the basepoint.
This is the standard fibre inclusion into the local triple complement.
The section loop t can be brought to the same local neighbourhood;
its local presentation says the product of the three branch meridians
is central. Equivalently it is the mapping-torus relation (5).
No equality of a and b is assumed at this stage.

Now impose [a,b]=1. Then (5) is the identity on all of F4, so (4) says
t is central. Also, the entire missing node relation in (3) is restored:
β_-1(v)=v is equivalent to [a,b]=1, since β fixes c,d and its relation
on a says that b commutes with a. Thus (4) becomes exactly

    < F4 | all relations of (3)> × <t>,

which proves (1). This argument is unchanged by simultaneous transport
of all four fibre generators and β along the lasso tail. It is not a
claim that β fixes an arbitrarily chosen unrelated basis.

## Actual-source application and budget

Suppose a Keller map with the stated full ramified support exists.
Let Y→C² be its finite normalization, X=C² its original source,
Z=Y\X, and ρ:G+→Sym(μ) its actual monodromy. Preserve all missing
components, including unramified ones; a fixed sheet is not declared
retained. Purity [S6] only removes inactive target meridians from the
representation's domain, not missing source points from Y.

At n, the local sheets split into orbits corresponding to points of Y
above n. A point in X contributes a trivial one-sheet orbit because the
Keller map is étale there. At a point of Z, [TA] gives a single missing
analytic branch whose image lies in just one of C1+, C1-, L. The local
cover extends across the other branches, whose meridians therefore act
trivially on that orbit. This is precisely reviewed OB, with all three
branches kept. In particular supp ρ(a) and supp ρ(b) are disjoint, so
ρ([a,b])=1. Therefore ρ factors through (1).

By [M], every meridian of C1 in G0 is its central element m. The two
local branch meridians a,b map to that same m, and to zero in the Z_L
factor because they are fibre loops. Thus ρ(a)=ρ(b). Equal permutations
with disjoint supports must both be the identity. Every C1 meridian in
G+ is conjugate to a, so C1 is unramified, contradicting the stipulated
ramified support. This proves VLN for all μ; transitivity and any finite
bound on μ are not needed for this last implication.

The complete source budget, on the very same Y and all its missing
curves Zi, is [TA]'s companion Theorem B:

    μ-1 = sum_i m_i + sum_{z∈Z}(d_z-m_{i(z)}).

Here m_i is the generic local degree of Y→C² along Zi, d_z is its local
degree at z, and i(z) is unique by disjointness. Every term in the
second sum is nonnegative and only finitely many are nonzero. No
component over L or inactive target curve is omitted. The argument
above gives a contradiction before this stronger constraint can be
used; it makes no unsupported replacement of this budget by a
support-size bound.

## Independent generic-projection oracle and controls

The universal proof is (2)–(5) plus reviewed [M] and OB. A separate
Sage 10.9 / sirocco run on the full degree-seven arrangement uses the
generic rational projection X=x+(3/7)y. It has seven strands and ten
critical fibres, listed with all Artin words and geometric local words
in `generic.log` and `generic_data.txt`. The component labels 0,1,2
mean C1,C2,L; the base strand labels are [1,0,0,1,2,0,1].

The critical fibres are three C1–C2 nodes, two C2–L nodes, the triple
point [0,0,2], the C2 cusp, two C1 tangencies and one C2 tangency.
The triple is the unique local six-exponent full twist on three strands.
`check_generic.sage` imposes only the commutator of its two C1 branches,
while retaining *every* generic-projection van Kampen relator. The
simplified presentation in `generic.log` is literally Z²×B3. This
independently reproduces (1) in a projection where L is not vertical.
`check_marked.sage` transports every original strand and the two triple
branch words through the simplification isomorphism; it checks that all
three C1 strand meridians and both local C1 words equal the same central
element. Thus abstract group isomorphism alone is not the oracle. A deliberate
mutation multiplying a branch word by the retained L meridian changes
its central coordinate, so this check distinguishes keeping L from
killing it.

Negative local control: three concurrent lines have group Z×F2. In S3,
a=(12), b=(23), l=(ab)^-1 satisfy the triple's central-product relation
(the product is 1), but a and b do not commute. This fails OB and
shows why an unqualified product decomposition is invalid. Conversely,
imposing [a,b] in that local group gives Z³, exactly as the node-filling
argument predicts. This is a local control, not a complete Keller datum.

Dimension two enters at [TA] and at the plane punctured-fibre group.
The three-dimensional normalization control in `docs/control-normalization.md`
has neither a missing-curve unibranch theorem of this form nor this
plane-curve complement presentation. No dimension-free inference is used.

Each run is limited by `timeout 120`; `runs.json` records exit codes.
The first marked check timed out (124) in Sage's unrestricted group-word
equality after producing the marked images. The completed check uses
explicit central-letter collection and free reduction in the displayed
simplified presentation instead. The incomplete log is retained; no
conclusion is taken from its unfinished equality call.
The certificates concern this exact arrangement, not a parameter family.

## Review request and non-claims

Review (i) complete affine presentation (4), (ii) based local formula
(5) and the identification of a,b with triple branch meridians, (iii)
marked product quotient (1), and (iv) actual-normalizer OB and [M]
application. The generic computation is corroboration, not a replacement
for these all-degree arguments. Frozen inputs are base plus `candidate.patch`
and its SHA256 in `freeze.json`; no prior commit is required to reproduce.

This excludes one concrete three-active-component carrier. It does not
prove JC2, treat arbitrary extra active components, or claim a product
for the unquotiented seven-degree arrangement. A possible broader
vertical-node lemma is visible in the proof, but no additional family
or authority update is made here.
