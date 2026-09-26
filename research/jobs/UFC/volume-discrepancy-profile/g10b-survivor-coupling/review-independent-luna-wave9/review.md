# Independent Luna review: G10b survivor coupling

**Verdict: PASS WITH SCOPE.** The arithmetic narrowing and the appended linear-gradient-coordinate analysis are valid under the frozen G10b and source-volume hypotheses. They do not construct or exclude an actual equal-pole strict-triangle Keller source, and they do not prove UFC_SIGN or JC2.

## Frozen packet

I reviewed `research/jobs/UFC/volume-discrepancy-profile/g10b-survivor-coupling/result.md` at SHA256 `8c3b49c109720adb768f3c34b899912c28cfcc550e78f0eeb6226068d42bf576` and its exact candidate patch at SHA256 `b3cedd92829ec1bc7634191de454e6416e60aef26996fab7a4b36fcbdd4ee863`. Both match the packet freeze. The review checkout was `/private/tmp/jc2-wave9-luna-lead6-20260926`, branch `codex/wave9-luna-lead6-20260926`, HEAD `0d2b127a937d061703394fc972a0384e0a5c543a`; it was clean before review files were written.

I independently checked the prior G10b result and review, the source-volume continuation, the G10 gradient identity and polar-floor review, and the independently reviewed unequal-pole endpoint. Their byte hashes are recorded in `freeze.json` and match the available source files.

## Reconstruction

For a target-polar divisor with (P|_E) finite and nonconstant and (Q) of pole order (q), the leading term of (dP\wedge dQ) has order (-q-1). In the original (x)-chart, (u=1/x), (v=y/x), and (dx\wedge dy=-u^{-3}du\wedge dv). The center is a closed point ((u,v)=(0,c)); otherwise a nonconstant polynomial (P) would have a pole at the generic point of the line at infinity. With (v_E(u)=M), (\rho=v_E(v-c)>0), and log discrepancy (A_E), comparison of volume-form orders yields (q=3M-A_E). The smooth-point discrepancy inequality gives (A_E\ge M+\rho).

Writing (delta=q-M>0), these identities give (A_E=2M-delta), hence (delta+\rho\le M). Positivity and integrality imply (M\ge2), (1\le\rho\le M-1), and (1\le\delta\le M-\rho). The reviewed G10 gradient identity identifies (delta=v_E((P_x,P_y))); its reviewed original-plane polar floor supplies the prior coordinate-pole restrictions used in the branch discussion.

When (\beta<M), (v_E(v)=M-\beta>0), so (c=0) and (\rho=M-\beta). The independently audited unequal-endpoint argument shows equality (A_E=M+\rho) would make this valuation monomial in ((u,v)), forcing every nonconstant source polynomial to have negative valuation. Since (P|_E) is finite and nonconstant, equality is impossible. Thus this branch has (delta+\rho\le M-1). The equality boundary can only remain on the equal-pole branch.

On the equal-pole branch, (U=x), (W=y-cx), and (F(U,W)=P(U,cU+W)) are related by a determinant-one affine source change. The chain rule gives (F_U=P_x+cP_y) and (F_W=P_y), so ((F_U,F_W)=(P_x,P_y)) as ideals. Also (W=x(v-c)), hence (v_E(W)=-(M-\rho)). The Jacobian of the transformed pair ((F,Q(U,cU+W))) remains the same nonzero constant. Therefore the coordinate change restates the existing common derivative order (delta); it gives no new equation or bound. In the example ((M,\rho,\delta)=(3,1,1)), the values (q=4), (A_E=5), and discrepancy excess (A_E-M-\rho=1) are arithmetically consistent.

The equal-pole chart coefficient criterion also follows from the same order comparison: the initial coefficient of (du\wedge d(v-c)) at order (M+\rho-1) is nonzero exactly when (A_E=M+\rho). Since (A_E=2M-\delta), this is equivalent to (\delta+\rho=M). In the strict triangle the coefficient must vanish. This is a cancellation condition on the valuation, not a source realization.

## Verdict details

**Reviewed scope:** The entire frozen result, with emphasis on its displayed compatibility region, strict unequal-pole endpoint, equal-pole coefficient statement as reported from the earlier result, and appended affine-gradient-coordinate claim.

**First bad bridge:** None in the claimed scope. The inequalities are necessary compatibility conditions, not a construction. The appended change of coordinates is an identity of ideals and does not claim more.

**Conditional suffix that survives:** The equal-pole residual profiles satisfying (1\le\delta,\rho) and (delta+\rho\le M) remain a conditional numerical range, subject to all G10b survivor hypotheses. The linear-coordinate observation preserves the common infinitely-near derivative order and the original gap.

**Unnecessary dependencies:** The appended affine-coordinate observation needs only the frozen source-volume relation, the G10 gradient-ideal identity, and the invertible affine chain rule. It does not strengthen the Le–Weber or Bézout restrictions.

**Non-claims:** No source-valid valuation realizing a listed profile is constructed; no actual Keller pair is excluded in the equal-pole strict triangle; the formal differential-germ control is not a polynomial source; no UFC_SIGN, UFC_CONSUMPTION, or JC2 conclusion follows.

**Reopening condition:** Reopen the equal-pole route with a source theorem that bounds the common infinitely-near derivative order using polynomial degree or the distinct strong dicritical, or an actual polynomial Keller source realizing the full frozen G10b survivor data. A proof for ((3,1,1)) alone would not exclude all larger profiles.
