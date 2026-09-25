# Independent review: scalar atypical boundary continuation

## Frozen input check

Read the live capsule with `python3 scripts/proof_context.py job ROW8C_GEOMETRY/geometry-scope/scalar-atypical-boundary`. The capsule is runnable and narrowed; its stated task is to classify the still-open source ends over target infinity and their finite scalar values.

The reviewed freeze records base commit `97207f9a8d9fd029b9d1f5f1b70e841fe49a3aba`, patch SHA-256 `2e11f679667a9d02ff35100d4dcef03656b3f591340c3be95d7bf44192a30ac3`, and result SHA-256 `feeadcdc80da4c5a199d98c2f7089dc514ede32cdff097cf8592fb2d4c74ead9`. The base commit resolves, and the computed hashes of both `candidate.patch` and `result.md` match the freeze. The patch adds only the frozen result file.

## Mathematical audit

The target-infinity pole cancellation is valid under the stated hypothesis that both (s) and (V) have poles and (H) has finite valuation along (E). Since ν(s+\rho)=ν(s)<0, the two potentially negative orders are (2\nu(V)) and (3\nu(s)); finiteness forces equality and cancellation of their leading coefficients. The integral solutions are ν(s)=-2r and ν(V)=-3r for (r\ge1), and the displayed relation (b^2=\lambda^2a^3) follows. This is correctly presented as necessary, and it does not classify ends where one of (s,V) is finite.

The exact Jacobian identity is correct with the displayed orientation: the affine linear change ((P,Q)\mapsto(s,V)) has determinant one, (J(s,V)=1), and (H_V=2V), hence (ds\wedge dH=2V\,dx\wedge dy). The order (k) is appropriately retained as the order of the source volume form along this chosen divisor/compactification; no unsupported value for it is imported.

For a horizontal restriction (H|_E=h(z)) with (h'\not\equiv0), the leading term on the left is (-2r a h' t^{-2r-1}dt\wedge dz). The right side has order (k-3r) and leading coefficient (2bu(0,z)), nonzero generically. Thus (k=r-1) and (-2r a h'=2bu(0,z)) follow. The note correctly leaves (h), its critical values, and special strata uncontrolled.

There is a gap in the constant-stratum next-transverse comparison as written. If (H-c=t^m\phi(z)+O(t^{m+1})), then the coefficient of (t^{m-2r-1}dt\wedge dz) in (ds\wedge dH) is
\[
 -(2r a\phi' + m a'\phi),
\]
not just (-2r a\phi'): the (a't^{-2r}dz\) term in (ds) wedges with (m\phi t^{m-1}dt) at the same order. The assumption φ'\not\equiv0 does not rule out cancellation of this combined coefficient. If it is nonzero generically, comparison does give (m=k-r+1). If it vanishes identically, a later coefficient of the full expansions must be compared, and the stated formula does not follow from the given hypotheses. The exact identity still supplies a test, but this particular order conclusion needs a noncancellation hypothesis or a formulation using the first nonzero coefficient of (ds\wedge dH).

## Scope and conclusion

The scope/nonclaims are sound: this is the same hypothetical Keller source and fixed scalar map; the prior marked-prime and no-finite-contact assumptions remain conditional; the result does not claim all target-infinity ends have both poles; it does not infer (S_H\subseteq\{0,\kappa\}), an exclusion, or existence/nonexistence of the source. The stated missing data—valuations, coefficients, and all point/crossing strata—are indeed needed for the complete boundary check.

**Review outcome: narrowing with one correction required.** The divisorial cancellation and horizontal comparison are valid. The constant-stratum formula (m=k-r+1) is not proved unless the combined leading wedge coefficient above is nonzero; absent that condition, compare the first nonzero coefficient after expanding both (s) and (H-c). This correction does not affect the main nonclaim that the scalar boundary classification remains open.
