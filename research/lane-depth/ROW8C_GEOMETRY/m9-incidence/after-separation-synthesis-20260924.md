# m=9 incidence after actual missing-prime separation

**Disposition: scoped control/no-go for the proposed global-tree, intersection-form, and DVR-degree bridge.** These controls add no exclusion of the remaining no-crossing profiles from the reviewed hypotheses. They retire only the claim that tree topology, blowup intersection signature, or the same-field degree formula alone forces such profiles to be empty. The actual m=9 source sector remains open.

## Frozen scope and provenance

The assignment named main `bda5c581f10620e1e32060a7a53a80ccb103158f`. At inspection the shared `main` had advanced to `32d20dca31af0010b2d1a3752255f6bdd98e4f89`; that commit is the working base for this note. The exact capsule is `docs/queue/row8c-geometry.yaml` (SHA-256 `41fc0ccdf26f2f7328bb9d156c76f618cb6a89be8968df0f60f1d5f1a027eeef`); its m9-incidence target is to constrain profiles after excluding finite marked crossings of distinct actual missing primes. The controlling separation node is `ROW8C_M9_ACTUAL_MISSING_PRIME_SEPARATION` in `docs/proof-graph.yaml` (SHA-256 `dbdbfc4932d18051c07a4a852ffe5b95c3ff412f0d330fa067bf8af88d510b55`), independently passed with scope.

Pinned existing package inputs, preserved without modification:

| Input | SHA-256 |
|---|---|
| `source-pins.json` | `d9b320c092269a48b626eaeb1844cea2fa2312dedecb04a0370feec26085812f` |
| `synthesis.md` | `b601eb197739704386b5948a722abafc20f5f70b14f2f263e8279a6b90a8428e` |
| `source-tree/result.md` | `ce54ebf6f2e71d5ec3efad5ebb1d7945e89b2ba929d3b26b3fb0ed618a133018` |
| `intersection-matrix/result.md` | `9276e60177e6461afe7106aa42f8946a40b6fb0bda8468234507a5fcd8b33400` |
| `realization-certificate/result.md` | `ffa72c4f31773bffd6d44070ea0b7951d8ad263a706b23a76ffc2f1e1e0fe646` |
| `realization-certificate/review-luna/review.md` | `4440acc1ae319adecaae0a766edaba264d9bca7066185bfede5264e2e1fc7a34` |
| `blowdown-invariance/result.md` | `15f6414b4b36b56da404e66392f73b1a1789a83de97b59e02dc9f2c4f5c81c91` |
| `local-rings/result.md` | `c2f1a4345d216e363c011b9b2730212a64a54149f57c0a8a52d389321e746f82` |
| `m9-prime-admission-astra/result.md` | `46909cf122436491fcd7717b83d3225fa974494bf41645dc767dcd7948d4e877` |
| `m9-prime-admission-astra/review-luna-low/review.md` | `e479ddfd1925d47665c942505c5060b53f8104e9c06bafbd98680897f2dbb73d` |
| `queue/contact/m9-source-incidence/result.md` | `a62f3278edfb682f7c6159f02293ab9f88ede70d7f88ee62b01cac5f4983d074` |
| `queue/contact/m9-split-prime/result.md` | `bc5da39bd4487b5191205afa058eb0c1b02129e5298ee37b7025a8afebe8ee30` |
| `queue/contact/m9-split-prime/review-luna-max/review.md` | `955681f170673406261fc392efcb82c27a0038c329706b160585f110e785334f` |
| `queue/contact/m9-split-primes-source-adapter/result.md` | `0e3913c543b49c803995f2d6fad7e5aac260b6000fc08d091a514d72d88c4aec` |
| `queue/contact/m9-split-primes-source-adapter/review-luna-low/review.md` | `227bdb083c7457458e5870731cd22b6883dfcbbf6ec90bfe1847103af00cfb8c` |
| `queue/contact/m9-source-incidence/review-luna-low/review.md` | `3beb9ee889646accba85b3a284bb13501e79817de7db1a854b8fc6dc6a03f807` |
| `m9-prime-admission-astra/freeze.json` | `76ca4d22940eb6e51fc806e5f130ad89ed661f1479805135b40eb71735693e33` |
| `m9-prime-admission-astra/candidate.patch` | `39318271f9fe0a7dd0a425888a6522b2530f6fd951be191f4b3c30b5eb06c0f3` |
| `queue/contact/m9-source-incidence/freeze.json` | `d25596c5a633b924e8ccc3b7422f9da6e4f4c63b404a248086b41d1a95beabdf` |

The first three queue evidence items are untracked working-tree inputs in this checkout; their hashes above freeze exactly the versions used. At the start of this analysis, the capsule hash was `41fc0ccdf26f2f7328bb9d156c76f618cb6a89be8968df0f60f1d5f1a027eeef`. A concurrent edit later changed another package in that same YAML, so the file now hashes to `1919429d8c109c54d0e277f39ac65b63e32d3ad132d5ca3daf3a0c1635411cad`; the m9-incidence clause remains the inspected clause. The package results and graph node are frozen at the listed hashes. The package's older `source-pins.json` records its own earlier base and source dossier; it is not substituted for the current capsule/node pins here.

The three new focused derivations used in this synthesis are themselves pinned:

| Derivation | SHA-256 |
|---|---|
| `source-tree/after-separation-20260924.md` | `338286e64dd43a756a982e329bef95a126585f691bf551282f37d6a3d3c6c57e` |
| `intersection-matrix/after-separation-20260924.md` | `438d532abe4baa4f05734ea79b468286fc4fa9206ee241f032e8d31713ff3918` |
| `realization-certificate/after-separation-20260924.md` | `3bcbe022c47b0ba092c74f311a84fa0e8ceca8df3ae0c4146c1cb69b3ddf615f` |

## Residual source distinctions

The reviewed separation applies to **distinct actual missing primes** meeting over the affine target under its frozen chart or complete-boundary hypotheses. It excludes the split ledger's finite marked (M_i)-crossings when both entries are actual missing primes. It does not apply to retained primes, arbitrary exceptional components, or the abstract degree-three curve slots before admission to one source field.

For remaining **actual missing** (B)'s, the SNC tree still permits vertices reached by paths through other boundary components without any (B)-to-(M_i) meeting. The tree result says a connected component off a path attaches at most once; it does not require a surviving prime to be adjacent to either (M_i). An abstract arm/path is only a graph control, not a realization by a Keller source or a finite-normalizer prime.

**Retained primes** are not covered by the missing-prime separation theorem. Their contacts cannot be ruled out by importing that theorem's scope. **Exceptional components** remain in the complete pullback and the boundary tree; neither their coefficients nor their proximity sequence is specified by the profile rows. No term from either class can be dropped, recast as a missing prime, or moved between prime/root rows.

## Tree and actual intersection form

The source-tree result gives no new no-crossing obstruction: a tree allows separate branches and paths through unmarked exceptional vertices. The revised requirement is simply that no path create one of the already-forbidden affine meetings between distinct actual missing primes. Whether a particular candidate has such a path is source-incidence data, not a consequence of the abstract tree condition.

For any actual sequence of point blowups, the complete boundary intersection matrix is unimodular of signature ((1,N)); off-diagonal entries record actual adjacency, while self-intersections depend on the full proximity sequence. Hodge index permits at most one positive direction on subspaces. Those facts constrain a supplied divisor configuration but do not determine one. The earlier split-marked principal matrix was a pair of negative-definite blocks, compatible with the ambient signature; removing the forbidden marked edges supplies still less basis for a contradiction. No self-intersection, edge, or coefficient can be assigned to an unconstructed (B) or exceptional curve.

Contractions preserve generic divisor identities but can create/remove direct intersections. Thus a contracted model cannot fill the missing proximity/incidence data; the complete contracted fibers or a common smooth resolution are needed. This continues to block transfer of hypothetical curve-slot contacts into actual source contacts.

## Same-field extension control

For one actual finite normalizer, the full valuation identity over (Gamma_3) is
\[
\mu=\sum_{w\mid v_3}\epsilon_w\delta_w,
\]
with every actual prime retained in the sum. It separates the roles of generic index \(\epsilon_w\) and residue degree \(\delta_w\), but supplies no upper bound on \(\mu\). The earlier conditional \(\mu\ge24\) needs two distinct actual degree-three **missing** primes with the now-excluded marked incidences; it is not an active inequality for a no-crossing profile. A pair of abstract degree-three maps does not identify two places in a common \(L/K\). Conversely, absent such place identifications and a complete prime list, the same-field formula alone neither realizes nor excludes the remaining profiles.

This is a control/no-go for the proposed bridge, not a counterexample: it does not exhibit a Keller source or assert that any no-crossing profile is realized. The exact surviving question is whether the unchanged source equations and complete component-resolved divisor ledger force a no-crossing actual profile to be impossible, including retained and exceptional contributions and all signed \(a_B\) terms.

## First gap, falsifier, and consumer

**First gap:** no source-computed full list of actual primes over \(\Gamma_3\), their retained/missing status and \((\epsilon_B,\delta_B)\), their intersections/proximity to every \(M_i\) and exceptional component on one smooth model, or their complete root-by-root signed contact/RH ledger is available. An alternative advance would be an independent source-valid bound on \(\mu\) whose hypotheses cover no-crossing and retained-prime cases. Without one of these, the tree, intersection signature, and DVR sum cannot decide admission.

**Falsifier:** an independently reviewed same-source construction or theorem deriving a forbidden no-crossing incidence, a quantitative intersection inequality, or a \(\mu\)-bound from exactly the retained hypotheses above would invalidate this no-go. A realized abstract graph alone would not.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`. The package may retire the proposed global-topology/form/degree-only exclusion, while preserving the residual as open. No graph, queue, PLAN, or parent status is changed.
