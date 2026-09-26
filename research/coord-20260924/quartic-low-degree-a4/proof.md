# Low-degree quartic A4+2A2 marked frames and source exclusion

AUTHOR-PROOF; fresh independent review required. Base
35d8834cee42a01a10e16f4c198dce18e12fa219. Removes only the lower-degree
restriction from the reviewed odd-degree quartic packets. No authority edit.

## Theorem 1: the nodal carrier

For each s in {7,9,11,13,15}, let p,q in C[t] have degrees (4,s), with
p' having three simple roots. Suppose their images are distinct isolated
cusps A4,A2,A2 and all other finite singularities are nodes. Then one
full-complement four-meridian frame g1,...,g4 identifies the cusp groups
as <g1,g2>, <g2,g3>, <g3,g4>, with A4 the middle group. Every transitive
finite action therefore has defect mu-w-sum(delta_i)<=0. Under the
reviewed saturated-source contract, such a curve cannot be the complete
sole active support of a noninvertible plane Keller map.

The proof imports Sections 1,3,4,5 of
`research/coord-20260924/quartic-unbounded-marked-transport/proof.md`
and its `review-luna-low/review.md` at the stated base. Those sections
use s>=17 only through existence of a real nodal anchor in Section 2.
Here are exact anchors supplying that missing input in every lower degree.

## Exact anchors, including complex collisions

Set p=t^4-2t^2 and q_j=4t^j/j-4t^(j-2)/(j-2). Use q=q_7 for s=7,
and q=q_7+q_s for s=9,11,13,15. They have degree s and real coefficients.
Their derivative is p'H with H=t^3 (s=7) or H=t^3+t^(s-4).
At zero H'=0, H'''!=0, so the germ is A4. At ±1 H' is nonzero,
so these germs are A2. The A4 leading odd coefficient is -4/5;
q(1)=-8/35 (s=7), or -8/35-8/[s(s-2)], and q(-1)=-q(1).
Thus the cusp images are distinct despite the equal outer x-values.

All off-diagonal collisions of p satisfy either z=-t or t²+z²=2.
For the second component put U=t+z, V=tz=(U²-2)/2. The divided difference
F(U)=(q(t)-q(z))/(t-z) is symmetric and hence polynomial in U,V.
After substitution it is a nonzero scalar times (U²-4)B_s(U), with

    B7  =5U4+16U2-4,
    B9  =5U6-60U4-84U2+16,
    B11 =315U8+1120U6-17940U4-13056U2+2144,
    B13 =385U10-6790U8+7000U6+86920U4+37904U2-5696,
    B15 =91U12+336U10-12180U8+24640U6+72000U4+20736U2-2944.

`check.py` proves by rational polynomial Euclidean arithmetic that each
B_s is squarefree and nonzero at U=0,±2. Each root gives ONE unordered
pair {t,z}, obtained from T²-UT+(U²-2)/2=0. The discriminant 4-U² is
nonzero there; locally U is a coordinate on the unordered collision
curve. A simple zero of the divided difference therefore gives transverse
branches, provided neither parameter is critical. Critical collisions
are excluded below. Notice ±U are distinct pairs and usually distinct
nodes: the number here is deg B_s, not half that degree.

For opposite pairs write q=t^5 A_s(t²). Explicitly,

    A7  =4y/7-4/5,
    A9  =4y²/9-4/5,
    A11 =4y³/11-4y²/9+4y/7-4/5,
    A13 =4y4/13-4y³/11+4y/7-4/5,
    A15 =4y5/15-4y4/13+4y/7-4/5.

The exact checker proves A_s squarefree, A_s(0)A_s(1)A_s(2)!=0,
and gcd(A_s(y),A_s(2-y))=1. Each root supplies one transverse opposite
pair. The first conditions exclude zero, critical parameters ±1, and
extra preimages ±sqrt(2) of the middle cusp. The outer cusp fibre has
only ±1, whose images are already distinct. Thus no complementary
collision uses a critical parameter either.

A triple image among {a,-a,b,-b}, a²+b²=2, forces an opposite pair,
hence q(a)=q(b)=0. The last gcd excludes exactly this. Degenerate fibres
were treated by the cusp checks. This accounts for every pair and every
possible triple, over C, not only the real corridor.

The resulting node counts are 5,8,11,14,17. As an independent behavioral
oracle, the projective degree-s rational curve has arithmetic genus
(s-1)(s-2)/2, infinity pair (s-4,s) with delta (s-5)(s-1)/2,
and cusp delta 2+1+1. The residual delta is 3(s-1)/2-4, exactly these
counts. The checker verifies that formula separately from pair counting.
The proof does not infer nodality from genus alone.

## Coefficient locus, corridor, and transport

For completeness, label the critical parameters c1,c2,c3 with c2 at A4.
Write p'=a product(t-ci), q'=p'H, and
H=h0+sum_{j=2}^{s-4} h_j(t-c2)^j, with a*h_(s-4)!=0.
Together with additive constants this is an irreducible smooth coefficient
space over the distinct-ci base. The exact cusp conditions are open:
H'(c1)H'(c3)!=0 and p''(c2)H'''(c2)-p'''(c2)H''(c2)!=0.
Thus this description remains valid already at s=7. Every parametrization
in Theorem 1 lies in it after labeling. Finiteness follows from p;
birationality follows since the function-field degree divides gcd(4,s)=1.

The nodal locus with isolated distinct cusp images is Zariski open by the
reviewed incidence argument, including its regular-diagonal clarification.
The nonzero first odd cusp coefficient prevents residual collisions
approaching critical diagonals. The coprime leading degrees prevent escape
to infinity. The anchors above prove this open subset nonempty; it is
therefore dense and path connected. This uses the displayed coefficient
space, not an unproved connectedness of general equisingular moduli.

At each real anchor, for -1<x<0 the four p-roots are real and ordered
-b,-a,a,b. All collisions encountered along the corridor are nodes;
their half-twist detours have trivial conjugation effect in the ACTUAL
complement because the relevant two meridians commute. The reviewed
corridor argument acquires the outer cusp groups on pairs (1,2),(3,4)
and the middle cusp group on (2,3), in one transported frame. A generic
four-punctured fibre generates the full affine complement. The reviewed
marked simultaneous-resolution transport along the nodal locus applies:
the infinity pair (s-4,s) is coprime also for all five present degrees,
and the marked infinity line has intersection s. It transports all cusp
inclusions and meridians together. This proves the frame assertion.
The support union inequality and original saturated-source contradiction
are exactly the reviewed consumer. No old CLEAN-CHAIN author-only claim
is used.

## Theorem 2: smooth-contact original sources

The same source exclusion holds if all finite noncusp singularities are
contacts of exactly two smooth branches, under the SAME original-normalizer
branch-separation and saturated-source contracts as
`research/coord-20260924/quartic-all-contact-source/proof.md`
and its `review-luna-low/review.md` at the frozen base.

Here p and q may both vary; the fixed-p Hermite degree bound is unnecessary.
The original coefficients lie in the exact-cusp open subset of the
irreducible coefficient space just displayed. The nodal open is dense,
so it meets every arbitrarily small complex neighbourhood of that point.
Choose a nearby nodal member and a small analytic parameter arc to it,
remaining in the exact-cusp locus and nodal off the central parameter.
One can use a generic line in local affine coordinates, shrinking the
arc to avoid the proper algebraic bad locus away from its origin.

Choose disjoint small plane balls around the original singularities,
small pair disks over their x-neighbourhoods, and external connectors
from a common regular reference fibre. Compact exterior pieces transport
under this small deformation. Each simple p-critical point continues
uniquely, with p'' nonzero; the local x-projection stays Morse. The exact
A4/A2 conditions retain its first odd local coefficient nonzero, so
these cusp germs, their local braids, and their attached connectors are
equisingularly transported. Fixing numerical jets is stronger than needed:
constant local embedded type with the simple x-projection supplies this
local transport. Distinct plane cusp images stay separated. Simultaneous
critical x-values are accommodated in disjoint pair disks as in the
reviewed assembly.

At a smooth two-branch contact of multiplicity n both branches remain
graphs over x (their p-derivatives are nonzero). Their difference has
n zeros counted with multiplicity in the chosen disk by the argument
principle; in the nearby nodal member these are n simple zeros. Its
boundary braid is unchanged. Thus the exact SAME F4 quotient construction
as the reviewed assembly gives

    G_near = G_original / <<[r_j,s_j] for original contacts j>>.

No other singularity is created outside these balls: compact exterior
transport, regular-diagonal exclusion, fixed cusp type, and the fixed
coprime infinity pair supply the needed bounds. Every connector and every
cusp subgroup is transported in this one construction. Original-source
branch separation makes each [rho(r_j),rho(s_j)] trivial, so the original
transitive action factors through this quotient. Theorem 1 gives
mu-w-sum(delta_i)<=0 for that SAME action; the original saturated budget
gives mu-w-sum(delta_i)=1+u>0, contradiction. No perturbed Keller map
is asserted or needed.

## Scope and closest controls

Theorems 1 and 2 remove s>=17 for this exact profile at s=7,9,11,13,15.
Together with the reviewed high-degree theorem this covers odd s>=7.
Degrees below 7, other cusp profiles, nonsimple critical points, multiple
active components, general admission, row 8c and JC2 are not claimed.
The dirty-frame and local-neighbourhood controls lack the full corridor
and simultaneous marked transport used here. The plane-specific input
is the reviewed original-plane saturation/branch-separation contract.
The exact computations certify five complete anchor curves, not arbitrary
source admission; the parameter-space theorem supplies the universality.
