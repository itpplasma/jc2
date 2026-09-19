# Y2 retained/missing endpoint premise review

19 September 2026. **Luna review: PASS WITH SCOPE.** This note audits only
the proposed endpoint deduction; it does not review M1/review153, construct a
source record, or prove a same-source contradiction.

## Frozen inputs

The review was run against `main@b3a67326` and the unchanged packets
`frontier-survivor-gluing-20260919/04-finite-cycle-and-stabilizer-rigidity.md`
and `frontier-cross-domain-20260919/05-multibranch-retained-sheet-and-inertia.md`.
The finite-cycle input is reviewed at its stated scope (review 134), and the
retained-sheet inclusion is independently reviewed at the finite multibranch
scope (review 124). Their exact hypotheses remain attached to every use.

## Conditional endpoint lemma

Let (X=\mathbb A^2\subset Y=\operatorname{Spec}S) be the actual finite
normalizer and (pi:Y\to\mathbb A^2) its finite map. Let (D) be the actual
nonproper-value curve and (C_{\rm ret}) the union of closures in (Y) of
retained source divisors. Assume:

1. (p\in\Sigma_{\rm mb}(D)) is a finite multibranch point supplied by the
   finite-cycle result;
2. (D_i\subset D) is a component through (p);
3. (D_i) is a component of the **actual nonproper-value locus**, not an
   arbitrary discriminant or branch curve; and
4. the retained-sheet inclusion
   (pi^{-1}(\Sigma_{\rm mb}(D))\subseteq C_{\rm ret}) holds.

The boundary-image adapter proves that the generic point of (D_i) lies in
the closed image (pi(Y\setminus X)). Otherwise an open neighborhood (U) of
that generic point would satisfy (pi^{-1}(U)\subset X), making (F) finite
over (U), contrary to generic nonproperness. A height-one point of
(Y\setminus X) above the generic point therefore closes to a missing prime
divisor (E) with finite dominant map (E\to D_i). Finiteness then gives a
point (q\in E\cappi^{-1}(p)), while (4) gives (q\in C_{\rm ret}). Hence

\[
q\in E\cap C_{\rm ret}\setminus X,\qquad \pi(q)=p.
\]

This remains valid at singular, tangent, or cuspidal points. It proves no
smoothness, transversality, positive intersection multiplicity, ramification
index (e_E>1), or finiteness of a retained curve over (D_i).

## First unsupported bridge

The boundary-image adapter is now proved at the stated actual-nonproper
component scope. The first remaining unsupported implication is

\[
q\in E\cap C_{\rm ret}\setminus X
\Longrightarrow
\text{a contradiction from }J(P,Q)=1\text{ and the full source }\mathbb C[x,y].
\]

No smoothness, transversality, positive intersection multiplicity, ramification
index, or retained-curve finiteness follows. The endpoint-to-contradiction
step remains the live Y2 frontier problem.

## Falsifier and scope controls

The identity finite map (Y=X=\mathbb A^2), paired with an abstract nodal
curve such as (y^2=x^2(x+1)), remains a logical control against applying the
cycle argument to an arbitrary curve rather than the actual nonproper locus.
It is not a Keller counterexample. The cyclic/separate-cyclic, cusp, infinity,
and automorphism controls remain controls for the endpoint contradiction.

## Required next bridge

Use the now-proved boundary-image adapter to freeze one same-source endpoint
record, then derive a source-polynomial/constant-Jacobian incompatibility or
characterize the surviving endpoint class. No Y2 contradiction or unrestricted
JC2 conclusion is certified here.
