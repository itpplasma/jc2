# Independent review: m=9 controls after missing-prime separation

**VERDICT: PASS WITH SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`). Reviewed the four after-separation reports at base commit `11e7bfa80957581cf88942649380582396f80997`. No candidate or authority file was modified.

## Reconstruction and scope

The controlling separation result (`ROW8C_M9_ACTUAL_MISSING_PRIME_SEPARATION`) applies to distinct **actual missing** primes under its frozen chart or complete-boundary hypotheses. It excludes their finite crossings over the affine target, including the marked (B)-to-(M_i) crossings and mutual missing-prime crossings. It expressly does not cover retained primes or arbitrary exceptional components, does not realize or exclude unmarked abstract degree-three curve slots, and gives no bound on the remaining contact terms or μ. The complete finite-sheet budget independently reviewed in the graph retains every actual prime and all retained/exceptional terms; for a missing (B), it reduces to (4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}), not to a bounded capacity.

The source-tree lemma is correctly used: an off-path connected component of a tree attaches to the path at most once. This excludes a second path between already placed incidences; it does not place remaining (B)'s or force an adjacency. The blowup intersection discussion correctly leaves self-intersections dependent on the unprovided proximity sequence, and does not infer a contradiction from ambient signature/unimodularity. Affine separation also does not set intersections above infinity to zero.

The same-field argument correctly states the full DVR degree identity \(\mu=\sum_{w\mid v_3}\epsilon_w\delta_w\). Its \(\mu\ge24\) suffix depends on two distinct actual degree-three primes carrying the marked incidences and the reviewed \(\epsilon\ge4\) adapter. Separation removes that antecedent for two distinct missing primes; the reports do not extend the bound to no-crossing missing primes or retained primes. Exceptional components remain in the contact ledger but are not thereby height-one primes in the DVR sum.

## Verdict details

**First bad bridge:** None in the claims reviewed. The reports establish only that these tree, intersection-form, and same-field degree controls give no additional restriction on the remaining no-crossing profiles from the stated evidence. They do **not** establish that any compatible actual source or no-crossing actual profile exists. The missing source placements, complete prime decomposition, proximity/intersection data, and retained/exceptional contact ledger are explicitly left open.

**Exact scope:** distinct actual missing-prime finite affine crossings are excluded under the reviewed hypotheses. The three proposed tools add no exclusion of the residual no-crossing profiles, retained-prime cases, or exceptional corrections. Abstract curve-slot compatibility remains distinct from actual-source realization. No μ ceiling, m=9 exclusion, or JC2 conclusion follows.

## Reviewed file hashes (SHA-256)

- `after-separation-synthesis-20260924.md`: `8145d680e8384c42754827ea834f0c0607f49421cc8cfdc95f6ca80a72ee2f4b`
- `intersection-matrix/after-separation-20260924.md`: `438d532abe4baa4f05734ea79b468286fc4fa9206ee241f032e8d31713ff3918`
- `realization-certificate/after-separation-20260924.md`: `3bcbe022c47b0ba092c74f311a84fa0e8ceca8df3ae0c4146c1cb69b3ddf615f`
- `source-tree/after-separation-20260924.md`: `338286e64dd43a756a982e329bef95a126585f691bf551282f37d6a3d3c6c57e`
