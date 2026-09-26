# Independent Luna Low audit: canonical incidence

25 September 2026. **VERDICT: PASS WITH SCOPE.** The frozen result's algebraic identities, divisor signs, and stated Riemann–Hurwitz rearrangement are correct under its explicit same-source hypotheses. It establishes an exact adapter and a scoped no-go for the proposed sign; it gives no retained-prime genus bound or JC2 conclusion.

## Frozen input check

The result, candidate patch, and freeze file match the three SHA-256 values assigned for review. Every current-worktree input and every historical input listed in `freeze.json` also matches its listed digest; historical files were read from the pinned commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`. Thus the listed inputs are byte-for-byte frozen. The freeze gives an aggregate bundle digest but no aggregation recipe, so this audit verifies the component manifest rather than independently reconstructing that aggregate.

## Identity and sign audit

For a retained prime whose generic point lies in the open source plane, its source-plane closure is an irreducible component of `G(P,Q)=0`, hence has irreducible equation `f_B`; the other factors form `K_B`. The multiplicity-one condition is stated explicitly. In the actual Keller setup it also follows locally at the generic point from étaleness (`J=1`) over the smooth generic point of the reduced target curve. These claims are conditional on that actual setup; they do not assert existence of a source realizing the m=9 carrier.

With `J(P,Q)=1`, the chain rule gives `J(P,G(P,Q))=G_Q(P,Q)=2Q`. On `f_B=0`, differentiating `G=f_B K_B` gives `K_B J(P,f_B)=2Q`. The patchwise residue convention `eta_B=dx/(f_B)_y=-dy/(f_B)_x` yields `d_B P=J(P,f_B) eta_B`. Substituting `P=z^2`, `Q=z^3+z` and cancelling the nonzero function `2z` in the function field gives exactly

`K_B dz=(z^2+1) eta_B`.

For the finite map `q_B`, `div(dz)=R_q-2 Xi_B`; also `div(z^2+1)=E_++E_--2 Xi_B`, with multiplicities pulled back by `q_B`. Therefore `div(eta_B)-div(K_B)=R_q-E_+-E_-`. Its coefficient is `e_b-1` away from the two node fibers, including every point over infinity, and `-1` above either node. The degree identity is tautological RH and supplies no improvement by itself.

The marked-point split is also correct: each of the `k_B` distinct marked points contributes `e-1=2`; the node fibers contribute `delta_B-r_+` and `delta_B-r_-`. Thus

`2g_B-2 = 2k_B + R_other(B) - r_+ - r_-`,

where `R_other` includes all other ramification, including infinity. The proposed sufficient sign condition would force all ramification outside the node fibers to vanish. Its RH consequence `2g_B-2=-r_+-r_-` indeed forces genus zero and one point in each node fiber. It is not available here: at every asserted marked index-three point outside the node fibers, the divisor difference is `+2`, so that sign is directly false.

The m=7 coefficient dictionary has the corrected sign. If `f_B=u` and `dx wedge dy=(A+O(u)) du wedge dt`, then the stated residue convention gives `eta_B=-A dt`; with identity resolution and `rho_B=1`, the normal coefficient is `Lambda_B dt=A dt=-eta_B`. The packet correctly retains target-resolution, other-transform, and source-resolution divisors after resolution and does not identify this coefficient with the cubic incidence term. No sign defect found.

## Source scope and prior results

The cited source-boundary RH result proves rationality for missing boundary primes only. It cannot supply genus zero for these retained primes. The candidate respects that scope, keeps `g_B`, `delta_B`, the full pole fiber, `epsilon_B`, and signed `a_B`, and leaves the cofactor and infinity orders open. Historical B0/42–43 support the general same-source cross-factor residue method and its divisor bookkeeping, but do not prove a sign or any m=9 retained-source estimate. B0/49–50 likewise rule out the proposed finite-jet shortcut as a global Keller estimate. None of these references establishes an actual Keller realization of the conditional m=9 source or a bound on its full cofactor divisor.

## First unsupported bridge and conditional suffix

**First unsupported bridge:** none inside the displayed identities or RH split under the stated actual-source, retained-prime, and multiplicity-one hypotheses. The first missing bridge toward a sharper consumer is an independent source theorem controlling the full signed divisor of `K_B` relative to `eta_B` on the same actual normalization, including all other-factor contacts and every point added over infinity. The marked `+2` defects must remain in that estimate. A direct computation on a specified actual pair could provide the required data, but no such pairwise full-divisor computation is included.

**Conditional suffix that survives:** for each actual retained `B` satisfying the hypotheses, the cofactor identity and divisor identity hold; the marked and node contributions split RH exactly as stated. This is an adapter to the retained-prime genus/branch budget, not a bound for that budget. The first test should compute the full divisor on each marked retained normalization and retain all points over infinity and all complementary factors; accept a stronger conclusion only if it yields a bound independent of RH itself.

## Novelty, consumer, non-claims, reopening

**Novelty / consumer (separate):** this is a correct m=9 original-plane specialization of the established cross-factor adjunction mechanism, with the node factors made explicit and the proposed rationality sign falsified at the forced marked points. Its consumer is the retained-prime genus/branch budget `R_{B,finite}=2g_B+delta_B+r_B-2`, with the same complete pole fiber and source weights. It does not yet improve that consumer.

**Non-claims:** no retained-prime rationality, genus or degree bound; no bound on cross-factor contacts or source-infinity orders; no closure of the scalar pencil ledger; no m=9 exclusion or JC2 result. Boundary-prime rationality is not transferred to retained primes.

**Reopening condition:** reopen if a source-specific estimate or complete divisor computation controls `div(K_B)` relative to `eta_B` on the same actual retained normalizations, with marked positive defects, all other-factor contacts, and all points over infinity included. Reaudit source scope if the carrier assumptions or retained/missing classification change.
