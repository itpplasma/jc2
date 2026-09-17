# Every polynomial primitive for the new producer descends to the surface

Date: 2026-09-16. This composes the exact codimension-one image result in 07 with the trace mechanism of the branch's 05-primitive-descent-under-composition.md. It is not a proof of JC2 or existence of a bracket-one pair.

Let B=C[q,w,r]/(q^k r-p(w)) and phi^*:B -> A=C[x,y] be the polynomial Poisson embedding of 05-polynomial-poisson-lift-and-torsion-identification.md, for k,d>=2 and p(w)=w(w^d+c^d). Identify B with its image in A. Write K=Frac(B), L=Frac(A), with [L:K]=d(k-1)+1>1.

## 1. Divisorial saturation

    A intersect K = B.                                      (S)

PROOF. Let R in K pull back to a polynomial in A. If R had a pole along a prime divisor E of Spec(B), the image theorem in 07 says that phi hits the generic point of E. There is a prime divisor E' in the source lying over it. The map is etale, so the corresponding order of vanishing is preserved (in particular, a pole remains a pole). This contradicts regularity of the pullback. Hence R has no divisorial pole on Spec(B), and normality of B gives R in B. The reverse inclusion is immediate. QED.

It suffices here that the image contain every codimension-one point; surjectivity at the d omitted closed points is unnecessary.

## 2. Primitive-descent theorem, for every first coordinate

Let F,h in B, and assume P=phi^*F is a polynomial submersion on A^2. If Q in A satisfies

    J(P,Q)=phi^*h,                                          (1)

then there is G in B with

    Q=phi^*G, {F,G}=h.                                      (2)

There is no degree bound, support bound, homogeneity assumption, generic-fibre rationality assumption, or requirement that Q was already a polynomial in the surface generators. Indeed F need not initially be assumed submersive at the finitely many omitted target points.

PROOF. The derivation D=J(P,-) on L restricts, by the Poisson identity, to delta={F,-} on K. The polynomial-plane submersion lemma proved in 04-universal-plane-torsion-module.md gives

    ker(D:L -> L)=C(P),

which is already contained in K. Let N=[L:K] and put R=Tr_(L/K)(Q)/N. Derivations commute with trace for finite separable extensions: extend D uniquely to a normal closure and use uniqueness to commute it with each K-embedding, then sum. Thus D(R)=h and D(Q-R)=0. Consequently Q-R belongs to C(P), hence to K. Its trace is zero by the definition of R, whereas the trace of a K-element is N times that element. Since the characteristic is zero, Q-R=0. Therefore Q lies in A intersect K. By (S), Q belongs to B. Injectivity of pullback then yields {F,G}=h. QED.

## 3. Consequences

For every F as in the theorem there is an injective C[F]-module map

    B/{F,B} -> A/J(P,A), [h] -> [phi^*h].                    (3)

It follows from the chain rule that this map is well-defined, and (1)-(2) give its injectivity. For F=q, the preceding torsion-identification theorem says more: its image is exactly the torsion submodule. For general F no such description of the entire image is claimed.

In particular, for every F in B the following are equivalent:

    P=phi^*F has a polynomial Jacobian-one mate in A;
    F has a polynomial Poisson mate G in B with {F,G}=1.      (4)

A mate in the first assertion makes P a submersion, so the theorem applies without an additional hypothesis in (4). Conversely the Poisson identities prove the forward pullback implication. Moreover EVERY plane polynomial mate in (4) descends to B.

Because phi has the explicit collision in 05, every pair in (4) would be a polynomial Keller counterexample. A search for a mate outside the surface subalgebra cannot evade the Darboux equation; such a mate would automatically lie inside it.

## 4. An all-degree exclusion of polynomial coordinates

No nonconstant element of phi^*B is a polynomial coordinate of A. More generally, a proper finite-index Poisson subfield K of the standard symplectic field C(x,y) cannot contain a polynomial coordinate of C[x,y].

PROOF OF THE GENERAL STATEMENT. If U in K is a polynomial coordinate, choose V with C[x,y]=C[U,V], rescaled so J(U,V)=1. The derivation D=J(U,-) preserves K because K is a Poisson subfield, and its constants in L=C(U,V) are C(U), already contained in K. Apply the same normalized-trace argument to D(V)=1. It forces V in K, hence K=L, a contradiction. QED.

This does NOT prove that the elements of B have no polynomial Keller mates: it proves that any such mate would give a genuine nonautomorphism, as required by the counterexample objective. Calling 'Keller first coordinate' the same as 'polynomial coordinate' at this step would simply assume JC2.

## 5. What remains

No polynomial Poisson pair F,G with {F,G}=1 has been found or excluded in this ring. The exact three-equation system for its k=d=2 member is recorded in 06-cubic-producer-literal-terminal-system.md. The descent theorem removes a possible additional mate-outside-the-subalgebra loophole, but does not solve that system or supply coverage of every hypothetical plane counterexample.
