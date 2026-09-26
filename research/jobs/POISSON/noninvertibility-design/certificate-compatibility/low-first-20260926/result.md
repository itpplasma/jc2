# Certificate compatibility: conditional decoder collision

## Scope

`POISSON/noninvertibility-design/certificate-compatibility`, consumer `POISSON_CANDIDATE_ADMISSION`. This update uses the concrete `φ₂` collision supplied on reopening. The dispatched context still reports `evidence_files: []` and supplies no bracket-one mate or full candidate equations.

## Exact collision and compatibility

For the supplied points,

\[
p=(1,0),\qquad p'=(-1,-2),\qquad p\ne p',
\]

the supplied exact evaluation is

\[
\phi_2(p)=(1,1,0)=\phi_2(p')\in B_2.
\]

Hence for every fixed pair of native polynomials `F,G` for which the decoded coordinates are defined by `P=F∘φ₂/2`, `Q=G∘φ₂`, evaluation gives `P(p)=P(p')` and `Q(p)=Q(p')`. This collision is therefore compatible with the full native bracket-one condition in the conditional sense: if one and the same `F,G` satisfies that condition, its decoded coordinates still have this collision. No joint solve of the collision with bracket coefficients is needed. This replaces the prior generic recommendation to include the collision equations in one combined system.

## First gap and limits

No `F,G` satisfying the native bracket-one system is supplied or established. The collision alone neither constructs such a mate nor establishes noninjectivity of the native pair `(F,G)`; it is a collision after composition with `φ₂`. Thus the conditional statement is not a bracket-one counterexample or an admitted candidate.

The exact coordinate evaluations above are the concrete collision supplied with this reopening; the dispatched capsule has no evidence path containing a definition of `φ₂` from which to independently derive them.

## Next distinct test

Provide or derive one exact native `F,G` satisfying the full bracket-one equation in the specified ring, then verify that same pair's decoder identities and membership conditions. The supplied collision then transfers automatically to its decoded coordinates; assess any claimed native-pair noninvertibility separately with a native witness.
