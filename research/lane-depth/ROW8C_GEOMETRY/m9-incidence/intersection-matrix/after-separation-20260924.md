# Intersection form after actual missing-prime separation

24 September 2026. **SCOPED CONTROL; no new exclusion of the remaining profiles.**

## Frozen inputs

Base `main`: `32d20dca31af0010b2d1a3752255f6bdd98e4f89`.
The tracked proof-graph node `ROW8C_M9_ACTUAL_MISSING_PRIME_SEPARATION` is in
`docs/proof-graph.yaml` (SHA-256
`dbdbfc4932d18051c07a4a852ffe5b95c3ff412f0d330fa067bf8af88d510b55`). It is
`INDEPENDENT-PASS-WITH-SCOPE`: distinct actual missing primes are separated
over the affine target under the reviewed chart or complete-boundary
hypotheses. Its boundary expressly excludes retained primes, arbitrary
exceptional components, and conclusions about all m=9 profiles.

The uncommitted capsule/result inputs used here are pinned as follows (SHA-256):

- `research/lane-depth/ROW8C_GEOMETRY/m9-incidence/intersection-matrix/result.md` — `9276e60177e6461afe7106aa42f8946a40b6fb0bda8468234507a5fcd8b33400`
- `research/lane-depth/ROW8C_GEOMETRY/m9-incidence/source-tree/result.md` — `ce54ebf6f2e71d5ec3efad5ebb1d7945e89b2ba929d3b26b3fb0ed618a133018`
- `research/coord-20260924/queue/contact/m9-source-incidence/result.md` — `a62f3278edfb682f7c6159f02293ab9f88ede70d7f88ee62b01cac5f4983d074`
- `research/coord-20260924/queue/contact/m9-source-incidence/review-luna-low/review.md` — `3beb9ee889646accba85b3a284bb13501e79817de7db1a854b8fc6dc6a03f807`
- `research/lane-depth/ROW8C_GEOMETRY/m9-prime-admission-astra/result.md` — `46909cf122436491fcd7717b83d3225fa974494bf41645dc767dcd7948d4e877`
- `research/lane-depth/ROW8C_GEOMETRY/m9-prime-admission-astra/review-luna-low/review.md` — `e479ddfd1925d47665c942505c5060b53f8104e9c06bafbd98680897f2dbb73d`
- `research/coord-20260924/row8c-m9-endpoint/source-divisor/result.md` — `fc3ffa1175f7363766e75290e23c48878352dddd2791330b0450094351c2de8f`
- `research/coord-20260924/row8c-m9-endpoint/source-divisor/review-luna/review.md` — `12592ab0f2eea378dda86015bbd1acf12527c9358f9a307f4ddebdff99b51d09`
- `research/coord-20260924/row8c-m9-endpoint/source-boundary-rh/result.md` — `114d91760fa98b0dd04fc3da5788311eb78e9fa1e3bd976ef56986918e08b702`
- `research/coord-20260924/row8c-m9-endpoint/source-boundary-rh/review-luna-max/review.md` — `5c4ce4cac65ced94c84464f8fb25174b6ad2bd364c8b19d4ab0bb5da74058097`

These digests pin the uncommitted inputs at this analysis; the output itself
is intentionally not included in its input list.

## Consequence for the boundary intersection matrix

On the common point-blowup completion, the boundary components have classes
with diagonal entries `C^2=-1-n_C`, where `n_C` counts later centers on the
evolving component; adjacency contributes intersection one and non-adjacency
zero. The actual `n_C` still require the missing proximity sequence.

Let `C_B` be the strict transform belonging to an actual missing prime
`B` over `Gamma_3`, and let `C_{M_i}` belong to either marked prime. Since
`Gamma_3 != Gamma_i`, these are distinct actual missing primes. Reviewed
separation says they have no common point over the affine target; on the
common source resolution their strict transforms therefore have no affine
intersection. In particular the old candidate entries
`C_B.M_i=1` are impossible for actual missing `B`. Also
`C_{M_0}.C_{M_1}=0`, from the distinct original centers and persistence of
disjointness under later blowups.

For two distinct actual missing primes `B_0,B_1` over `Gamma_3`, separation
also excludes their intersection over the affine target. It does not by
itself rule out that their strict transforms meet above target infinity on
the projective completion. Thus a boundary-matrix entry `C_{B_0}.C_{B_1}`
requires the actual final graph/proximity data and must not be silently set to
zero from affine separation alone.

Accordingly, the old marked split-prime 4-by-4 matrix with `B_i.M_i=1` is
not an actual missing-prime matrix after review. On a remaining profile with
actual missing `B_j` and no marked crossings, the forced cross entries to
`M_0,M_1` are zero, while the negative diagonal entries remain unknown. The
resulting submatrix is compatible with the ambient blowup form (signature
`(1,N)`); no contradiction, degree bound, or further exclusion follows from
Hodge index or unimodularity. If boundary edges among the `B_j` occur over
infinity, their entries likewise need actual proximity data.

## Component types and scope boundary

- **Actual missing primes:** the separation theorem applies to distinct
  missing primes in `Y\setminus X`. It removes finite mutual incidences, including
  `B` with `M_i`; it does not bound their `delta_B`, `epsilon_B`, or remaining
  root contacts with other components.
- **Retained primes/components:** these belong to the original open source or
  its strict-transform geometry. They are not missing primes, so the reviewed
  separation theorem supplies no vanishing intersection for them. Their
  complete pullback coefficients and contacts remain in the actual divisor
  sums.
- **Exceptional components:** blowup curves in the completion need not
  represent missing primes of `Y`; some map to target infinity or are
  contracted. Their proximity and divisor coefficients remain separate
  terms. The boundary intersection form alone does not identify or eliminate
  them.

**Scoped no-go:** the intersection/proximity data plus reviewed separation
impose no new restriction on the remaining no-crossing actual m=9 profiles
beyond deleting the already-forbidden finite crossings involving distinct
missing primes. The diagonal self-intersections and all other component
contacts are underdetermined by the present inputs.

**First gap:** an actual all-root, all-prime incidence ledger on the same
source completion, with each divisor classified as missing, retained, or
exceptional, and the full proximity sequence (or enough actual divisor data
to fix the required intersections), together with its `rho`, `beta`, `k`,
contact and RH terms. In particular, show whether the remaining residual
contacts can be constrained without replacing retained or exceptional terms
by missing-prime terms.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE` / `ROW8C_CONTACT`. This note is a
control against reusing the superseded marked-incidence matrix as an actual
missing-prime profile; it does not close either consumer or exclude the m=9
carrier.
