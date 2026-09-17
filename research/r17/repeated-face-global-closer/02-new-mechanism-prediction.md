# R17-RF — normal-cofactor mechanism prediction

17 September 2026. Written after the ingestion and hostile-control commits and before the new proof/checker work. Terminal verdict: **OPEN**.

## MECHANISM

Work with a genuine polynomial common approximation H and ORIGINAL lower remainders U,V:

    P=H^r+U, Q=H^s+V, 1<r<s.

Normalize beta by a legal scalar target change first. Keep the complete identity

    J(P,Q)=J(U,V)+H^(r-1)*(r J(H,V)+s H^(s-r) J(U,H)).       (NC)

The proposed global closing condition is not field degree one. It is that the lower pair itself has the SAME nonzero constant Jacobian:

    J(U,V)=J(P,Q)=kappa.                                  (K2)

The first proposed theorem is a rigidity statement for this double-Keller condition, with arbitrary nonlinear U,V and all 1<r<s, not just (2,3). If it holds, the remaining production problem is whether the two native edge towers and finite support force the normal cofactor in (NC) to vanish. The distinction between an equality and a congruence modulo H^(r-1) is the central falsification target.

Before using a face approximation, audit its exact native adapter: at the first shared signed face, does the full leading native Jacobian already force common r,s powers? This is a classical-looking leading-form fact and will be checked against existing literature/repository statements, not advertised as a novel repeated-face theorem. If it makes the 'no simple root' condition automatic at this scope, record that redundancy explicitly.

## WHY IT IS NOT AN OLD FAILED SHAPE

The proposed rigidity theorem works entirely in C[x,y] and assumes TWO literal nonzero constant Jacobian identities. It neither assumes invertibility of U,V nor passes to an auxiliary source cover. It must therefore be proved without first using JC2 for the lower pair. The intended proof will inspect the commuting polynomial

    W=r V-s U H^(s-r),  J(H,W)=0,

and the GLOBAL polynomial factorization consequences of this relation. Any common-polynomial-generator theorem used here must have its exact primary-source scope checked. There is no claim of novelty if the statement is an existing rank-one or dependent-polynomial rigidity result.

The proposed producer is substantially more vulnerable: (NC) only gives

    J(U,V) == kappa mod H^(r-1).

Replacing this by (K2) would be failed shape 15 (loss of native terms), or shape 3 if justified from bounded normal jets. The controls below are deliberately designed to decide this BEFORE attempting an induction. No positivity, normality, finite etaleness, or conductor-unit claim is inserted.

The historical numbered guards from the gap map apply as follows: 1,2,11 forbid a field/cover shortcut; 3,12,15 guard the cofactor producer; 9 forbids substituting a P-only critical-point test; 14 requires an all-r,s proof; 16 forbids declaring H a legal new coordinate or using degree_y as the induction measure. Guards 4–8 and 10 are not premises of the rigidity proof, and no consequence of them is silently imported.

## FIRST LEMMA

Candidate NC-R: let U,V,H be complex polynomials and 1<r<s. If

    J(U,V)=kappa!=0,
    J(U+H^r,V+H^s)=kappa,

then H is constant.

This is a proposed theorem, **OPEN** at registration. It is not allowed to assume that U,V are polynomial coordinates. A proof restricted to an already-known automorphism lower pair will be recorded at that weaker scope and will not feed a universal descent claim.

Proposed original-ring proof route: J(H,W)=0; determine whether H=h(K), W=w(K) with K polynomial is legitimately available; then use the original Jacobian identity for U,V to force a product of two polynomials to be a nonzero constant. Check all constant, zero, repeated-root and common-generator strata. In particular s-r>0 is essential and must not disappear under differentiation.

## FALSIFIER

First use C01–C12 from `01-hostile-controls.md` on every claimed intermediate. In addition preregister these all-degree native polynomial tests. They are NOT proposed Keller counterexamples.

Set

    H=x^3*y^5+x*y^3 = x*y^3*((x*y)^2+1).

For every 1<r<s, define the first test pair

    P=H^r+x+y,
    Q=H^s+x+2*y.                                      (F1)

Prediction: it has the full (u,v)=(3,5) RNS rectangles, monomial boundary roots, primitive x- and y-supports, repeated first mixed face, the correct nonzero constant Jacobian coefficient, and J=1 on both full coordinate axes. More strongly J-1 should be divisible by H^(r-1), but not identically zero. Thus any proposed obstruction based only on face/axis values or a fixed H-adic jet must identify the missing normal cofactor.

A second test is

    U=x+y, V=y+H^r,
    P=H^r+U, Q=H^s+V.                                (F2)

Prediction: the lower pair now satisfies J(U,V)==1 mod H^(r-1) but J(U,V) is not constant, despite finite allowed supports and exact axis restrictions. This is the direct falsifier of an unproved congruence-to-equality step in the producer. Neither F1 nor F2 is asserted to satisfy the actual full corrected endpoint of its derived native pair.

For any prescribed FIXED jet depth N, choosing r>N should make these normal jets agree with the relevant constant equation. This would refute only fixed-depth jet arguments. It would NOT refute a depth bound depending on r,s or all-row polynomial identities.

Predicted first-face substitution is x=tau*X, y=tau^-1:

    H=tau^-2*X*(X^2+1).

The nonzero face roots of P therefore have multiplicity r. Check this literally; do not conflate the root of H with the face polynomial of P.

Additional falsifiers: r=s admits obvious shear-like exceptions to a careless extension of NC-R; rational H,U,V may invalidate the global factor argument; treating a common generator K as an invertible source coordinate is forbidden. A failed polynomial identity, a valid polynomial double-Keller example with nonconstant H, or a gap in the common-generator step stops the claimed proof.

CAS limits: exact symbolic arithmetic only, each local command capped at 45 seconds and modest memory; no support-count campaign. Several bounded instances supplement an all-parameter paper proof and are not substituted for it.

## TERMINAL COMPOSITION

If NC-R is proved and (K2) is produced for an actual nonconstant RNS common approximation by ALL native equations, that RNS pair is impossible. A universal such producer would then enter Table A's U5/C0 reduction and the explicit four-inverse assembly, with each review boundary retained.

If only NC-R is proved, or if F1/F2 kills the producer, the verdict stays **OPEN**. Record the exact missing normal-cofactor implication and pivot rather than calling NC-R a solution. It is permissible to conclude that this mechanism, at the tested scope, supplies a rigorous consumer and a rigorous barrier but not a universal mechanism.

OPEN
