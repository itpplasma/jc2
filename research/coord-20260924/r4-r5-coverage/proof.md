# Source coverage for the next R4 carrier: mu=11, r=5

24 September 2026. AUTHOR-PROOF / SOURCE-COVERAGE; independent review required.
Exact base and patch digest: freeze.json. Reviewed inputs: dependencies.md.

## Carrier and conclusion

Retain the original plane Keller pair `(u,v)=(y,x) o F`, field degree
11, complete nonproper support D union D', and exactly the same two
missing primes E(3,2), E'(2,1). The image D is `v^2=u^3`; D'^nu is A1
and now `deg(u|D'^nu)=5`. No r=4 theorem is asserted at this new degree.
Let Y be the full finite normalizer and

    rho:Z -> A1_u x P1_v,       f=pr_u rho

its proper normalization in the SAME original field C(a,b).

This packet proves the exhaustive alternatives:

| Generic genus | Actual mate-polar sections | Further source geometry |
|---|---|---|
| 0 | 4 | Smooth Z; nodal rational trees; exactly five nodes; four-mark cross-ratio constant or degree <=2 |
| 1 | 2 | Smooth Z; reduced connected arithmetic-genus-one fibres, at most two components; at least one reducible fibre |

Neither branch is excluded or realized here. No new special-fibre
passport census is performed. The cross-ratio conclusion concerns the
rational branch only; it is not a rational parametrization of the
elliptic branch.

## 1. The exhaustive numerical fork and the actual generic omissions

The reviewed every-target-coordinate directional identity counts BOTH
actual primes, with their residue and projection degrees:

    R_u=(3-1)*2*2+(2-1)*1*5=13,
    R_u=11+2g+k-2,             hence 2g+k=4.

Since g>=0 and k>=1, precisely `(g,k)=(0,4),(1,2)` occur numerically.
The generic finite missing points are two closed points p_E,p_E' on
the complete generic curve, of degrees FOUR and FIVE over C(u).
They are distinct, with normal indices three and two. Over an algebraic
closure these are nine finite omissions, additional to the k poles.
Their residue degrees are not their ramification indices.

For pole orders m_i>0 the SAME mate has sum m_i=11 and

    div(dv)=2[p_E]+[p_E']-sum_i (m_i+1)[P_i].             (1)

Its degree is 13-(11+k)=2-k, which equals 2g-2 in both branches.
For genus one (1) gives a degree-zero principal divisor after dividing
dv by a nonzero regular differential. It is a necessary Picard-group
condition, not a sufficient source construction or a contradiction.
The retained generic fibre has Euler characteristic -11 in either case.

The reviewed genus-zero two-polar theorem addresses `(g,k)=(0,2)`
and directional equality R_u=11. It does not address `(1,2)` at R_u=13.
The reviewed elliptic one-polar theorem addresses `(1,1)`, not `(1,2)`.
The completed r=4 argument concerns exactly `(0,3)` and degree-four
partner residue data; none of its finite passport tables covers r=5.

## 2. Whole-source geometry valid on both branches

Every complete nonproper component is finite over u. Over a small base
disc, all its finite v-values are bounded. The exterior finite etale
cover therefore fills uniquely as disjoint cyclic charts
`(u,z)->(u,1/v=z^m)`. The entire reduced inverse image of v=infinity is
finite etale of generic degree k over A1_u, hence k disjoint sections.
This reviewed filling argument does not use genus zero or k=1,2,3.
It gives smoothness near EVERY infinity point, not selected closures.

The reviewed C3 theorem makes Y smooth along the entire index-three
residue-two prime E, independently of r. The reviewed index-two source
contract makes Y smooth along E'. All singular points of the actual
normalizer lie on missing primes, and the list is complete. Hence Y,
and after the exhaustive infinity filling also Z, are smooth.
These are the same source inputs used for r=4, with their r-independent
hypotheses restated; the r=4 conclusion itself is not imported.

The morphism f is proper and flat with connected fibres: generic
geometric integrality is the reviewed directional source input;
normality and Stein factorization give connectedness; torsion-freeness
over C[u] gives flatness. Every fibre component maps finitely onto
{u=c} x P1_v, so contains a polar point. It meets the retained plane:
otherwise its finite part would be a vertical missing prime, which
neither E nor E' is. The source submersion makes each component
generically reduced; Cohen--Macaulayness removes embedded points.
Thus every fibre is reduced, connected, of arithmetic genus g, with
at most k irreducible components. Each polar mark is a smooth fibre
point and belongs to only one component.

The actual E is A1_w with u=w^4 after rescaling, and its point above
u=0 is the reviewed rank-zero cusp point. The actual E' is A1_z,
with u=U(z) a polynomial of degree five. Its individual image branches
are immersed by the reviewed mu=11 Orevkov equality adapter, whose
hypotheses do not constrain their u-degree. Near any U-critical point
its selected local summand is the cyclic fold

    v=q,     u=h(q)+s^2,     dq|E' nonzero.

This identifies singularities of f there but does not assume they are
nodes before their fibre genus is known.

## 3. Rational branch: five nodes before any incidence census

When g=0, normalization of a reduced connected arithmetic-genus-zero
curve gives a tree of smooth rational components with seminormal
multiple intersections. Here it is a Cartier curve on a smooth surface.
A seminormal b-branch point has embedding dimension b, so b<=2.
Consequently all finite fibres are nodal trees with at most four
components, each carrying a polar mark.

The rank-zero E point is therefore one node of Z_0. No other E point
is a fibre singularity, since d(w^4) is nonzero there. At E' the fold
above shows U'=0 precisely at fibre singularities. Nodalness forces
h''!=0, hence each root of U' is simple. There are exactly four such
points because deg U=5. No other finite singularity is possible: away
from E union E', the map on smooth Y is etale; its Jacobian cannot have
an isolated zero. The infinity charts are smooth over u as well.
Thus there are exactly FIVE nodes in all finite fibres together.
Critical values may coincide; no count passport is inferred yet.

## 4. Rational branch: a bounded four-mark cross-ratio

On this same nodal rational family take

    L=omega_(Z/A1)(P_1+P_2+P_3+P_4).

On a component its degree is -2 plus its nodes and polar marks.
It is nonnegative: every component has a mark, and every component
of a reducible fibre has a node. The total fibre degree is two.
The zero-degree components are exactly terminal components with one
mark; two such components cannot be adjacent, since there are four
marks altogether. The normalization sequence on a rational tree gives
h0(L)=3, H1(L)=0 and global generation. Thus f_*L is a rank-three
bundle and evaluation defines a relative conic model, contracting
precisely those zero-degree ends.

Fibrewise the image is either a smooth conic carrying four distinct
marks, or two lines, each carrying two marks, meeting at one node.
Marks remain distinct: a contracted one-mark end moves its mark to
its attaching point, which is distinct from all other attachments and
marks. Each contracted end has square -1 and lies away from every
surviving balanced node. The local total space at a surviving node
is therefore unchanged and has equation xy=u-c, up to a unit.
This construction retains the original family for all source data;
it is used only to read the four-point moduli function.

Let lambda in C(u) be the cross-ratio of the four generic polar marks,
with any fixed ordering. It is neither 0 nor 1 nor infinity generically.
It extends as a map A1_u->P1. It takes a boundary value 0,1,infinity
exactly at a balanced (two marks on each side) node of the conic model.
Every such preimage is SIMPLE. To verify this locally, use xy=u-c
at that node. Coordinates of two marks on one side have distinct
nonzero limiting x-values; those on the other have x=(u-c)/y with
distinct nonzero limiting y-values. The cross-ratio for the pairing
has one difference equal to (u-c) times a unit, all required denominator
differences units. Thus its boundary parameter has order one. Other
orderings replace lambda by a fractional-linear transform permuting
0,1,infinity. Contracted tails do not change this calculation.

There are at most five such finite boundary preimages, because each
requires one of the five actual nodes. If lambda is nonconstant of
degree d on P1_u, its three boundary fibres have total degree 3d.
The single base-infinity point removes at most d of that degree from
the finite base. Therefore

    2d <= #finite boundary preimages <=5,   so d<=2.       (2)

If lambda is constant, its value is outside {0,1,infinity}; no balanced
node occurs. Statement (2) is a source-derived bound, not an arbitrary
search range. It neither fixes the four-pole mate nor gives a passport
census or a birational three-mark product retaining all four marks.

## 5. Elliptic branch: a genuine uncovered case with reducible fibres

When g=1, the same f has reduced connected arithmetic-genus-one fibres
with at most two components. Genus zero is unavailable: a complete
generic elliptic curve cannot have function field C(u,t). The degree-two
linear series of its two polar points would give a double cover of P1,
not a birational coordinate; discarding that extension changes the carrier.

At least one finite fibre must be REDUCIBLE. Otherwise all fibres are
integral curves of arithmetic genus one. The reviewed elliptic proof's
suffix then applies verbatim: each fibre has trivial dualizing line
bundle (including nodal or cuspidal limits); cohomology and base change
make a global relative generator eta; its wedge with du is a nowhere-zero
regular form on the original A2, hence a constant multiple of its volume
form. The actual Keller mate then has dv equal to a nonzero constant
times eta on the generic complete curve. This contradicts its two poles.
The number one in the original theorem was used to FORCE fibre
integrality, not in this suffix. Here integrality is an explicit
contradictory alternative, so the inference is correctly conditional.
The dualizing-generator suffix is asserted only under the all-integral
hypothesis; it gives no exclusion when a reducible fibre is present.

Reducibility is precisely a real obstruction to reusing that suffix.
For example take a smooth elliptic curve times A1, mark two distinct
constant sections, and blow up one marked point over u=0. The special
fibre is the elliptic curve plus a rational tail, with one mark on each.
The total surface is smooth, the fibre is reduced of arithmetic genus
one, and both components are marked. Its dualizing sheaf restricts to
O(-1) on the tail; a global fibre dualizing section vanishes there.
Thus two marked sections and smooth total space alone do not make the
relative dualizing sheaf globally generated. This is a family-geometry
control, not the degree-eleven finite mate or an original-plane source.

## 6. Cheap controls and the next exact checkpoints

Both genus/polar alternatives survive a degree-eleven line-cover test.
Use the r=4 control's cusp permutations
`a=(1 2 3)(4 5 6)`, `b=(2 7 5)(3 4 8)` and its four transpositions
`(1 9),(1 10),(1 11),(1 2)`. Add `(1 7)` to split a cycle of their
product, or `(1 2)` to merge two cycles. The action stays transitive;
the cusp braid holds; the infinity product has four or two cycles.
Finite ramification is 13 in both cases, giving genus zero or one.
check.py verifies the exact cycle lists. These are controls for line
coverings only, with no joint A1 residue embeddings or original plane.

Rational first checkpoint: retain the actual degree-four and degree-five
missing curves and the same degree-eleven mate over a four-mark family
with constant, linear or quadratic lambda. A proposed three-mark-style
incidence obstruction must first survive the balanced-node degenerations;
no such obstruction is asserted here.

Elliptic first checkpoint: locate the zero divisor of a relative Hodge
generator across the required reducible fibres on the unchanged source,
or produce another invariant preserving the elliptic function field and
the actual two-pole mate. The rational triad and the genus-zero two-polar
conic theorem supply neither producer. The rational-tail control is the
first falsifier of an unsupported global-generation claim.

These are two necessary source branches, not a claim that both occur.
The r=5 carrier and all broader targets remain OPEN. The dimension-two
inputs are the complete curve fibres, their dualizing forms and marked
nodal geometry; no inference applies to the three-dimensional control.
