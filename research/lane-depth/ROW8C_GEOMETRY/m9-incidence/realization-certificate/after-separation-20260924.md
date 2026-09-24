# Same-field realization control after actual missing-prime separation

**Disposition: scoped control/no-go.** The reviewed same-field certificate does not, by itself, eliminate or further classify any remaining no-crossing actual (m=9) profile. It specifies data that could test a *particular* admitted profile and gives the generic-DVR degree budget once those data exist. No such complete source decomposition or degree ceiling is supplied here.

## Frozen scope and provenance

Current `main` and checkout base: `32d20dca31af0010b2d1a3752255f6bdd98e4f89`.
The current shared worktree also has a modified queue capsule and uncommitted evidence; hashes below freeze the exact inputs used. `main` itself is clean at that commit, while the capsule and graph cited below are working-tree versions.

| Input | SHA-256 |
|---|---|
| `docs/queue/row8c-geometry.yaml` (working tree) | `1919429d8c109c54d0e277f39ac65b63e32d3ad132d5ca3daf3a0c1635411cad` |
| `docs/proof-graph.yaml` (working tree) | `dbdbfc4932d18051c07a4a852ffe5b95c3ff412f0d330fa067bf8af88d510b55` |
| `m9-prime-admission-astra/result.md` | `46909cf122436491fcd7717b83d3225fa974494bf41645dc767dcd7948d4e877` |
| `m9-prime-admission-astra/review-luna-low/review.md` | `e479ddfd1925d47665c942505c5060b53f8104e9c06bafbd98680897f2dbb73d` |
| `m9-incidence/realization-certificate/result.md` | `ffa72c4f31773bffd6d44070ea0b7951d8ad263a706b23a76ffc2f1e1e0fe646` |
| `m9-incidence/realization-certificate/review-luna/review.md` | `4440acc1ae319adecaae0a766edaba264d9bca7066185bfede5264e2e1fc7a34` |
| `m9-incidence/realization-certificate/freeze.json` | `4c1d6a517569f524aa1f078b5c31cd4ba39156d94170de7ea1b4f7d65b9e991c` |
| `m9-incidence/source-pins.json` | `d9b320c092269a48b626eaeb1844cea2fa2312dedecb04a0370feec26085812f` |
| `m9-incidence/source-tree/result.md` | `ce54ebf6f2e71d5ec3efad5ebb1d7945e89b2ba929d3b26b3fb0ed618a133018` |
| `m9-incidence/intersection-matrix/result.md` | `9276e60177e6461afe7106aa42f8946a40b6fb0bda8468234507a5fcd8b33400` |
| `m9-incidence/blowdown-invariance/result.md` | `15f6414b4b36b56da404e66392f73b1a1789a83de97b59e02dc9f2c4f5c81c91` |
| `queue/contact/m9-split-prime/result.md` | `bc5da39bd4487b5191205aaf058eb0c1b02129e5298ee37b7025a8afebe8ee30` |
| `queue/contact/m9-split-prime/review-luna-max/review.md` | `955681f170673406261fc392efcb82c27a0038c329706b160585f110e785334f` |
| `queue/contact/m9-split-primes-source-adapter/result.md` | `0e3913c543b49c803995f2d6fad7e5aac260b6000fc08d091a514d72d88c4aec` |
| `queue/contact/m9-split-primes-source-adapter/review-luna-low/review.md` | `227bdb083c7457458e5870731cd22b6883dfcbbf6ec90bfe1847103af00cfb8c` |
| `queue/contact/m9-source-incidence/result.md` | `a62f3278edfb682f7c6159f02293ab9f88ede70d7f88ee62b01cac5f4983d074` |
| `queue/contact/m9-source-incidence/review-luna-low/review.md` | `3beb9ee889646accba85b3a284bb13501e79817de7db1a854b8fc6dc6a03f807` |

Paths in the table are relative to `research/lane-depth/ROW8C_GEOMETRY/`, except the two `docs/` paths. The queue evidence paths are under `research/coord-20260924/`. The graph node `ROW8C_M9_ACTUAL_MISSING_PRIME_SEPARATION` is `INDEPENDENT-PASS-WITH-SCOPE`: distinct actual missing primes cannot have the finite marked (M_i)-crossings in the split ledger. Its stated boundary preserves retained primes, exceptional components, abstract slots, other no-crossing profiles, and leaves total μ unbounded. The current capsule's `m9-incidence` consumer is `NORMALIZER_DIVISOR_BRIDGE`.

## Exact same-field control

For one actual finite-normalizer extension (K\subset L), with μ = [L:K], the reviewed certificate uses the complete DVR identity over the generic target valuation (v_3):

\[
\mu=\sum_{w\mid v_3}\epsilon_w\delta_w.
\]

Every actual prime over \(\Gamma_3\) occurs once, including retained and missing primes. A degree-three curve map is only an abstract residue-field extension until identified with a place (w) in this *same* (L/K). After that identification it contributes (3\epsilon_w) to the sum; all other primes have nonnegative contributions. This is a valid lower bound, not a source-realization criterion or an upper bound.

The reviewed split control had two distinct degree-three slots with one marked (M_i) incidence assigned to each. Its reviewed source-boundary adapter makes each such *actual marked boundary incidence* cost \(\epsilon\ge4\), hence conditionally \(\mu\ge24\). For two distinct actual **missing** primes, however, the separation node forbids those finite marked crossings. Thus the \(\mu\ge24\) implication has no live missing-prime antecedent after separation. It must not be reused to constrain a no-crossing missing-prime profile.

The DVR formula still supplies a taut but exact profile check if a complete decomposition is independently computed: list every (w), its status, \((\epsilon_w,\delta_w)\), and incidences; then verify the sum equals the actual \(\mu\). If an independent source theorem later gives an upper bound on \(\mu\), that bound can exclude a profile whose certified prime contributions exceed it. Neither ingredient is presently available for the residual profiles.

## Status distinctions; no-go result

- **Actual missing primes:** the reviewed separation excludes distinct-prime finite marked crossings. It does not constrain their remaining no-crossing placements or their \((\epsilon,\delta)\) beyond data actually supplied by a source. The tree, intersection form, and DVR sum do not fill those data.
- **Retained primes:** they are outside the separation theorem's scope. If they are actual primes over \(\Gamma_3\), they belong in the same DVR sum and cannot be omitted or reclassified as missing. No residue-place identification, incidence table, or bound for them is supplied by the certificate.
- **Exceptional components:** a component contracted to a point of the normalizer is not thereby a height-one prime over the generic point of \(\Gamma_3\), so it is not an extra summand in this DVR identity. It can still contribute to the complete source pullback/contact ledger. Its coefficient and incidence must remain explicit there; the degree formula cannot erase or absorb it.
- **Abstract slots:** the two rational degree-three maps remain equation-compatible curve data. They neither prove existence of two actual primes nor exhaust the remaining no-crossing profiles. A different allocation of marked roots, or a profile carried by retained primes, needs its own actual-source data.

**Exact control/no-go:** the reviewed certificate proves only the complete nonnegative degree sum and its conditional lower bounds after actual places and indices are given. After applying missing-prime separation, it yields no new exclusion, bound on μ, or restriction on any remaining no-crossing profile from the present evidence. This retires the proposed *same-field degree-formula-only* bridge for those profiles; it does not assert that a no-crossing profile is realizable.

## First gap, falsifier, consumer

**First gap:** a source-computed, complete list of primes over \(v_3\) in one common (L/K), with each prime's retained/missing status, \((\epsilon,\delta)\), actual root-fiber and incidence assignment, plus the full separate component ledger (signed \(a_B\), retained/missing terms, and exceptional contributions). Alternatively, an independently proved source-valid upper bound for μ covering the relevant no-crossing and retained cases could let the degree sum discriminate. Neither the old certificate nor the separation result supplies either item.

**Falsifier:** a fresh, independently reviewed actual source decomposition, or a theorem bounding μ and forcing incompatible contributions for a remaining no-crossing/retained profile, would refute this no-go. A pair of curve maps, abstract tree, or partial prime list would not.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE` via the `m9-incidence` capsule. Retain the residual as open; do not promote a parent or alter queue/graph authority in this note.
