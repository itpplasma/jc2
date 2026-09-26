# RNS adjunction defect versus UFC source volume

26 September 2026. **SCOPED NO-GO for a literal transfer from the reviewed UFC volume identity to the B0 global sign input.** This does not rule out a stronger same-source theorem coupling the two ledgers.

## Claim and scope

The exact UFC source-volume calculation supplies no identified map from the RNS clean-point defect
\[
\Delta_p=\operatorname{ord}_p(\eta_i)-\operatorname{ord}_p(H_i)
=e_p/\gcd(e_p,I_y)-1
\]
to the UFC gradient defect on a target-polar divisorial valuation
\[
\delta_E=q-M=\operatorname{ord}_E(P_x,P_y),
\]
where, for \(F=(P,Q)\), \(q=-v_E(Q)>0\), \(M=\max(-v_E(x),-v_E(y))\), and \(P|_E\) is finite-valued and nonconstant. Consequently the UFC identity does not currently furnish B0's missing joint-factor/global-boundary input.

## Evidence and comparison

The reviewed RNS packet gives, at generic-centred clean points, \(I_y=1\) and hence \(\Delta_p=e_p-1\); the complete RNS lower bound forces some positive finite ramification contribution. Its unresolved implication is a source-global exclusion or balance of those contributions across the full factor and boundary tree. The packet does not identify its point \(p\), branch ramification index \(e_p\), or local functions \(\eta_i,H_i\) with a UFC divisorial valuation \(E\), pole orders, or gradient ideal.

On the UFC side, the original-plane volume form and Keller identity give
\[
\operatorname{ord}_E(dx\wedge dy)=-q-1= -3M+A_E-1,
\qquad q=3M-A_E,
\]
with \(A_E\ge M+\rho\) for the closed centre coordinate of order \(\rho\). Thus \(q\le 2M-\rho\). This is an exact source-side bound; it leaves positive \(q-M\) possible when both source coordinates have poles in the listed profiles. The UFC report explicitly leaves the required stronger discrepancy/contact control open.

Both statements can live on a literal Keller source \(dP\wedge dQ=\kappa dx\wedge dy\), but common ambient source notation is not a map of the quantities. A conditional candidate bridge would have to assign each relevant RNS clean point a valuation \(E\) on the same complete source resolution, prove its centre and pole data meet the UFC hypotheses, and establish an identity relating \(e_p/\gcd(e_p,I_y)-1\) to \(q-M\) (or to the volume/discrepancy terms). No such assignment or identity appears in the reviewed inputs. Also, UFC's \(E\) is target-polar and source-boundary divisorial, while the RNS formula is stated on clean points of its normalized factor/contact setup; equality of those carriers cannot be presumed.

The other complete UFC source-volume statement available in the compact-part packet is the generic-fibre divisor identity
\[
\mathcal O_{C_i}\!\left(\sum_D k_D B_{iD}-\sum_E(q_E+1)B_{iE}\right)\simeq\omega_{C_i},
\]
induced by the same relative differential `dQ`; it records all retained and missing boundary coefficients on each geometric generic compact component. It is a canonical-divisor/class identity, not an identification of the RNS local pair `(eta_i,H_i)` with those boundary coefficients. The RNS `Delta` also has three explicit boundary-stratum values, including negative contribution at `z=0`; the UFC source-volume bounds constrain the valuation of `dx wedge dy` and leave positive gradient gaps in some profiles. No sign-preserving termwise map follows from either complete UFC identity.

## First gap; nonclaims; next falsifier

**First gap:** construction and proof of a same-source valuation/contact dictionary that preserves the actual missing primes and all RNS factors, followed by a checked equality or inequality linking the two defects. Without it, importing \(q\le2M-\rho\) only bounds a UFC quantity and says nothing about the sign or total balance of the RNS \(\Delta_p\).

This is a scoped transfer no-go, not a proof that the full Keller source imposes no further relation; it does not disprove the UFC bound, exclude positive RNS ramification, prove a global sign, close either consumer, or imply JC2.

**Next distinct falsifier:** exhibit one actual literal RNS source and one specified common-resolution prime/contact for which the proposed dictionary is defined, verify every UFC hypothesis and the preserved factor/missing-prime markings, then derive and independently check a relation between \(\Delta_p\) and the UFC volume terms that survives the known positive-ramification controls.

## Inputs

- RNS evidence: archived `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md`, read from canonical archive commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` via the controller-provided extraction (read-only). It gives the clean-point formula, complete finite lower bound, boundary-stratum signs, and locates the source-global unsupported implication.
- UFC source-volume result: `research/jobs/UFC/global-differentials/volume-poles/continuation-20260925/result.md`. It proves \(q=3M-A_E\), \(q\le2M-\rho\), and the scoped remaining profiles.
- UFC compact differential context: `research/jobs/UFC/relative-picard/compact-part/result.md`. The complete boundary divisor represents \(\omega_C\) via \(\operatorname{div}(dQ)\), but that class identity supplies no independent sign.
