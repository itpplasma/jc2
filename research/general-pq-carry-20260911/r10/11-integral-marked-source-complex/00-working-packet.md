# R10-11 working packet

Date: 2026-09-15. Decision: FOLLOW THROUGH, with a coefficient-ring repair.
Worker: worker/r10-11-integral-marked-source-complex-20260915.
Base main fetched twice: 2eee20e8262c66033c8242ba76061f175d71436d.
Only this worker branch may be modified. New claims remain AUTHOR PROOF,
not independently reviewed, and are not promoted in the main proof graph.

## Terminal claim

For every actual corner and every coprime 1<m<n, construct a finite literal
coefficient complex whose source section vanishes on a field-valued fibre
exactly when the complete affine-linear marked Keller system is soluble.
Retain every nonlinear contact relation on the same coefficients. Seek a
uniform all-fibre nonvanishing certificate, not merely a nonzero family
cokernel. Such a certificate for every complete corner would exclude the
prepared counterexample in docs/jc2-assembly.md, bypassing separate H9/H10.

## Startup evidence

Read AGENTS.md, PLAN.md, docs/target.md, docs/jc2-assembly.md on base main.
Read the translated H6 bridge r7-jc2-bridge-constant-polar-endpoint-20260915.md.
R10-05 read: 01-global-objects-and-exact-sequence.md. Its fibrewise quotient
and exactness warning are inputs to reconstruct, not promoted premises.
R10-04 read: 01-exact-raw-module-and-orbit-filtrations.md and
02-saturated-rees-and-all-strata-incidence.md, including raw marks,
saturation, nonreduced and specialization controls.
R10-01 read: 002-defect-source-row-obstruction.md, especially the complete
source/defect row cokernel, to avoid repeating a support-only exclusion.
R10-07 and R10-08 initially existed but had zero commits beyond base main.
R10-09 returned 404 at startup; it will be checked again before handoff.
Latest H6/U1/H9 assembly boundaries were read; no radial termination theorem
or unreviewed UniversalCollapse claim is assumed.

## First gap and repair

A finite bounded monomial space is NOT a C[P]-module: multiplication by
nonconstant P leaves the bound. Its C[P]-span changes the permitted support.
Work first over the actual coefficient-parameter ring A, with a finite
A-free monomial envelope and explicit mark rows. Use the infinite ambient
A[P]-complex only in a separate localization comparison. Distinguish
literal A-linear enlargement from generic-fibre K=C(P) enlargement.

A second potential gap is affine: [beta_kappa] need not be kappa times a
single class when nonzero face marks have already been fixed. This requires
an explicit zero-source marked lift. Do not assume such a lift exists.

## Falsifiers

- A bounded space asserted to be C[P]-stable.
- A generic-fibre primitive incorrectly reported as a polynomial primitive.
- Source nonzero over a parameter ring but zero on a legal field fibre.
- A raw mark lost in endpoint elimination, Taylor coordinates or a chart change.
- A source-affine class asserted proportional to kappa without its constant term.
- A local/cohomology or Rees class transported without a full chain map.
- A counterexample to a framework misreported as a Keller counterexample.

## Exact predictions before computation

P1: raw plane-to-translated-chart binomial matrices are mutually inverse;
Jacobian rows conjugate with multiplier -h*t^(rho-h-1), for all retained rows.
P2: source 1 for P=x^2*y is nonzero in B/J(P,B), but P kills its class:
J(P,xy)=P and J(P,xy/P)=1. This measures precisely a polynomial-descent loss.
P3: the source-affine decomposition needs a constant mark class; an arbitrary
nonzero affine marking has no automatic homogeneous zero-source completion.
P4: the coker [a] control and the nilpotent eps*g=kappa control must reject
family-nonzero => every-fibre-nonzero and unit-valued global dual shortcuts.
P5: corrected H5 must recover the -kappa/9 source discrepancy; the bottom
moment must reproduce its exact affine term; B16 must retain the corrected
integrated constant and both source m0 sectors. Numerical sampling is not proof.
P6: saturation of the image at Rees variables must agree with the literal
raw class on each coefficient fibre; saturation need not commute with fibres.

## Execution and evidence boundary

Prove algebraic statements explicitly and commit each construction/falsifier.
Run local exact algebra only on connector-read text or newly written code;
all GitHub reads and writes use the connector. No shell GitHub networking.
No claim of full repository gate execution unless actually performed.
Registration/review is left to the controller; no sibling/main/max writes.
After a failed mechanism: PIVOT or INVENT NEW PATH, never reassert the same
failed inference. Universal nonvanishing is a theorem obligation, not a
consequence of giving the complex a cohomological name.
