# Independent review: m=9 local-rings incidence obstruction

24 September 2026. **VERDICT: PASS WITH SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`).

## Freeze and checkout

Starting checkout HEAD: `b03e61c1e7c0c01cf1b2679f3f4cf0e09af05cdb`.
The frozen base commit is `570518ba1380042ca20d526f0702443abc0bb823`.
The result is an untracked working-tree artifact relative to that base, so its
exact hashes, together with the declared candidate patch, are the review input.
The hashes checked at this checkout are:

- `result.md`: `c2f1a4345d216e363c011b9b2730212a64a54149f57c0a8a52d389321e746f82`
- `candidate.patch`: `d6550215817073989f3d0c2e69eb6159e12cf0ebb36684ed656611ccaedf406d`
- `freeze.json`: `bf6ff0f990e8b85d9c9b2ed7daa195677c1eaf68fa8d53ffee32e82e60df6545`
- 14-input manifest: `d9b320c092269a48b626eaeb1844cea2fa2312dedecb04a0370feec26085812f`
- supplemental multichart result: `5ca58161e61e19c202aecbb45cd9cec80c3d35fe31474d79a9e53c8d9d2387a2`
- supplemental multichart review: `eaa7eabd333ec6f9604b68c1203067eaab3d246dd41485db22bd2811896dae94`

All 14 manifest entries and both supplemental entries match their frozen
SHA-256 values. The candidate patch passes `git apply --check --reverse` at
the starting checkout.

## Verdict and central implication

**FIRST BAD BRIDGE: none, under the explicitly frozen actual-source hypotheses.**
The local divisor-restriction argument is valid for either marked crossing
once the marked (M_r) and (C_{B_r}) are actual components/valuations on
the same final smooth source model and meet at the asserted final-SNC point.

At that point (Phi_r=f_3\circ\pi\circ\sigma) is regular: (f_3\circ\pi)
is regular on the finite normalizer and its pullback by the source resolution
is regular. Its divisor is effective. The coefficient of the strict transform
(C_{B_r}) is exactly the generic valuation
\(\epsilon_{B_r}=\operatorname{ord}_{B_r}(\pi^*f_3)\), since strict transform
preserves that divisorial valuation. The (M_r) strict transform is not a
component of this divisor because it maps dominantly to the distinct
\(\Gamma_r\). Hence its restriction is nonzero, and restriction of the full
effective divisor gives
\[
\operatorname{ord}_{p_r}(\Phi_r|_{\widetilde M_r})
=\sum_D m_D I_{p_r}(\widetilde M_r,D)
\ge \epsilon_{B_r} I_{p_r}(\widetilde M_r,C_{B_r})
=\epsilon_{B_r}.
\]
All other retained, exceptional, and missing components have nonnegative
coefficients and contribute nonnegative local intersections; none is omitted
or canceled by a pole.

The opposite order is one. The selected root is simple, avoids the node of
\(\Gamma_3\), and the multichart calculation has nonzero linear coefficient
\(\mathsf D_r=3\lambda(\beta_1-\beta_0)/4\). Thus the normalized
\(\widetilde M_r\)-map is immersive at the point and is the local
normalization parameter there. Since \(\Gamma_r\) is smooth there and meets
\(\Gamma_3\) transversely, the pullback of the reduced equation \(f_3\) has
order exactly one. This yields
\[
1=\operatorname{ord}_{p_r}(\Phi_r|_{\widetilde M_r})
\ge \epsilon_{B_r}\ge4,
\]

The generic lower bound \(\epsilon_{B_r}\ge4\) is a separate, sound step under
the frozen full source blowup history and exact Jacobian hypotheses. The
final form at the crossing must be
\[
\Omega=U(u,v)u^2v^{r_{C_{B_r}}}\,du\wedge dv,
\qquad U\in\mathbb C[[u,v]]^\times,
\]
with \(r_{C_{B_r}}\ge3\). The blowup induction gives this neighbor bound;
the full-J divisorial identity gives \(\epsilon_B=r_C+1\). The older possible
neighbor \(E\) is excluded by its negative target-coordinate orders, and
\(C_B\ne M_r\) because their image components differ. No pre-later-blowup
unit coefficient is used in the final-SNC formula.

The closed-point ramification \(e_b(q_B)=3\) has a different role: it controls
the restriction of \(G_r=g_r\circ\pi\circ\sigma\) to \(C_{B_r}\). It is not
\(\epsilon_{B_r}\), which is the generic coefficient of \(f_3\) along the
boundary prime. The proof keeps these indices distinct. Also, the separately
stated sum \(\mu\ge24\) is only a generic-DVR consequence if both distinct
slots are realized; no unsupported upper bound for \(\mu\) is invoked.

## Conditional suffix and scope

The contradiction excludes realization of either stated marked actual
incidence under the frozen hypotheses, and therefore excludes the exact split
profile that assigns those marked incidences. It does **not** exclude the
(m=9) carrier, all possible (m=9) configurations, the row-8c sector, or
JC2. The separate conditional cube argument remains conditional on an
exhaustive all-branches triplicity correspondence; the present proof does not
supply that correspondence and does not need it for its narrower split-profile
no-go.

## Reopening condition

Reopen if a proposed application fails to identify both curve labels as actual
components/valuations on one common smooth source completion, fails to give
regularity of the pulled-back (f_3), or changes the final-SNC crossing or
its marked intersection multiplicity. Any broader (m=9) exclusion requires
new evidence covering the other incidence profiles; it cannot be inferred
from this exact split-profile argument.
