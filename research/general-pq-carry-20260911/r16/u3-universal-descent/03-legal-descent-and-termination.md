# Legal descent, well-founded termination, and the four-inverse consumer

Date: 2026-09-16. Author: GPT-6 Astra Pro.
Status: PROVED-HERE at author-proof scope for the conditional consumers; independent review pending. JD, universal source coverage and unrestricted JC2 are OPEN.

## 1. A fixed top invariant suffices on B_2

Assume an actual F,G in B_2 has bracket kappa!=0. By the imported X1 halfspace theorem its maximal weights b,d are positive. If d=m b, the common-power top relation gives G_d=c F_b^m with a nonzero constant c. The map

    (F,G) -> (F,G-c F^m)                               (1)

is a polynomial triangular TARGET automorphism, preserves the bracket exactly, and keeps both functions in the same literal ring B_2. The new maximal weight d' is strictly smaller than d. The new coordinate cannot be constant or have only nonpositive weights, by its bracket and the same halfspace theorem. Thus d'>0.

The integer

    N(F,G)=maxwt(F)+maxwt(G) in Z_>=2                  (2)

strictly decreases at (1). The symmetric move applies when b=m d. This is a complete termination proof for a FIXED grading; growth of the negative tail is irrelevant to (2).

Consequently, if JD holds for EVERY actual B_2 Darboux pair, no such pair exists. Otherwise a pair of minimal N in its polynomial target-automorphism orbit admits no divisible top step. Its two actual maxima are >1 and neither divides the other.

This does NOT let one divide their gcd in the grading or replace them by the actual weights (2,3). The smallest numerical coprime obstruction (2,3) is a test case, not a proved representative of every orbit. JD is equivalent to nonexistence of B_2 Darboux pairs: one direction is the descent proof, the converse is vacuous. This is not claimed equivalent to JC2 without a producer covering every hypothetical plane counterexample.

## 2. Why signed width is unnecessary and potentially misleading

For actual ring elements, not a Darboux pair, put

    F=q+r=q+T/q^2,
    G=q^3+qr=q^3+T/q.

The cancellation G-F^3 changes G's support extremes from (3,-1) to (0,-6). Its signed width increases from 4 to 6. Thus top cancellation need not decrease Newton width even inside B_2. The example is explicitly NOT asserted to satisfy a constant bracket. It refutes an algebraic width-monotonicity argument that fails to use that hypothesis, and motivates using (2) instead.

For arbitrary plane pairs with changing weights or intervening source automorphisms, (2) is not a common invariant. No global well-founded complexity for that broader mechanism was constructed.

## 3. Fixed total-degree descent on the plane: precise conditional statement

Suppose every non-affine polynomial Keller pair has a triangular target cancellation that strictly lowers one TOTAL degree while preserving the other. Then deg(P)+deg(Q) is a positive integer that strictly decreases. The final pair must be affine with invertible linear part. Recording all target transformations gives the original polynomial inverse by reversing their explicit inverses and then inverting the affine matrix.

This is not a proof that the cancellation premise holds. A cancellation in a different weight does not establish a total-degree decrease. Allowing arbitrary source transformations also requires charging their effect to an explicitly proved invariant.

## 4. Generic degree one yields polynomial inverse coordinates

Let Phi=(P,Q):A^2_C -> A^2_C have constant nonzero Jacobian and suppose [C(x,y):C(P,Q)]=1. This is an explicit hypothesis, not a result for arbitrary inputs.

The map is etale, hence quasi-finite and separated, and is birational. Zariski's Main Theorem makes it an open immersion into the normal target. One way to see the specialization is to factor it through a finite scheme, take the reduced closure of its open image, and use that a finite birational morphism to a normal integral scheme is an isomorphism. The original affine source is therefore isomorphic to an open U of the target.

No irreducible divisor can be omitted from U. Otherwise its defining nonconstant irreducible polynomial h(U,V) pulls back to a nowhere-zero polynomial h(P,Q) on A^2, hence to a nonzero constant. Dominance contradicts that polynomial identity. The complement of U consequently has codimension at least two.

The rational inverse coordinates a(U,V),b(U,V) are regular on U. Write each in reduced numerator/denominator form in the UFD C[U,V]. A nonconstant irreducible denominator would give a pole along a divisor whose generic point lies in U, impossible. Thus both denominators are nonzero constants, giving A,B in C[U,V]. This constructs them from the rational inverse in the degree-one function field; it does not silently assume polynomiality.

By the inverse on U,

    A(P,Q)=x, B(P,Q)=y.

Also P(A,B)=U and Q(A,B)=V on the dense open U. They are polynomial equalities and hence hold identically on A^2. All four identities have therefore been derived separately. No explicit A,B for an unrestricted unproved input is claimed.

External theorem checked in its primary source: Stacks Project, Lemma 37.43.3, tag 05K0, https://stacks.math.columbia.edu/tag/05K0 (accessed 2026-09-16). Its quasi-finite/separated and quasi-compact/quasi-separated hypotheses hold for these affine varieties. The remaining argument above is supplied here. This consumer is standard; no priority claim is made.

## Evidence

The checker tests top cancellation on actual B_2 elements, retains the width-growth negative control, and checks actual polynomial automorphisms P=x+y^d, Q=y+P^m with

    A=U-(V-U^m)^d, B=V-U^m

against all four identities independently. These are calibration examples, not an arbitrary-input inverse construction.
