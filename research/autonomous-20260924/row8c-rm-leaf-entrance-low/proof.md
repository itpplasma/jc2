# Contracting a marked missing leaf supplies exactly its existing RM budget

24 September 2026. AUTHOR-PROOF; independent review required.
Owner: row8c_rm_universal_entrance_low. Base: 0ca981ca5228eb4310b478a2107fa0f99d3c490f.
No arbitrary row-8c admission or new exclusion is claimed.

## Exact original-source implication

Let F=(P,Q) be an original polynomial Keller map, with actual finite
normalizer Y. Let S be a smooth projective completion of this SAME
source plane, with full SNC boundary D, resolving BOTH maps P,Q to P1.
Suppose a boundary component M is the strict transform of an actual
missing prime Z_M, is a (-1)-curve, and has precisely one neighbour E
in the full boundary. Assume its normal ramification index e is at
least two. Let f be its residue degree and W its actual target image.

Contract just M, obtaining pi:S->S0 and p=pi(M). This is a uniquely
specified intermediate model once (S,M) is fixed; it is not a model
selected by abstract cable labels. Then:

1. S0 still completes the original source plane; p is a smooth point
   of E0=pi(E), away from all other boundary components. The original
   volume form has order k=e-2>=0 along E0.
2. For either output T nonconstant on M, E0 has T-pole order
   r_T=deg(T|M)=f deg(T|W). Its polar leading coefficient has a root
   at p of multiplicity h_T=r_T.
3. The entire collection of actual Y-primes centered at p is the
   singleton {Z_M}. Thus the RM identity at p is exactly

       h_T = 1 * f * deg(T|W).

   If both outputs are nonconstant, the vector RM identity consumes
   exactly the existing marked cap, with no additional prime.

In particular, an e=3, residue-one leaf of literal projection degrees
(2,3) gives a volume-order-one predecessor and an unsplit leading-root
vector (2,3). This is a positive conditional entrance to RM, but it
does not give the split face [s(s-1)]^2, a second root, a global
pole-one coordinate, or the NQ/TD full boundary corridor.

Original carrier: the same resolved original plane and actual Y.
Extra information beyond Q54: an algebraic (-1) boundary leaf resolving
both output pencils, with its actual prime marking. Q54 does not
provide this. Consumer: the reviewed RM theorem. First checkpoint:
whether the marked topological cap admits precisely this simultaneous
pencil model without changing the leaf hypothesis. This remains OPEN
for arbitrary row 8c.

## Proof

A smooth rational (-1) leaf contracts to a smooth boundary point, and
the inverse operation is one free boundary blowup. Its complement is
the unchanged original affine plane. Write local parameters (t,u) at
p with E0=(t=0). Since the divisor of the original volume form is
supported on the full boundary, near p it equals

    t^k U(t,u) dt wedge du,

where U is a unit. Under the free blowup u=tw its exceptional order
is k+1. The actual Keller identity gives order e-1 along M: at its
generic finite target image the tangential map is separable and the
normal ramification contributes e-1. Hence k=e-2.

Fix T nonconstant on M. The morphism T:S->P1 restricts to a
nonconstant morphism on M=P1 and therefore takes the value infinity.
All polar components of T belong to D, because T is polynomial on
the original plane. M itself is not polar. Since its sole boundary
neighbour is E, E must be a polar component, and T^{-1}(infinity)
meets M only at q=E intersection M. If its multiplicity on E is r,
the local equation of this infinity fibre at q is a unit times a
local equation of E to the power r: no other polar component passes
through q. The boundary is SNC, so its restriction to M has a zero
of order r. Consequently deg(T|M)=r. The function-field tower gives
deg(T|M)=f deg(T|W).

On S0, T has no local pole outside t=0. Therefore H=t^r T is regular
near p by normality, and its restriction to t=0 is not identically
zero. Also H(p)=0: a unit H would give v_M(T)=-r, whereas T is
finite at the generic point of M. Thus p is an RM leading root.

The morphism S->P1 x P1 has a Stein factor equal to the normalization
of this target in the original source field, restricting to Y over
the affine target. Every actual missing prime has its strict transform
on S, with unchanged divisorial valuation. A prime whose center on
S0 is p must therefore have its strict transform among the divisors
contracted by pi. The only such divisor is M. Conversely M has center
p. Thus Z_p={Z_M}, and v_M(t)=1. Applying reviewed RM gives h_T=r_T,
proving all the assertions. No smoothness of Y is used.

## Exact limits of the selection and of further blowups

This lemma retains the simultaneous-pencil resolution hypothesis.
Starting from a model resolving only F:S->P2 does not license it:
the rational projections P2-->P1 can have base points at infinity,
and resolving them can alter M's self-intersection and valence.
Likewise a topological solid-torus cap is not a specified algebraic
(-1) divisor. No such conversion is inferred here.

On a model where both pencils are already resolved there is no RM
leading root at a smooth point of a polar boundary component away
from the other boundary components. Indeed the morphism to P1 takes
infinity there, and 1/T is locally a unit times t^r; its reciprocal
has unit polar leading coefficient. Further resolution therefore
cannot itself manufacture the desired entrance. This does NOT
refute existence of a suitable intermediate blowdown model: the
lemma above constructs one under its explicit leaf hypothesis.

The decisive missing step is now precise: either supply the marked
simultaneous-pencil leaf model from the complete row-8c source, and
then supply a SECOND root not accounting for that leaf; or select
another intermediate model whose complete RM sum exceeds an actual
global budget. Contracting the known leaf and recounting its degree
alone gives equality and cannot exceed that budget.

## Dependencies and evidence

The exact dependency is Theorem RM and its scoped independent review
in research/autonomous-20260923/row8c-index-placement-max/. The actual
normalizer/strict-transform dictionary is the one in
research/frontier-global-20260920/C/201-actual-keller-source-interface.md
and its 202 scoped review. The closest covering control is
research/autonomous-20260923/row8c-two-level-transport-low/proof.md;
the nonstub and formal nonstub controls remain outside this lemma's
simultaneously resolved global Keller hypotheses. No control is
combined into a synthetic source.

This is a surface argument using contraction of one rational curve,
intersection with a pencil fibre, and the surface RM theorem. It makes
no dimension-free inversion assertion and does not affect the C3
normalization control. No CAS claim, test run, independent review,
universal exclusion, authority update, commit, or push is asserted.
