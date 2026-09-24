# Quartic (4,17) common-frame anchor in the full complement

2026-09-24. AUTHOR-PROOF; independent review required.
Base: a0e9639ee5278ca8d550477c7e6b098dbde3d757.
Mode: REPAIR. This packet writes no authoritative repository status.

## Exact claim

Put

    p=t^4-2t^2,
    q=4t^17/17-4t^15/15+4t^7/7-4t^5/5,
    C={(p(t),q(t)):t in C}.

C has precisely A2 cusps at t=-1,1, an A4 cusp at t=0, and twenty
ordinary nodes. For G=pi1(C² minus C), there are four positive generic
fibre meridians g1,g2,g3,g4, in ONE based frame, and actual based cusp
subgroups

    K_- = <g1,g2>, K_0 = <g2,g3>, K_+ = <g3,g4>.

These four meridians generate the FULL affine complement group. Consequently,
for every transitive finite G-action on mu>1 letters, let w be the support
size of a positive meridian and delta_i=|supp(K_i)|-w. Then

    delta_- + delta_0 + delta_+ >= mu-w.                 (FF)

No node-rule assumption or finite-index bound enters this implication.
The conclusion transports to the exact distinct-critical-value member

    epsilon=1/100,
    p_e=t^4+(4e/3)t^3-2(1+e)t²,
    q_e=integral p_e'(t)(t³+t^13) dt, q_e(0)=0.

More generally it transports along any marked equisingular path from the
anchor preserving the infinity line. An optional unbounded-family candidate
is separate in `extension.md`; it is not needed for the anchor theorem.

## Exact singularity audit

We have q'=p'H, H=t³+t^13. The three zeros of p' are 0,±1.
At zero, p=-2t²+t^4 and q=-4t^5/5+O(t^7), so the cusp is A4.
At ±1, H'=3t²+13t^12=16. In a Morse coordinate for p, the first odd
coefficient of q after removal of its even part is nonzero of order three:
q'=p'H implies that coefficient is a nonzero multiple of H'(±1).
Thus both germs are A2. Coprime degrees 4 and 17 imply birationality
(the function-field degree divides both degrees); p makes the map proper.

Here is a complete finite collision check, performed over QQ by `check.py`.
Write q(t)=t A(v), v=t², and F(v)=v A(v)². Equal p-values at distinct
parameters mean either z=-t or z²=2-t²; these exhaust the factorization

    p(t)-p(z)=(t-z)(t+z)(t²+z²-2).

For z=-t, the nonzero collisions are roots of

    L(v)=A(v)/v²=4v^6/17-4v^5/15+4v/7-4/5.

L is squarefree, avoids v=0,1,2, and gcd(L,1+v^5)=1. Hence these six
v-values each give one ordinary node, with distinct slopes H(t),H(-t).
For the second factor, define

    B(v)=[F(v)-F(2-v)]/(v-1)^3.

B is a squarefree degree-fourteen polynomial, avoids 0,1,2, and is
coprime to F. Its roots pair under v <-> 2-v. Each pair gives precisely
two distinct nodes, exchanged by q <-> -q. The simple zero of
F(v)-F(2-v), with F(v)!=0, says that the two y-branches cross transversely;
the x-coordinate v(v-2) is unramified away from v=1. Thus there are fourteen
more nodes. gcd(L(v),L(2-v))=1 excludes triple collisions joining the two
lists. Within either list a fibre has at most these four normalization
points; a triple necessarily includes an opposite pair, already excluded.
Finally A(1),A(2) are nonzero, so the cusps are isolated from other branches.
All gcd assertions are exact in QQ[v], without numerical root classification.

`check_distinct.py` is a second, different oracle at e=1/100. It eliminates
t from p_e(t)=x and q_e(t)=y and computes the discriminant in y of the
monic quartic equation. It has degree 51 in x, factors at the three critical
x-values with exponents 5,3,3, and its residual is a constant times the
square of a squarefree polynomial of degree twenty, coprime to those three
factors. Away from critical x, all four branches are regular graphs, so an
exponent-two discriminant zero is precisely one transverse node. A triple
would have discriminant order at least six. This certifies the distinct
member directly rather than inferring nodality from small numerical e.

## One real corridor; actual node relations remove its detours

For every real x in (-1,0), the four real roots are

    t1=-b < t2=-a < t3=a < t4=b,
    a=sqrt(1-sqrt(1+x)), b=sqrt(1+sqrt(1+x)).

All four vertical values q(tj) are real. At x=-1 the pairs (t1,t2)
and (t3,t4) collapse to -1 and 1. Their q-values are distinct because
q(-1)=-q(1)!=0. At x=0 the pair (t2,t3) collapses to zero, while the
other two values are distinct from it. Fix one nonsingular reference fibre
in the corridor and its usual real geometric meridian basis, labeling
meridians by tj rather than by the instantaneous order of q(tj).

This corridor contains finitely many collisions. Every collision is an
ordinary node by the audit. At a collision precisely two vertical points
coincide, and every other vertical point is separated from them. The pair
is therefore adjacent in the vertical real order close to the collision.
Choose a small pair disk and a stem from the common fibre basepoint outside
that disk. Detour the x-value by a consistently chosen semicircle. The
local open braid is a half twist supported in that pair disk. Its Hurwitz
formula, after tracking normalization labels, leaves one meridian unchanged
and conjugates the other by its partner (with inverse for the opposite
convention). The ACTUAL full-complement node relation is [g_i,g_j]=1,
so the tracked meridians are the same group elements after the detour.
The other two stems can be kept outside the disk and are fixed.

If two nodes have the same x-value, their vertical pair disks are disjoint:
a shared puncture would give a triple point. Their supported half twists
commute and the identical argument applies simultaneously. At x=-1 the
two cusp disks likewise are disjoint, despite equal critical x-values.
Each cusp group can be based through the same reference corridor, ending
in its own disk. We do not replace their product monodromy by one cusp.

Induction through ALL corridor collisions gives one unchanged labelled
frame g1,...,g4 at both ends, modulo the actual node relations. The local
cusp disks at the endpoints contain exactly their indicated pair, so their
based local groups are exactly the images of the pair subgroups displayed
above. This is the degree-four version of the explicit supported-detour
argument in reviewed C/244--245; the additional spectator puncture is fixed
because the half twist has pair-disk support. No normalization tree alone
is used to infer a group frame.

Bounded x bounds all roots of p(t)=x and hence q(t). Thus the projection
has no finite-base escape. Affine Zariski--van Kampen makes the generic
four-punctured fibre group surject onto the full complement group G.
Additional off-corridor node relations remain relations of G; they cannot
invalidate the equalities or generation just established in G. We neither
replace G by a neighbourhood group nor assert a presentation omitting
those relations. Computing every off-corridor relator is unnecessary for
this surjectivity and support argument.

## All-index support inequality

All positive meridians of the irreducible curve are conjugate, so each gj
has support size w. Let A_i be the support of K_i. Then A_- intersects
A_0 in at least supp(g2), and A_+ intersects A_- union A_0 in at least
supp(g3). The union of the three A_i is the support of G, hence the whole
letter set by transitivity and mu>1. Inclusion-exclusion gives

    mu <= |A_-|+|A_0|+|A_+|-2w = w+sum_i delta_i.

This proves FF for every finite transitive action at once. No proposed
positive-defect action of the full marked group can survive this argument.
Local-neighbourhood N1/F_s models lack exactly this fibre surjection plus
corridor acquisition and are not counterexamples.

## Marked transport to the exact nonsymmetric member

Consider the displayed polynomial family (p_e,q_e), e in C. Outside finitely
many e, it has precisely the same A4+2A2 cusp types and twenty ordinary
nodes, isolated from the cusps. This good locus is Zariski open: bad
collisions, extra preimages and tangent coincidences are algebraic incidence
conditions; infinity escape is excluded by coprime fixed degrees (4,17).
The coefficients are bounded locally and leading coefficients are fixed;
as |x| grows, the four leading q-values are proportional to the distinct
fourth roots raised to the seventeenth power. The cusp types have fixed
nonzero characteristic coefficients on the good locus. The exact audits
show that both e=0 and e=1/100 belong to it. A complex line minus finitely
many points is path connected; no claim that the real interval is good
is needed.

Along a path in this locus label the nodes and cusps continuously. At
infinity the parametrized projective branch has orders (13,17), one fixed
Puiseux pair, and fixed intersection multiplicity 17 with the infinity
line. The standard simultaneous point resolution therefore has constant
configuration along the path, both at the finite A4/A2/nodes and for the
curve together with the infinity line. Local centres move as sections.
A horizontal field tangent to the resolved divisor strata trivializes
this proper family over small parameter intervals; patch along the compact
path and descend the exceptional fibres. This gives a marked ambient
homeomorphism of (C²,C), preserving positive meridians, the three cusp
subgroup inclusions and the infinity marking. This repeats the construction
of reviewed C/258--260 with fixed pair (13,17). In particular both repeated
meridians in the spanning path are transported by ONE homeomorphism.

## Source scope, controls, and first remaining gap

If this curve is the complete irreducible ACTIVE support of an actual
plane Keller source within the reviewed saturated-source contract, that
contract gives mu-w-sum(delta_i)=1+u>0. FF contradicts it. Inactive
decorations are allowed only as in that existing contract. No Keller map
is manufactured by the deformation; the same source action and markings
are transported on the complement. Unrestricted quartic admission, mixed
active supports, row 8c and JC2 remain open.

Closest controls: N1/F_s in bp1-ff-review-theorem-e-residue; dirty basis in
w4r3-gen-p-shelling. The former omits full-complement relations. The latter
mixes connector bases; here a single real corridor, supported local detours,
and then one ambient isotopy supply every occurrence of every meridian.

Decisive review obligations: pair-supported transport with four punctures;
separate cusp groups at the coincident outer critical x-value; and marked
transport across the connected good parameter locus. The exact anchor and
its all-action inequality are the primary review target.
