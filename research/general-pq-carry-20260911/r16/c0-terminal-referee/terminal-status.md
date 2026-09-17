# R16-C0 hostile terminal referee

17 September 2026. Checkpoint 18: R21 provenance, prior-art collision, and bounded-search audit.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous controller checkpoint: `3cc3c5d1d1094a892306033abe48f012cf65eba9`.

## Terminal contract

PROOF still requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, polynomial `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE still requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian and independently verified noninvertibility. No audited delta below meets either contract.

Every result below receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

Fresh authorized GitHub reads immediately before publication gave `main=122cffd3b4d6e1a4fdcd0682ddb644d207e5ca23` and no live `worker/*` refs. Checkpoint 17 had already been merged to main. The assigned controller ref was absent, so it was recreated non-forcibly from current main before this checkpoint; no main or sibling ref was written.

All ten explicitly requested R16/R15/one-shot producer refs remain absent live. Their integrated mathematical pins and the supporting R15-P1/P2/X1, R14-X2 and HC2 inputs are unchanged from checkpoint 17 and are DUPLICATE for this delta.

## Faber/high-channel reconciliation

**DUPLICATE — current main `122cffd3b4d6e1a4fdcd0682ddb644d207e5ca23`.** The new `research/r21-faber-tension/01-resolution.md` rederives the same substantive result independently passed at checkpoint 17: for monic `F` of y-degree `d`, Faber polynomials satisfy `deg_y J(F,Theta_m)<=d-2`; a Keller mate has scalar Faber coefficients; and therefore every canonical D-adic digit of `J(F,G)` at index `>=r` vanishes automatically. The file also repairs the same extraneous-`E_i` product-rule bug already identified by checkpoint 17. This is useful mainline reconciliation, but not a new mathematical theorem relative to the last referee checkpoint.

The strategic consequence remains exact: further high-channel/carry calculations cannot kill selected Faber scalars. Any algebraic closure must use the low canonical digits `C_0,...,C_(r-1)` together with literal native/RNS support or a different global mechanism.

## Slope-one theorem is prior art

**INDEPENDENT-PASS — provenance correction.** `research/r21-ggv-lowerside/01-collision-verdict.md` identifies Guccione--Guccione--Valqui, arXiv:1605.09430, Corollary 1.6, as a minimality-free theorem stating that a component of a Jacobian pair has no Newton-polygon edge of slope one. I independently checked the primary arXiv text: Corollary 1.6 states exactly this, and Theorem 1.5 proves it through an exact-differential/Laurent coefficient argument. Thus checkpoint 13's bare `A=B` slope-one exclusion is mathematically correct but is a recovery of prior art, not a new theorem of this repository.

This provenance correction does not weaken checkpoint 13's source-automorphism Liouville-residue covariance or its arbitrary-slope coefficient formula; those are separate statements and are not supplied by GGV Corollary 1.6.

## A second repeated-face gap

**INDEPENDENT-PASS — current main commit `ecef0d76112f49bdac91d33fe07ee03477e4aa19`.** The conditional dicritical theorem reviewed at checkpoint 17 chooses a nonzero root `alpha` of the shared-face factor `C`. If `C=c X^h`, there is no nonzero root, so that branch construction produces no source branch, finite target limit or forbidden graph at all. Hence the repeated-face geometric frontier has at least two genuinely separate gaps: split repeated clusters and the zero-root/pure-monomial face. The earlier wording that split clusters were the only geometric gap was too strong.

This is a scope correction, not an exclusion theorem. In particular the monomial short-edge theorem makes the zero-root region structurally relevant rather than ignorable.

## Reverse nonproper-set reconstruction

**EXACT-COMPUTATION — current main `research/r21-reverse-af/`.** At the single shape `(deg P,deg Q)=(72,108)`, corner `H=x^35 y`, simplest `M=1` Chau normal form, the packet exactly checks one pure pair, one top-slice family, five representative support-breaking monomials and two combinations. The top-slice confinement has the elementary consequence `y^2|P`, `y^3|Q`, hence `J(P,Q)=0` on `y=0`; the tested support-breaking perturbations destroy the desired leading resultant shape.

No arbitrary `(a,b)` split, combined perturbation family, different Chau parameter `M`, or different admissible degree shape is exhausted. This is bounded negative search evidence only and does not exclude `(72,108)` or any RNS class universally.

## Low-digit computation artifact is not reviewable evidence

**INVALID — current main `research/r21-low-digits/verification.json`.** The published verification artifact reports `status=FAIL`, with the sole failed check named `r=1: P=D exactly, R=P-D^1=0 identically`. In the current checked-in script that test constructs `A=[0,1]`, `P=sum A_i D^i=D`, and tests exactly `P-D==0`, which is an algebraic identity. Thus the JSON cannot be accepted as evidence generated from the current script state. No low-digit theorem is promoted from this packet in this checkpoint. It is also absent from the frozen gate entries inspected here.

The low-digit route itself remains OPEN; the artifact mismatch is provenance/evidence failure, not a mathematical refutation of the proposed low-digit formulas.

## Requested terminal compositions

U3 coverage + U4 divisibility + strict termination remains OPEN: no universal RNS exclusion, JD or terminating legal move follows. G1 + P1 remains OPEN: no universal finite-end unramifiedness theorem has appeared. D1 zero different remains OPEN. P3 + P2 remains OPEN with the selected finite-image and `c_E>=2` guards unchanged. HC3 + U4 remains OPEN in the composite/two-root regimes, with JD as intended output rather than premise. X3 + X2 remains OPEN because no actual bracket-one pair exists.

The direct frontier is therefore not a high-channel computation. It is now concentrated in low canonical digits/native support, split-cluster geometry, the pure-monomial zero-root face, the coupled unequal-slope Liouville relation, or an exact polynomial survivor/counterexample.

## Execution boundary

Fresh GitHub refs and exact files were read from current main. The GGV prior-art claim was independently checked against the primary arXiv text. The Faber result was compared line-by-line in substance against checkpoint 17's already independent proof and is classified DUPLICATE rather than promoted twice. The zero-root scope failure was reconstructed directly from the stated nonzero-root hypothesis. The reverse-A_f packet was inspected at its exact bounded scope. The low-digit script/artifact contradiction was checked directly from the current code. Producer suites, repository-wide gate, Lean build and formal proof were not rerun.

OPEN