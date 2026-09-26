# Independent review: complete finite-sheet contact budget

**VERDICT: PASS WITH SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`).

## Frozen packet

The candidate `result.md` SHA-256 is `716060d2300b1ec2e8556ee5c3a6facd7949fd8a8d67b6ec6df02a9e64bd093c`, matching `freeze.json`. All seven declared input files match their listed SHA-256 digests. The result and three m9-prime-admission files are add-only relative to the stated frozen base `1ff40d382b9ffa295d94fac0f0531bd9b5b7d024`; the tracked queue/source-pin files predate that base and are also supplied by exact digest. I audited the frozen contents, not the newer checkout HEAD.

## Identity reconstruction

For a fixed actual prime (Bmid\Gamma_3), the reviewed restriction identity gives
\[
 S_{i,B,b}=e_bm_i(\alpha),\qquad b\mapsto\alpha\in Z_i.
\]
For the completed residue map (\bar q_B:\widetilde B\to\widetilde\Gamma_3\), every finite fiber has total ramification index \(\sum_{b\mapsto\alpha}e_b=\delta_B\). The m9 frame has \(\deg\varphi_i=4\), counting the double root of \(\varphi_0\) twice, so
\[
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}
 =\delta_B\sum_{\alpha\in Z_i}m_i(\alpha)=4\delta_B.
\]
This does not assume simple roots or discard any points. Summing with the actual transverse DVR indices \(\epsilon_B\) over every prime over \(\Gamma_3\) yields (1) and the complete DVR degree formula (\mu=\sum_B\epsilon_B\delta_B\). The residue ramification (e_b), generic transverse multiplicity \(\epsilon_B\), and residue degree \(\delta_B\) remain distinct throughout. The finite-root sum does not double-count a point at infinity: the (Z_i) are affine roots; ramification over target infinity is a separate RH part and the five projective intersections per sheet are expressly excluded from (1).

The divisor partition in (2) is exhaustive for the complete effective zero divisor: isolate (M_i) (coefficient three), then partition every other component meeting the selected fibers into retained-source components Ρ_i, other missing primes, and exceptional components. Each retains its actual coefficient and local intersection multiplicity. Exceptional components with total-transform coefficients are not silently absorbed or dropped. For missing (B), the frozen reviewed separation result applies to distinct actual missing primes over affine target points, so it kills the (M_i) and other-missing terms; it does not kill retained or exceptional contacts. Substitution gives exactly (4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}).

## Scope and first gap

No unsupported bridge occurs in (1)–(3), under the cited actual-source restrictions and missing-prime separation hypotheses. The identities are exact bookkeeping and give no independent bound on the right side, no bound on the weighted capacity, and no upper bound on \(\mu\). They do not realize the abstract degree-three slots as actual primes or exclude m9/JC2. No root-at-infinity or generic-DVR multiplicity correction is missing from the stated finite identity.

**FIRST BAD BRIDGE:** None in the claimed bookkeeping. Any inference of a bounded capacity, actual degree-three slot realization, or m9/JC2 exclusion would be a new unsupported bridge.

**CONDITIONAL SUFFIX THAT SURVIVES:** Every actual prime contributes its full (4\delta_B) finite-root contact for each (i); after missing-prime separation, a missing prime's four contacts per residue sheet come from retained and exceptional components. Retained-prime (M_i) contacts remain in (2).

**NON-CLAIMS:** No bounded right side or \(\mu\) ceiling; no actual degree-three slot realization; no m9 or JC2 exclusion.

**REOPENING CONDITION:** A source-valid uniform bound on the complete weighted contact capacity in (2), or a separate global source invariant bounding \(\mu\), with complete actual-prime and divisor data.
