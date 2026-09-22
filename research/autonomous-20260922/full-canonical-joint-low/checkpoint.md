# Full canonical lattice and rational slice: Low checkpoint

22 September 2026. Owner: full_canonical_joint_low. Status: OPEN checkpoint;
the auxiliary argument below is AUTHOR-PROOF, not independently reviewed.
Base: bd4c254e5d3f308c486f79cba26493db8985df54. No authority changes.

## Exact question and outcome

On the original S=C[x,y], let u be nonsingular and let v in Frac(S)
satisfy Jac(u,v)=1. Put K=C(u), let C be the smooth complete generic
curve, let D contain ALL poles of v on C with reduced multiplicity,
and put alpha=d_(C/K)v. Test whether the ENTIRE space

    V=H0(C,omega_C(D))/alpha,       M=V intersect S

can satisfy S M=S and V intersect K=0 (with rank at least two).
No selected submodule is admissible. The consumer is the unrestricted
source unit-section producer. The missing information beyond the two
reviewed controls is precisely the joint force of fullness, a rational
slice, and source generation on this same plane.

OUTCOME: no control and no obstruction to this conjunction were found.
The Low attempt stops at the explicit specialization bridge below and
is ready for Max continuation. The discussion is not a new exclusion.

## A general reduction available without a hidden polynomial mate

Write delta=Jac(u,-). Every source pole divisor E of v is a component
of some fibre u=c. Indeed, at a prime f defining E, if delta(f) is a
unit in the DVR S_(f), the leading term of a pole of order n>0 has
delta-order -n-1, contrary to delta(v)=1. Thus delta(f) is divisible
by f. On the smooth locus of E this says du restricts to zero along
E. In characteristic zero u is constant on the integral curve E,
so f divides u-c for some c in C.

Nonsingularity makes every fibre smooth and reduced, with its distinct
irreducible components disjoint. For a component E of u=c set t=u-c.
It is a uniformizer at its generic point. Delta preserves this DVR,
annihilates t, and induces a nonzero derivation on C(E): the source
Hamiltonian vector field is nowhere zero and tangent to the fibre.
The kernel of this derivation on the one-variable field C(E) is C.

If v has order -n at E, reducing t^n delta(v)=t^n modulo t shows
that the leading coefficient of t^n v belongs to C. Subtract its
constant multiple of t^-n from v and repeat. This constructs a unique
finite principal part

    p_E(t)=sum_(j>=1) c_(E,j) t^-j,  c_(E,j) in C,

such that v-p_E(t) is regular at E. Zero is allowed. This process is
finite, uses the actual same base coordinate t, and does not select
unrelated local transverse coordinates.

Consequently a rational function h(u) makes v-h(u) polynomial if and
only if p_E is identical for every component E of each fibre. For the
forward implication, h has the same principal part on every reduced
component. Conversely sum the common principal parts at the finitely
many pole fibres. The resulting subtraction has no prime divisor pole
anywhere in A2. Since C[x,y] is a UFD, it belongs to C[x,y].

This reduction neither assumes nor proves matching principal parts.
It handles components where v was regular by requiring their principal
part to be zero. In particular it cannot discard the extra component
of a disconnected fibre. It also shows that a rational slice for a
submersion whose every fibre is irreducible can be adjusted to a
polynomial slice. This observation is not an inverse theorem.

## The first unresolved bridge

A possible obstruction would establish the following implication:

    full canonical M generates S
      ==> p_E agrees across every component of every fibre.       (G)

This would upgrade a rational slice to a polynomial slice. It would NOT
alone prove a unit section or JC2, since the original Keller problem
already has a polynomial slice. It would isolate global polynomiality
as a consequence of the relaxed hypotheses, rather than construct a
countercontrol. No proof of (G) is supplied.

The attempted valuation argument fails exactly here: logarithmic pole
bounds on the complete GENERIC curve control horizontal places. They
do not directly bound the specialization of a section of V along a
vertical component of u=c. Multiplication or division by u-c changes
vertical valuations while leaving generic logarithmic membership
unchanged. Saturation identifies M only after all these changes and
all components are tested. A stable-model or residue claim must prove
its adapter to this precise intersection M; it cannot silently replace
M by a preferred canonical-extension lattice.

Thus the following stronger tempting assertion is also unproved:
different principal parts force every element of M to vanish at some
source point. No source point or common factor was produced outside
the already reviewed family. The proposed affine-line shortcut has
the same gap: restricting a generically logarithmic differential to an
affine-line component does not, without a specialization theorem,
prove at most a simple pole at that line's completed infinity.

## What the unchanged controls do and do not say

The reviewed full-space rational-slice family has
M=sum_(i=0)^(g-1) C[u] x^(g+1+i), source ideal (x^(g+1)), and different
principal parts on two components of u=0. Repeating that family, or
applying a plane automorphism, cannot test joint unit generation.
Changing v by h(u) changes neither alpha nor its generic pole marking,
since h(u) is a constant on C. It therefore cannot repair that ideal.

The reviewed all-fibre selected-module family has source unit ideal,
but alpha is holomorphic and nonzero, so its full canonical space
contains 1 and it has no rational slice. Its selected module cannot
serve as the full V here. No combination of these two carriers was made.

For any rational slice on a geometrically integral generic curve,
V intersect K=0 follows already from the nonconstant rational function
v having a pole: dv has a pole of order at least two there, whereas
sections of omega(D) have at most simple poles. Hence the main new
content of the relaxed test is full-space SOURCE GENERATION, not this
base-field avoidance condition.

## Max handoff and provenance

Continue either by constructing one genuinely different full-space
source-plane control, or by resolving a precise specialization theorem
linking generic logarithmic bounds to source values of M. The component
principal parts above give explicit data for such a theorem to consume.
Do not infer (G), a vanishing point, or a unit section from generic
residues alone. An exact control still must compute C, all v poles,
all of V, and the complete saturated M including every special fibre.

Read: current PLAN and frontier; big-picture-strategy/round-2.md priority 1;
log-module-special-fibre-max/proof.md and review-astra/review.md;
cas-rational-slice-full-space-low/proof.md and review-astra/review.md;
the source-carrier mathematical contract. No new literature premise,
CAS computation, independent review, or formal verification is claimed.
The auxiliary argument concerns curve components of a plane submersion,
and makes no inference that the three-dimensional control is invertible.
Only this assigned directory was written; no commit, push, or index change.
