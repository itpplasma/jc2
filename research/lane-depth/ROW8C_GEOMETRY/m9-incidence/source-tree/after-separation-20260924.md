# Source-tree control after missing-prime separation

**Date:** 2026-09-24
**Scope:** Does the complete SNC boundary tree, combined with the reviewed actual-missing-prime separation result, impose a further restriction on the remaining no-crossing actual (m=9) profiles?

## Result

**No additional restriction follows from these two inputs.** The separation theorem excludes the finite marked (M_i)-crossings only when the two divisors are distinct actual missing primes. The tree argument in `source-tree/result.md` excludes an additional path joining two already specified incidences on separate branches. It does not require either remaining actual prime to lie on those branches, nor does it force any new adjacency. After removing the forbidden crossings, no-crossing profiles can therefore not be rejected by this tree lemma alone.

The familiar μ≥24 adapter is inactive here: its antecedent is two actual degree-three primes with the marked (M_0,M_1) incidences, while those finite crossings are impossible for distinct actual missing primes. It supplies no estimate for the remaining profiles.

## Status distinctions and exact control

- **Actual missing primes:** distinct missing primes cannot meet over the affine target under the reviewed chart or complete-boundary hypotheses. The two selected marked crossings are therefore forbidden when both slots are asserted to be such primes. This is the separation theorem's full relevant consequence here.
- **Retained primes:** the separation result expressly does not cover them. A retained prime's contact or noncontact with a marked component must remain an independent, source-specific datum; the tree alone gives no exclusion without its actual vertex and map placement.
- **Exceptional components:** a boundary component contracted to a point of the normalizer is not automatically an actual prime over \(\Gamma_3\). Its contacts remain in the complete source divisor ledger, but neither its presence nor its incidence can be counted as a second actual missing prime or as a connection between two such primes.
- **No-crossing profiles:** the tree permits private branches and imposes no across-prime incidence unless actual placements produce a second path. No placement data for the remaining actual primes is supplied by the separation result.

**Exact no-go/control:** the complete source graph is a tree, so any connected off-path component attaches to the path between two specified vertices at most once. Combined with separation, this rules out (i) the marked finite crossing of distinct actual missing primes and (ii) any second source-boundary path between already placed separate-branch incidences. It does not rule out a remaining no-crossing profile, a retained-prime profile, or exceptional corrections. This is a control/no-go for proposed cross-links, not a source-wide profile exclusion.

## First gap and consumer

**First gap:** give a source-valid assignment of every remaining actual \(B\mid\Gamma_3\) to its final boundary vertex and specify whether it is missing or retained, its residue degree and generic index, all intersections with the marked \(M_i\), and every exceptional component contracted in passing to the normalizer. Then supply the complete signed, root-by-root contact ledger for those components. Until these placements and terms are known, tree topology cannot be coupled to the remaining profile equations.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE` (the `m9-incidence` package). This result returns a scoped no-go and the precise missing placement/ledger data; it does not promote or exclude that consumer.

## Frozen provenance

Current `main`: `32d20dca31af0010b2d1a3752255f6bdd98e4f89`.

The current working-tree authority inputs are pinned here:

| Path | SHA-256 |
|---|---|
| `docs/queue/row8c-geometry.yaml` | `41fc0ccdf26f2f7328bb9d156c76f618cb6a89be8968df0f60f1d5f1a027eeef` |
| `docs/proof-graph.yaml` | `dbdbfc4932d18051c07a4a852ffe5b95c3ff412f0d330fa067bf8af88d510b55` |
| `research/lane-depth/ROW8C_GEOMETRY/m9-incidence/source-tree/result.md` | `ce54ebf6f2e71d5ec3efad5ebb1d7945e89b2ba929d3b26b3fb0ed618a133018` |
| `research/lane-depth/ROW8C_GEOMETRY/m9-incidence/source-pins.json` | `d9b320c092269a48b626eaeb1844cea2fa2312dedecb04a0370feec26085812f` |
| `research/lane-depth/ROW8C_GEOMETRY/m9-prime-admission-astra/result.md` | `46909cf122436491fcd7717b83d3225fa974494bf41645dc767dcd7948d4e877` |
| `research/lane-depth/ROW8C_GEOMETRY/m9-prime-admission-astra/review-luna-low/review.md` | `e479ddfd1925d47665c942505c5060b53f8104e9c06bafbd98680897f2dbb73d` |
| `research/coord-20260924/queue/contact/m9-split-prime/result.md` | `bc5da39bd4487b5191205aaf058eb0c1b02129e5298ee37b7025a8afebe8ee30` |
| `research/coord-20260924/queue/contact/m9-split-prime/review-luna-max/review.md` | `955681f170673406261fc392efcb82c27a0038c329706b160585f110e785334f` |
| `research/coord-20260924/queue/contact/m9-split-primes-source-adapter/result.md` | `0e3913c543b49c803995f2d6fad7e5aac260b6000fc08d091a514d72d88c4aec` |

`source-pins.json` freezes these 14 uncommitted evidence inputs; each hash was rechecked against its working-tree file for this derivation:

| Path | SHA-256 |
|---|---|
| `research/coord-20260924/row8c-m9-endpoint/source-divisor/result.md` | `fc3ffa1175f7363766e75290e23c48878352dddd2791330b0450094351c2de8f` |
| `research/coord-20260924/row8c-m9-endpoint/source-divisor/review-luna/review.md` | `12592ab0f2eea378dda86015bbd1acf12527c9358f9a307f4ddebdff99b51d09` |
| `research/coord-20260924/row8c-m9-endpoint/source-divisor/correspondence-audit.md` | `75b4d3cc7a36d1c10d8195005ac8c796d3e5dad18afb187f4ef7b61b7c17c174` |
| `research/coord-20260924/row8c-m9-endpoint/source-divisor/review-correspondence/review.md` | `7690209206a73edf200253b36e617fa55ede6642113298e226571d3079957706` |
| `research/coord-20260924/row8c-m9-endpoint/source-boundary-rh/result.md` | `114d91760fa98b0dd04fc3da5788311eb78e9fa1e3bd976ef56986918e08b702` |
| `research/coord-20260924/row8c-m9-endpoint/source-boundary-rh/review-luna-max/review.md` | `5c4ce4cac65ced94c84464f8fb25174b6ad2bd364c8b19d4ab0bb5da74058097` |
| `research/coord-20260924/normalizer-residue-budget/all-root-incidence/result.md` | `42c63c38772c2eba543552940bdeabd7f820e3035e38d76a2bbe8ace962a31f1` |
| `research/coord-20260924/normalizer-residue-budget/all-root-incidence/review-luna-max/review.md` | `0fd2cf590bd9cac6f9cbed979f16f4772248e960f88833be4b35f9f9f2373bf1` |
| `research/coord-20260924/queue/contact/m9-source-incidence/result.md` | `a62f3278edfb682f7c6159f02293ab9f88ede70d7f88ee62b01cac5f4983d074` |
| `research/coord-20260924/queue/contact/m9-source-incidence/review-luna-low/review.md` | `3beb9ee889646accba85b3a284bb13501e79817de7db1a854b8fc6dc6a03f807` |
| `research/coord-20260924/queue/contact/m9-split-prime/result.md` | `bc5da39bd4487b5191205aaf058eb0c1b02129e5298ee37b7025a8afebe8ee30` |
| `research/coord-20260924/queue/contact/m9-split-prime/review-luna-max/review.md` | `955681f170673406261fc392efcb82c27a0038c329706b160585f110e785334f` |
| `research/coord-20260924/queue/contact/m9-split-primes-source-adapter/result.md` | `0e3913c543b49c803995f2d6fad7e5aac260b6000fc08d091a514d72d88c4aec` |
| `research/coord-20260924/queue/contact/m9-split-primes-source-adapter/review-luna-low/review.md` | `227bdb083c7457458e5870731cd22b6883dfcbbf6ec90bfe1847103af00cfb8c` |
