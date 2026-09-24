# Separate unfrozen extension: minimal-degree A_(2a)+2A2

AUTHOR-PROOF, 24 September 2026. Not part of candidate.patch or freeze.json.
This note does not amend the frozen 2A4+A2 claim. Independent review needed.

## Proposed uniform theorem

For every integer a>=3, the sole-active simple-critical quartic source
carrier with cusp profile A_(2a)+2A2, odd q-degree s=2a+3, distinct isolated
cusp images, and only smooth two-branch other contacts is excluded under
the same reviewed original-plane contracts as proof.md. The proof also
works for a=2, which is already excluded. All-a here is an unbounded
degree theorem, not a finite computation. Its only new inputs beyond the
reviewed corridor/contact machinery are proved below.

## Uniform nodal seed without computation

Put m=2a+1 (odd), p=t4-2t², and

    q=4t^(m+2)/(m+2)-4t^m/m, H=q'/p'=t^(m-2).

At zero, p=-2t²+O(t4) and q=-4t^m/m+O(t^(m+2)), so the cusp is
A_(m-1)=A_(2a). At ±1, H'=(m-2)t^(m-3)!=0, giving A2.
The cusp images are distinct: p(0)=0, p(±1)=-1, q(±1)=∓8/[m(m+2)].
There is no extra point above the middle cusp since
q(±sqrt(2))=4(±sqrt(2))^m (m-2)/[m(m+2)] !=0.

Off-diagonal equal-p pairs are opposite pairs or complementary pairs
t²+z²=2. Opposite pairs have q(t)=0, hence t²=(m+2)/m, besides the
excluded diagonal t=0. The nonzero root is simple, p'(t)!=0 and
H(t)=-H(-t)!=0, so this gives one transverse node.

For a complementary pair involving t=0, equality of q would contradict
the extra-preimage calculation. Thus t,z!=0. Put r=z/t; then
t²=2/(1+r²). The denominator is nonzero on this component. Equal q
is equivalent to

    N(r)=(m-2)-(m+2)r²+(m+2)r^m-(m-2)r^(m+2)=0.

At a pair of regular parameters the two branches are tangent precisely
when H(t)=H(z), i.e. r^(m-2)=1. Substitution reduces N to
(m-2)(1-r4). Since gcd(m-2,4)=1, these two equations force r=1,
the diagonal. Thus every actual regular complementary collision is
transverse. Critical parameters cannot occur: the outer critical fibre
contains only ±1, whose q-values differ; the middle critical fibre was
checked above. The intersection of opposite and complementary pair loci
also lies over t²=1 and is not a collision.

Every triple image in a nondegenerate p-fibre {t,-t,z,-z} contains an
opposite pair. Oddness of q then forces the third value to be zero as
well. Both squares would equal (m+2)/m, contradicting t²+z²=2.
Degenerate fibres have already been checked. Hence all remaining finite
singularities are ordinary nodes, uniformly in a. The genus residual
predicts 3(s-1)/2-(a+2)=2a+1 nodes, but no node count is needed for
the proof. No numerical test or degree cutoff enters this seed argument.

## Constant rank at the minimal degree

Over the labelled simple-critical quartic base, choose c as the high cusp
and write q'=p'H, deg H=s-4=2a-1. At c use the normalized Morse coordinate
u=t-c=u(z)=z+O(z²), p-p(c)=kz², k!=0. Then

    d q(c+u(z))/dz = 2k z H(c+u(z)).

Consequently the odd q coefficients z³,z⁵,...,z^(2a-1) vanish exactly
when the odd coefficients z¹,z³,...,z^(2a-3) of H(c+u(z)) vanish.
Composition by u(z)=z+... is triangular on jets. Each displayed equation
has coefficient 1 in the new H Taylor coefficient of matching odd degree,
and depends only on coefficients of that or smaller degree. In increasing
degree these a-1 rows have distinct nonzero pivots, so their rank is
exactly a-1 at every base point. The corresponding kernels are a vector
bundle, hence smooth irreducible. The exact next odd coefficient at
degree 2a-1, the two outer H' values, and the top degree coefficient
are open conditions, simultaneously nonempty by the seed.

All parametrizations of the proposed carrier lie in this locus: p' divides
q' at the three cusps, and the displayed odd-jet vanishing is exactly the
high cusp condition. Finiteness and birationality follow as before.
The nodal/isolated-cusp locus is Zariski open with the same regular,
critical-diagonal and coprime infinity boundary checks. The explicit
real seed proves it nonempty, hence connected and dense.

## Consumer and remaining strip gap

The seed has the real corridor with A2 outer pair groups and the
A_(2a) middle pair group. The reviewed arbitrary-cusp corridor permits
every odd exponent. The connected nodal locus transports the entire
marked frame. Density and the reviewed varying-p,q contact quotient
then factor the same original source action and contradict its positive
saturated defect exactly as in proof.md. Plane-specific source contracts
remain explicit and no general source admission follows.

For s>2a+3 the same rank argument still applies. The tempting additions
H=t^(2a-1)+epsilon*t^(s-4) preserve the high cusp, but nodality over C
in ALL a,s has not been proved here. Collisions born near infinity as
epsilon tends to zero prevent inferring this from nodality of the seed.
Thus the remaining low strip s=2a+5,2a+7,2a+9,2a+11 is OPEN in this note;
the reviewed high-degree theorem begins at s=2a+13. The precise next
checkpoint is a uniform nodal anchor for that strip, not another rank
calculation or source-ledger argument.
