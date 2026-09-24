# Independent review: logarithmic residues

**Verdict: PASS, scoped branch-divisor identity and target-pullback no-go.** The displayed identity, residue signs, finite-root and infinity contributions, per-prime degree cancellation, and subsequent ε-weighted cancellation are correct under the stated finite-map hypotheses. The result does not produce a source bound or exclude either carrier. No parent promotion follows.

## Freeze and source audit

- Frozen base: `3b455ae1cb7dda56aad4e6fce8a3cca7a5420094`.
- Candidate SHA-256, candidate patch SHA-256, and `source-pins.json` SHA-256 all match `freeze.json`.
- All 21 individual input digests in `source-pins.json` match the files read from the frozen base commit. This includes the relevant m=7/m=9 source ledgers and their reviews, plus the earlier relative-Picard and finite-flat-basechange results.
- Caveat: I could not reproduce `input_pin_set_sha256` (`d172f95c…9427e6`) from the `inputs` object using standard sorted JSON encodings, the manifest bytes, or simple path/digest line encodings. The manifest digest itself and every listed file digest do match. This is an aggregate-freeze convention/provenance issue, not a mathematical defect; if that field is required to authenticate the pin set independently, record its canonicalization rule.

## Mathematical audit

For each actual prime (B), composition gives
\[
\operatorname{div}(h_{i,B})=D_{i,B}-d_i\Xi_B,
\]
so the ratio has divisor (D_{1,B}-D_{0,B}-(d_1-d_0)\Xi_B). In a local parameter, (d\log t^n=n\,dt/t), hence its residue is the signed order difference, including both terms at shared roots. At finite (b\mapsto\alpha) this is (e_b(m_1(\alpha)1_{Z_1}-m_0(\alpha)1_{Z_0})); at infinity it is (-(d_1-d_0)e_b). No other points support residues.

The finite sums are (\delta_Bd_1-\delta_Bd_0), since each fiber has total ramification index (\delta_B) and each target zero divisor has degree (d_i). The infinity sum is (-(d_1-d_0)\delta_B). Thus cancellation holds for each actual (B), with its complete infinity fiber and any genus. Multiplying the already-zero sum by its actual (\epsilon_B) and summing over all distinct actual primes remains zero; equivalently, with (\mu=\sum_B\epsilon_B\delta_B), the grouped expression is (\mu d_1-\mu d_0-\mu(d_1-d_0)=0). This uses no identification of (B_0,B_1) and gives no bound on (\mu).

For a target meromorphic weight (\psi), residues of the pulled-back one-form are (e_b\operatorname{Res}_\alpha(\psi\eta_\Gamma)), including poles of the product at target roots or infinity. Summing over a full fiber multiplies each target residue by \(\delta_B\); such moments are target data. For a non-pullback (f_B), the residue theorem still holds for (f_B\eta_B), but it depends on the complete local principal parts of that product at every point, including infinity. The adapters cited in the result do not specify those parts. The distinction and the stated first gap are therefore sound.

## Controls and scope

The m=9 degree-three example is correctly described as a target-curve map/profile only. With (d_0=d_1=4), the selected simple root in each output contributes (3) to the signed finite sum, the remaining (Z_0) roots contribute (3+6), and the remaining (Z_1) roots contribute (9); totals are (-12,+12), with zero infinity residue. The pinned all-root ledger explicitly checks its full RH and contact equations. It is not an actual Keller source or an actual-prime realization, so it only defeats target-only moment obstructions.

The m=7 control ((p,q)=(z^2,z^3+z)) also has the stated scope: at (p-x_*=0), both cubics equal (-1/9\ne0). Thus those line-scheme points are not forced into either cubic zero divisor by the target equations. The pinned source-incidence result labels it a target-only control, not an actual Keller source or a counterexample to a source-qualified assertion.

The complete divisor split (D_{i,B}=3I_{i,B}+T_{i,B}) retains the named coefficient-three component and all other full coefficients. The result does not infer genus zero for retained primes, does not use a missing-prime-only RH statement, and keeps the m=9 polar orders and m=7 shared-root signed excess. Its nonclaims correctly leave actual incidence, complete (T)-bounds, and the first nonzero transverse Wronskian coefficient unresolved.

**First mathematical defect:** none found within the declared scope. **Scope limit:** this proves only the logarithmic branch-divisor identity and the reduction of target-pullback residue moments to existing degree/principal-divisor ledgers.
