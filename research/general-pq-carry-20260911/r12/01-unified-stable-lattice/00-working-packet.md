# R12-01 frozen working packet

Date: 2026-09-16. Worker: GPT-6 Astra Pro.
Branch: worker/r12-01-unified-stable-lattice-20260916.
Startup main and exact parent: 4e547206fa4cb54efb3dbe521851959da1bd8575.
The requested ancestry condition holds by equality. This worker never writes main.

## TERMINAL CLAIM

For every actual full marked corner/contact record, prove H9 positive-contact full-source incidence empty after inverting kappa, and prove H10 complete literal marked U1 source nonmembership on every admissible fibre. Prefer one integral stable-lattice/different/source theorem implying both. Unrestricted JC2, including the four inverse identities, is the terminal consequence, not an assumed input.

## RINGS THAT WILL NOT BE IDENTIFIED

* R: the literal coefficient-parameter Q/C-algebra, with only prescribed units inverted; it can contain nilpotents.
* B_R=R[x,y]: original-plane polynomial ring. Its finite monomial spaces are R-modules, not C[P]-modules.
* The marked U1 coefficient presentation and its full coefficient/endpoint/source map: an R-linear finite matrix together with its unchanged nonlinear incidence equations and exact chart maps.
* Only in a separately identified characteristic-zero field fibre: K=C(P), A=K[Q], L=C(x,y), and N the finite normalization of A in L. No assertion that normalization commutes with nonreduced base change will be made.
* L_r=sum_{j=0}^r A delta^j(N), delta=J(P,-)/kappa: a derivative-generated module in L, not automatically an algebra and not automatically finite as r tends to infinity.

## ESTABLISHED INPUTS / READING

AGENTS.md, PLAN.md, docs/proof-graph.yaml and docs/r11-integration-20260916.md were read in full at the pinned main. The required R10/R11 directories are being read at that same SHA. Source-class reconstruction and local-place claims retain their recorded review status; a later audit will identify the precise files actually read and all reused statements.

The R10 source calibration has ideal (lambda^2). The affine marked source is c0+kappa*c1, not automatically kappa times a class in the unchanged cokernel. The complete nonlinear incidence, kernel constants, collision/rank-drop strata, original descent and every Jacobian row must remain.

The only admissible unconditional place formula is

    D_s=bW-aE,
    epsilon_s=ord_s(F_delta)-[a(mE-1)-bmW],
    j_s=-bZ/E+(m-1/E)D_s-epsilon_s.

The shorter formula requires epsilon_s=(m-1/E)D_s. The separate equalities D_s=epsilon_s=0 are sufficient, not asserted necessary.

## FIRST GAP AND ATTACK

Finite normalization and a polynomial Keller frame do not by themselves prove that an actual finite full-rank lattice is stable. Attack the gap quantitatively: calculate the precise growth of L_r/N at each finite place, then seek a sublinear-growth bound from the complete original marked source equations. In parallel, prove an integral differential-Fitting-ideal criterion which never passes the coefficient ring R to a fraction field.

The intended stronger intermediate theorem is that finite ramification forces exactly linear derivative-lattice growth; sublinear growth would therefore suffice, even without an a priori stable finite lattice. This is a proposed theorem to prove and falsify, not a completed result in this packet.

## FALSIFIERS / PREDICTIONS BEFORE EXECUTION

P1. In the literal model A=R[t], N=R[s], t=s^e (e>=2), inside N[t^-1], delta(s)=s/(e*t). Predict delta^r(s^a)=(a/e)(a/e-1)...(a/e-r+1)*s^a*t^-r for 1<=a<e. Hence a finite normalization need not have bounded derivative saturation.

P2. For that model predict L_r=A*1 direct-sum sum_{a=1}^{e-1} A*s^a*t^-r, and L_r/N has an explicit R-basis of r(e-1) elements. This will be tested over Q and Q[lambda]/(lambda^2), not merely at reduced points.

P3. Predict that the module saturation is not multiplicatively closed: for e=2, delta(s)^2=1/(4t) does not belong to any L_r. This tests the distinction between module lattice and integral algebra.

P4. Predict that ideals in R[p,q] stable under both ordinary coordinate derivatives are extended from R, by a finite Taylor coefficient-extraction identity. Check a matrix-presentation/Fitting-ideal version including nilpotent coefficients and rank-drop controls.

P5. Replay the exact double-point source calculation rho_4=-lambda^2/3 and the complete dual-number source/defect identities; do not replace its ideal by (lambda).

P6. Replay the Astra cancellation family and the corrected j_s formula; do not infer dominance from a finite value of F. Test genuine polynomial automorphisms as positive controls for every purported universal obstruction.

## FORBIDDEN INFERENCES

No unproved finite-generation step; no replacement of bounded marked coefficients by C(P)-spans; no reduction of schemes; no unconditional normalization base change; no kernel base change from a field calculation; no same-place claim after switching roots; no vanishing proof by a finite prefix; no conversion of an auxiliary counterexample into a counterexample to the full Keller incidence.

## CHECK / DELIVERY POLICY

Continue after falsifying an auxiliary route. Supply written proofs, an exact executable checker with separately derived oracles, provenance, an explicit H9/H10 implication map and a lane-local STATUS.md. PROVED there will mean a supplied author proof at its exact scope, not repository-level PROVED HERE. H9/H10 remain OPEN unless the universal bound/nonvanishing premise is actually proved. No repository gate or independent review is claimed before it runs.
