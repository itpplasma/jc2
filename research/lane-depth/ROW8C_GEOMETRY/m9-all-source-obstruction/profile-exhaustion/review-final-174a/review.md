# Independent review: m=9 all-source profile exhaustion

**VERDICT: PASS WITH SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`).

## Frozen packet and hashes

I audited the registered capsule at base/fetched `origin/main`
`174a539913dec584bfda74d25249a4ac957855c8`, using the exact pinned inputs
rather than substituting later authority. The candidate `result.md` digest is
`cca653a0b181ac425d0dc982d6c994bb8a59551654a3b6ec8197172c532e8e4d`; the
`source-pins.json` digest is
`4eebb6a234530b16e2cd9385f89b7ffd97736c031054b33df3d1c469f918b723`.
All 36 file digests listed in source-pins, including `context-current.txt`,
match. The candidate and pin-file hashes recorded in `freeze.json` also match.

## Audit findings

The per-prime divisor restriction retains the complete coefficient-times-local-intersection sum and gives `S_{i,B,b}=e_bm_i(\alpha)`. Summing over every root fiber uses `\sum_{b\mapsto\alpha}e_b=\delta_B` and the full degree `d_i=4`, including the double root, hence gives `4\delta_B`. Weighting by the generic transverse index `\epsilon_B` and summing over all actual primes is consistent with the separately stated DVR identity `\mu=\sum_B\epsilon_B\delta_B`. The candidate keeps `e_b`, `\epsilon_B`, and `\delta_B` distinct and does not assert `\sum_B\delta_B=3`.

The weighted contact identity is exhaustive: it isolates the coefficient-three `M_i` term, then retains all other retained, missing, and exceptional components with their full coefficients. Missing-prime separation applies only to distinct actual missing primes over affine target points. It removes the `M_i` and other-missing terms for a missing `B`, leaving `4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}`. It neither erases the remaining terms nor constrains possible `M_i` contacts of retained `B`. The pinned complete-sheet review independently confirms this identity and that its right side has no independent bound in the cited evidence.

The RH statements keep source-curve scope straight: missing primes have rational completion under the reviewed source-boundary hypotheses; retained primes use their actual genus and the general formula. The candidate partitions the full ramification sum among both root sets, other finite values, and infinity, without transferring missing-prime rationality to retained primes. The full-J identity is likewise retained with its signed boundary terms, residual branch term, and polar order; the reviewed pointwise adapter is not silently extended from missing to retained primes.

The degree-two test is correctly presented as an equation-level profile only. Its map has degree two, the listed roots are unramified with two preimages, and the two units of RH ramification lie over the two auxiliary finite values outside the root sets; infinity is unramified. With `k_i=m_i-1` and the assigned numerical residual terms, the pointwise full-J equation and full contact totals hold. This does not specify actual components, Jacobian orders, transverse indices, or an actual source. It therefore falsifies only the proposed equation-only inference to root triplicity.

The `\mu\ge24` suffix remains conditional on actual realization of both distinct degree-three missing primes with their marked incidences and source-order hypotheses. The reviewed separation contradicts that antecedent; it supplies no bound for retained slots or residual profiles. The after-separation tree, intersection, and same-field degree notes are correctly used as scoped no-go controls: they do not place all primes or bound retained and exceptional contacts. No source-wide exclusion follows.

## Scope, residual, and nonclaims

**First bad bridge:** none in the stated bookkeeping, RH partition, conditional suffix, or equation-level profile. Any inference from these identities to an independent bound on weighted contact capacity, a realization of the degree-two profile, all-root triplicity, an `m=9` exclusion, or JC2 would be an unsupported new bridge.

**Exact residual:** determine actual root-by-root incidences and complete component contacts for every prime over `\Gamma_3`, especially retained contacts and the retained-plus-exceptional contacts that remain on missing primes, or prove a source-valid uniform bound on the complete weighted contact capacity. The present pinned evidence supplies neither.

**Nonclaims:** no actual degree-two prime profile or Keller source is constructed; no all-root triplicity, `m=9` exclusion, upper bound on `\mu`, or JC2 conclusion is established. The abstract curve profile is not an actual-source counterexample.
