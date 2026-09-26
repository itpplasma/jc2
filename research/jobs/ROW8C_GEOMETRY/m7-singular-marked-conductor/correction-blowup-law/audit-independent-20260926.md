# Independent audit: two-generator blowup law

**Disposition: conditional law verified; actual m=7 specialization unavailable.** I checked the normalization-sequence identity, the generatorwise total transform and residual exceptional powers, and the normalized branch lengths. Under the stated finiteness and same-cluster hypotheses, the plus sign in (4) is correct. This audit supplies no actual-source blowup data.

## Length identity and sign

For a one-dimensional reduced local ring (A) with finite normalization ̄A and (C=̄A/A), multiplication by (J) gives the exact sequence
\[
0\longrightarrow (J\bar A\cap A)/J\longrightarrow A/J
\longrightarrow\bar A/J\bar A\longrightarrow C/JC\longrightarrow0.
\]
The last map is the quotient map: its cokernel is
\(\bar A/(A+J\bar A)=C/JC\). Thus, when the displayed modules have finite length,
\[
\kappa_A(J)=\ell((J\bar A\cap A)/J)-\ell(C/JC)
=\ell(A/J)-\ell(\bar A/J\bar A).
\]
In particular the conductor term enters with a minus sign in the correction definition. Applying this identity at both stages gives
\[
\kappa_{A'}(J')-\kappa_A(J)
=\ell(A'/J')-\ell(A/J)
 +\ell(\bar A/J\bar A)-\ell(\bar A/J'\bar A).
\]

## Total transform and normalized exceptional contribution

On a blowup chart, if (h_i\circ\sigma=u^{a_i}h_i^s), then
\[
(h_0\circ\sigma,h_1\circ\sigma)
=u^e\bigl(u^{a_0-e}h_0^s,u^{a_1-e}h_1^s\bigr),
\qquad e=\min(a_0,a_1).
\]
Both residual powers are necessary; dropping either can change (J'\bar A). Restricting this equality to the normalization gives (J\bar A=(E|_{\bar A})^eJ'\bar A). On each normalized branch (b), the local ring is a DVR and (E|_b) has order (v_b(E)). Since (J'\bar A) is an ideal in that DVR, multiplication by its generator does not change the length of the quotient between it and its (e v_b(E))-fold exceptional multiple. Summing over the same branches therefore yields
\[
\ell(\bar A/J\bar A)-\ell(\bar A/J'\bar A)
=e\sum_b v_b(E).
\]
Substitution gives the claimed **plus** sign in (4). Residual exceptional vanishing of the strict transforms remains inside (J'\bar A); it is not an extra term to add to this difference.

## Hypotheses and scope

The formulas require finite colength of (J\subset A) and (J'\subset A'\), finite normalization locally, and lengths/sums taken over matching finite clusters above the center. Finite colength on a reduced curve is equivalent to the ideal being nonzero on every local irreducible component. For a strict transform birational to the original curve, removing a common exceptional factor does not make a nonzero function on a branch identically zero; hence the original finite-colength condition supplies this condition for the weak transform, provided the transform and cluster are defined as stated. If a generator vanishes identically on a component, its individual ambient order is not the relevant guarantee; the ideal-level nonvanishing condition is what matters. For a semilocal (A'), lengths mean the sum over its local factors.

The exceptional summand is nonnegative because (e\ge0) and (v_b(E)\ge0). This does not fix the sign of the whole change: \(\ell(A'/J')-\ell(A/J)\), equivalently the two stagewise contraction and conductor changes, is unknown. A different common factor or transform convention requires using its actual normalized length difference in place of (e\sum_bv_b(E)).

The dispatched m=7 packet gives no original-source blowup chart at a singular marked point, no actual (a_i), strict transforms, branch-by-branch (v_b(E)), or stagewise conductor and contraction lengths. Therefore this verifies a conditional identity only. It establishes no invariance, fixed sign, global (T_{iB}) assertion, or m=7 value. Those require the source chart and complete branch/conductor computation described in the capsule result.
