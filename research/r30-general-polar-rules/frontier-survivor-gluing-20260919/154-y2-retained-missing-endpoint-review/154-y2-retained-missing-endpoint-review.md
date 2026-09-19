# Y2 retained/missing endpoint premise review

19 September 2026. **Luna review: FAIL WITH SCOPE.** This note audits only
the proposed endpoint deduction; it does not review M1/review153, construct a
source record, or prove a same-source contradiction.

## Frozen inputs

The review was run against `main@b3a67326` and the unchanged packets
`frontier-survivor-gluing-20260919/04-finite-cycle-and-stabilizer-rigidity.md`
and `frontier-cross-domain-20260919/05-multibranch-retained-sheet-and-inertia.md`.
Both packets are author-level inputs at the relevant retained-sheet adapter;
their exact hypotheses must remain attached to every use.

## Conditional endpoint lemma

Let (X=\mathbb A^2\subset Y=\operatorname{Spec}S) be the actual finite
normalizer and (pi:Y\to\mathbb A^2) its finite map. Let (D) be the actual
nonproper-value curve and (C_{\rm ret}) the union of closures in (Y) of
retained source divisors. Assume:

1. (p\in\Sigma_{\rm mb}(D)) is a finite multibranch point supplied by the
   finite-cycle result;
2. (D_i\subset D) is a component through (p);
3. there is a missing height-one divisor (E\subset Y\setminus X) with
   (pi|_E:E\to D_i) finite and dominant; and
4. the retained-sheet inclusion
   (pi^{-1}(\Sigma_{\rm mb}(D))\subseteq C_{\rm ret}) holds.

Then finiteness and dominance give a point (q\in E\cappi^{-1}(p)), while
(4) gives (q\in C_{\rm ret}). Hence

\[
q\in E\cap C_{\rm ret}\setminus X,\qquad \pi(q)=p.
\]

This remains valid at singular, tangent, or cuspidal points. It proves no
smoothness, transversality, positive intersection multiplicity, ramification
index (e_E>1), or finiteness of a retained curve over (D_i).

## First unsupported bridge

The finite-cycle conclusion alone does **not** supply the missing divisor (E).
The first unsupported implication is

\[
\beta_1(G_D)\ge1
\Longrightarrow
\text{some }E\subset Y\setminus X\text{ is dominant over a component }D_i
\text{ through the selected }p.
\]

The finite-cycle packet supplies (p\in\Sigma_{\rm mb}(D)), but no boundary
label. A separate boundary-image lemma is required: every relevant component
of the actual nonproper locus must be the dominant image of a missing
height-one divisor in (Y\setminus X). Until that adapter is proved, Y2 is
only the conditional endpoint lemma above.

## Falsifier and scope controls

The identity finite map (Y=X=\mathbb A^2), paired with an abstract nodal
curve such as (y^2=x^2(x+1)), shows that a finite normalization cycle by
itself does not force any missing divisor. This is a logical control, not a
Keller counterexample. The cyclic/separate-cyclic, cusp, infinity, and
automorphism controls likewise do not supply the missing boundary-image
adapter.

## Required next bridge

Prove the boundary-image lemma for an actual nonproper Keller source, or
characterize the surviving class in which a finite-cycle point has no missing
divisor above its branches. Only after that may an endpoint argument couple
volume-form orders, source polynomiality, fiber data, and (J=1). No Y2
contradiction or unrestricted JC2 conclusion is certified here.
