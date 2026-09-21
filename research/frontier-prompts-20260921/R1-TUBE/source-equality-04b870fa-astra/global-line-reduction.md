# Global missing-line reduction of the equality normalizer

21 September 2026. Author: GPT-6 Astra Pro.
Status: AUTHOR-PROOF / CLASSICAL-IMPORTED; independent application review pending.
Unrestricted JC2, universal R1 and the surviving v=1 source remain OPEN.

## 0. Source, ownership and mathematical change

Continuation of this directory's source-equality task, not a new acquisition,
H_B, union or T123 assignment. Initial main was
f08caaf84a996abe37684d92c5462ccab5109f7c. Main was refreshed through
6e6ff82e037b511c354bd27e6b34b42a19a0db81 to
be4b467ac2b306ebf8298b0215f4f0d16516d208 before this checkpoint; the intervening
changes do not alter this directory's proof or local-normalizer dependency.
Only this owned directory is written. Shared PLAN/graph parents are not promoted.

The old residual allowed the actual missing prime to have germ z^2=u^v,
with arbitrary positive odd v. A classical GLOBAL theorem about an affine
normal surface containing the affine plane rules out every v>1. This uses
the original open plane, not smoothness alone. It removes a parameter from
the original-source residual rather than declaring an abstract local model
impossible.

Inputs are separated as follows.

* proof.md Sections 1--4, blob a8558e4c9406377d6f2f6934d29f9a583833ccaf:
  independently passed at its full actual-source scope in
  ../review-source-index-663c97d4/review.md, blob
  72afc79a8156e14bacf812cb9314b1f71faa94a1.
* proof.md Sections 5--7 and local-normalizer.md, blob
  cd9bb273768f1a657691c8fcca858b40a0bf8102: AUTHOR-PROOF, not covered by that
  independent review. Their residue-one and actual local-cover identification
  are the hypotheses consumed in Section 3 below.
* The affine missing-line theorem in Section 1 is CLASSICAL-IMPORTED.
  Its primary statement/proof was read as recorded below. Its application
  and the composition here still require independent review.

## 1. The exact imported geometric statement

Over C, if a connected normal affine surface Y contains an open X isomorphic
to A2, every connected component of the reduced complement Y minus X is
irreducible and isomorphic to A1. In particular its components are disjoint
and nonsingular AS CURVES. This does not assert that Y is nonsingular along
them, nor that their images under an unrelated finite morphism are smooth.

Primary text read: A. Borisov, O. Gabber and A. Vasiu, 'On endomorphisms of
affine spaces and the Jacobian problem', arXiv:2609.05746v1, printed
Theorem 11.2(5), p.52, its characteristic-zero argument p.54, and
Corollary 11.4(1), with proof, p.55:
https://arxiv.org/pdf/2609.05746v1

The PDF has stale internal references to '30.1'; the displayed theorem is
11.2. The result needed here is solely the reduced-complement statement,
not a claim about Jacobian invertibility in that manuscript.

Corroborating published statement read: Z. Jelonek and M. Tibar,
'Bifurcation locus and branches at infinity of a polynomial f:C2 -> C',
Math. Ann. 361 (2015), 1049--1054, Definition 2.1 and Corollary 2.3:
https://doi.org/10.1007/s00208-014-1100-0
The quoted cylinder theorem applies with cylinder A1 times A1.

Classical attribution: M. Miyanishi, 'Singularities of normal affine
surfaces containing cylinderlike open sets', J. Algebra 68 (1981), 268--275,
Section 2 and Lemma 1, as attributed in the first source's Remark 11.3(2).
The original 1981 proof was NOT read in this session; its priority is credited,
not represented as a newly proved result. The later primary proof and the
published cylinder statement were read. Novelty of the present application
is unresolved. No external proof is copied into this file.

## 2. Adapter to the unchanged Keller source

Let R=C[P,Q] be the original target subring of S=C[x,y], with
J(P,Q)=kappa in C*. Put L=Frac(S), and let A be the integral closure of R in L.
The actual factorization is

    X=Spec S = A2  --open immersion-->  Y=Spec A
                                      --finite pi-->  Spec R=A2.

The established finite-normalization/source interface is used here with
these literal rings and maps. In particular Y is connected, normal, affine
and two-dimensional; X is the entire original affine plane, not an etale
cover of a smaller open set. These check all the hypotheses in Section 1.
For nonempty missing support it follows that every actual missing prime is
an A1 as a reduced curve and distinct such primes do not meet in Y.

This consequence does NOT need a coprime target-normalization degree pair,
one cusp, one missing prime, smoothness of Y, or an infinity cap. It does not
replace C/126's separate sheet-label, distinguished-target-branch, or
full-source orbit assertions. In particular the residue morphism from one
such A1 to an A1-normalized target component can still have degree greater
than one and can ramify. The conclusion is about the source curve, not its
finite image.

For the equality case below, Y minus X is the single prime M; the single-
component version Theorem 11.2(5) already suffices. Thus that application
can be checked without using the stronger multi-component statement.

## 3. Global exclusion of the v>1 equality cases

Assume the complete reduced nonproper divisor C is irreducible with
normalization A1, its finite singularities consist of N>=1 ordinary nodes
and exactly one further singularity, which is unibranch of multiplicity two.
Retain every actual-source premise of proof.md Sections 5--7.

Those author arguments give

    mu=2e, e>=2;
    one actual missing prime M, normal ramification e, residue degree one;
    target cusp type (2,(2e-1)v), with v a positive odd integer.

The full local-cover identification in local-normalizer.md gives, at its
unique missing point over the cusp, the actual surface and missing-curve germ

    (Y,M) locally = (C2_(u,z), {z^2=u^v}).                 (3.1)

By Section 2, M is nonsingular. If v>1 is odd, then v>=3 and z^2-u^v has
no linear term in the regular local parameters (u,z). Its quotient local
ring has dimension one and cotangent dimension two. It is therefore not a
regular local ring. This contradicts M being an A1. For v=1 the derivative
with respect to u is -1, and the germ is indeed smooth. Consequently

    v=1,    target cusp type (2,2e-1).                    (3.2)

This is a global source obstruction. The analytic finite maps with v>1
constructed previously remain valid local maps; they cannot be their
claimed actual normalization germs in a global affine normal surface
containing the required open A2.

Writing the target cusp as A_(2h), namely (2,2h+1), gives the sharper
source-degree identity

    h=e-1,    mu=2h+2.                                   (3.3)

Indeed the cusp delta invariant is h: in C[[t]] the semigroup generated by
2 and 2h+1 omits precisely 1,3,...,2h-1. Thus delta_cusp=e-1 and
mu=2 delta_cusp+2. Before this reduction the local relation allowed
h=((2e-1)v-1)/2 with unbounded odd v. Equation (3.3) is not merely a
renaming of that relation.

The actual local finite map is now

    (u,z) |-> (u,H_e(u,z)),
    partial_z H_e = (z^2-u)^(e-1)/c_e,
    M parametrized by (u,z)=(t^2,t),
    pi|_M parametrized by (t^2,t^(2e-1)).                 (3.4)

The map on missing normalizations still has degree one. No target or source
coordinate degree has been identified with mu.

## 4. What this DOES NOT finish

The equality-case action S_(2e) for even e and A_(2e) for odd e, and
Pic(Y)=Z[M], K_Y=(e-1)[M], are unchanged author consequences. A smooth
missing curve is compatible with all of them.

The surviving exact problem is still to exclude or exploit the ORIGINAL
finite pair pi=(P,Q) on this Y with X=A2, ramification only on M, the
v=1 germ (3.4), the prescribed source action, and all original infinity
data. The global-control.md family has a smooth missing A1 and a regular
exact volume form, but its supplied finite map has affine critical points.
It is not excluded by merely replacing 'M has normalization A1' by 'M=A1'.

The imported fibration of Y over P1, when used, is additional structure;
its special-fibre multiplicity is not automatically e, and its fibre class
is not automatically a marked Seifert meridian. This file supplies neither
the T123 actual cap slope nor ordinary generation in one retained tube.
The N=0 case, multiple bad points and higher multiplicity are not covered
by the equality argument. The wider statement in Section 2 does not by
itself close those source strata.

## 5. Controls and coordinator/review handoff

Positive source-side geometric control: the affine surfaces Y_k in
global-control.md have M=A1, as required by Section 1. Their failure is
still the simultaneous original Keller pair, not the missing-line theorem.

Local negative control: for every e>=2 and odd v>=3, the previous polynomial
finite germ exists, Y is locally smooth, and its missing ramification curve
is cuspidal. This satisfies the weaker local premises but not the full
normal-affine/open-plane premise. It prevents a false inference from
smoothness of the ambient surface alone.

Parameter controls: even v violates the unibranch hypothesis; v=1 is not
excluded. N>=1 remains essential in the half-retained equality chain.
A nonconstant residue map is not ruled out by an A1 source curve; its degree
one here comes from the earlier source-index equality, not from Section 1.

Proposed graph delta, for coordinator integration after review: add a
CLASSICAL-IMPORTED missing-line adapter and an AUTHOR-PROOF equality-case
v=1 consequence depending explicitly on proof.md Sections 5--7 and the
actual-cover identification. Do not change H_A, universal source forcing,
coverage, or JC2 from OPEN. The independently passed index identity stays
at its exact Sections 1--4 scope. PLAN's next equality task should concern
the original v=1 global finite pair, not further enumeration over odd v.

Fresh review should separately reconstruct: the imported hypotheses on the
actual affine normalization; the unreviewed residue-one equality and full
local-cover identification; the regular-local-ring test in (3.1); and the
fact that no fibration/cap or simultaneous finite-map condition was erased.
No independent reviewer was invoked by this connector session. No checker,
whole-repository gate, or Lean execution is claimed by this proof checkpoint.
