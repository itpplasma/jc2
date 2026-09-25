# Independent Luna Low audit: shortlist 04 cross-factor ramification

25 September 2026. **VERDICT: PASS WITH SCOPE.** The same-source cofactor identity, its divisor signs, and the retained-prime m=9 Riemann–Hurwitz split are correct under the stated adapter hypotheses. The frozen result establishes that this identity and the cited controls supply no additional bound for the retained-prime equation. This is a scoped no-go for the proposed use of this identity with those controls, not a refutation of other cofactor methods or a proof that no global estimate exists.

## Freeze and source verification

The frozen base commit `52d985dbccd3bfedf415b08da0ffc47306dfb8f0` exists. I independently hashed every listed input (including the four B0 files read from pinned commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`); all component digests match. Reconstructing the specified compact sorted-key JSON bundle gives SHA-256 `334271746d5b85959ac98bb7ad6c71f6a47d614ffa5e6231647fad2c6a8fa27b`, matching the freeze. The author result digest is `b116bdd143f7a9c30ff89e717ab79a33e1a2fa980cce18e221186f6ebdf5090d`, also matching.

The canonical identity result and independent review agree on the adapter, residue convention, and scope. B0/42–43 prove the analogous common-source cross-factor identity and explicitly leave its sign open. B0/49–50 verify arbitrary finite-jet controls with positive defects, but those examples fail the global Keller identity; they preclude a one-factor finite-jet shortcut, not a theorem using global Keller data. The frozen m=9 nonlinear-RH review forces seven retained index-three branches, while the corrected pencil ledger leaves retained genera and remaining ramification open.

## Identity and pointwise sign audit

On the actual retained source component, assume `G(P,Q)=f_B K_B` with generic multiplicity one and use the intrinsic patchwise residue differential `eta_B`. The chain rule gives

`J(P,G(P,Q)) = G_Q(P,Q) = 2Q`.

Restricting the derivative of the factorization to `f_B=0` gives `K_B J(P,f_B)=2Q`. The residue convention yields `d_B P=J(P,f_B) eta_B`; since `P=z^2`, `Q=z^3+z`, and `dP=2z dz`, cancellation of the nonzero function `2z` in the function field gives exactly

`K_B dz=(z^2+1) eta_B`.

For the finite map `q_B`, `div(dz)=R_q-2 Xi_B`, and `div(z^2+1)=E_++E_--2 Xi_B`, where `E_±=q_B^*[±i]` and `Xi_B=q_B^*[infinity]`. Taking divisors with the displayed identity gives

`div(eta_B)-div(K_B)=R_q-E_+-E_-`.

Thus the coefficient is `e_b-1` at every point outside the node fibers, including every point over infinity, and `-1` at each point over either node value. At each of the `k_B` forced marked points, which are finite and outside the node fibers with index three, the coefficient is `+2`.

Consequently, when `R_other` omits the marked points and the node fibers, its complete sum includes every other finite unmarked point and every point over infinity:

`R_other(B)=sum_{b notin M_B union q_B^{-1}({i,-i})}(e_b-1)`.

The node fibers contribute `(delta_B-r_+)+(delta_B-r_-)`, since their ramification indices sum to `delta_B` and each has `r_±` support points. Adding the marked contribution `2k_B` and `R_other` to total ramification `2g_B-2+2delta_B` and cancelling `2delta_B` proves

`2g_B-2 = 2k_B + R_other(B) - r_+ - r_-`.

No point over infinity or positive marked defect is discarded. This is an exact RH partition, not an estimate.

## Disposition, first gap, and scope

The identity determines the signed difference pointwise, but the frozen evidence gives no independent source-level bound on the nonnegative sum `R_other`. Taking total degrees gives only `deg(div eta_B)-deg(div K_B)=2g_B-2`, the same RH content. The proposed sign condition `ord(eta_B)-ord(K_B) <= 0` away from the node fibers is already false at every forced marked point, where the difference is `+2`.

**First missing bridge:** a simultaneous estimate for the full signed divisor of `K_B` relative to `eta_B` on the same actual retained normalization, controlling all complementary-factor contacts and all added points over infinity while retaining the marked `+2` terms and the same `(g_B,delta_B)`. The finite-jet B0 controls show why local one-factor jets cannot furnish this bridge; they do not establish that a global source estimate is impossible.

The result therefore genuinely closes only the proposed route “identity plus the currently named controls implies a sharper retained m=9 RH/genus/branch bound”: it reduces that route exactly to `R_other` and supplies no control of it. It is not a no-go for a newly proved simultaneous global cofactor estimate, other cofactor approaches, retained-prime exclusion by another argument, or JC2. The seven-root incidence facts constrain the actual source inventory but do not close this divisor gap.

**Scope:** actual retained `B` in the original-plane adapter, with the stated multiplicity-one factor and finite map to the normalization parameter line. No source realization beyond the conditional actual Keller hypotheses is asserted. No retained-prime genus or degree bound, m=9 exclusion, or JC2 conclusion follows.
