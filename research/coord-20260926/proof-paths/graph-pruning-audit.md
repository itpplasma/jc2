# Live graph pruning and final proof-path audit

Controller advisory only; no graph, queue, rules, source code, or Git state changed.
Base: `5cb020ad430ec383317a0db50ef7ab1fef2a5a8c`.
Live graph SHA256: `f3c14f91e40b1e3017ef58d020f7e52bd9a0c8009fddf15fdbe70e84cd97b9e4`.
Primary archive: `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7:docs/proof-graph.yaml`.
Required additional archive: `b775757ade3146f55419d91afece47b21883e3cf:docs/proof-graph.yaml`.
Machine-readable proposal: `/tmp/jc2-low-first-20260926/graph-pruning-proposal.json`.
Input hashes, exact replacement text, node digests and archived evidence-file hashes are in that proposal.

## Cleanup finding

The live graph has 232 nodes. The conservative scan finds 150 queue-mentioned IDs,
154 roots, 220 reachable nodes and 12 records outside that closure.
Roots include every open/candidate/blocked node and every route/research-link ID;
edges include live IDs in prose as well as typed dependencies. Queue checks include
all job states, PLAN, the queue index and every lane queue, plus direct file paths.
This establishes live-reference absence, not mathematical uselessness.

Only the following five records qualify for archival removal:

- `ROW8C_SOURCE_LIFTED_PATH_CLASS`: Duplicate live indexing: ROW8C_CONNECTOR retains the exact endpoint-matched conclusion, scope caveat and direct evidence files.
- `ROW8C_M7_M9_FULL_SOURCE_CANCELLATION`: Unreferenced scoped identity/cancellation record; supplies no live consumer edge.
- `ROW8C_M7_NORMALIZED_LINE_ROOT_INCIDENCE`: Unreferenced scoped root-incidence ledger; supplies no live consumer edge.
- `ROW8C_M7_FIRST_COEFFICIENT_BOUND_NOGO`: Unreferenced scoped no-go for first-coefficient bounds; supplies no live consumer edge.
- `ROW8C_M7_COMPONENTWISE_SOURCE_CAPACITY`: Unreferenced componentwise capacity ledger; supplies no live consumer edge.

Each has zero incoming live references, zero queue ID or evidence-file references,
and lies outside the conservative closure. Every record is identical at the full
additional archive commit; every cited evidence file exists there. None exists in
the canonical c63 archive. These are index removals, not theorem retractions.

Seven other unreachable records must remain because queued work cites their files:

- `W16_ASSOCIATED_GRADED_TAIL_LIFT_NOGO`.
- `W16_CLASSICAL_DEGREE_ESTIMATES_NO_STRICT_SUCCESSOR`.
- `W16_DECK_TRACE_RETAINED_POLE_NOGO`.
- `W16_DELTA3_FREE_COORDINATE_NILPOTENCE_REDUCTION`.
- `W16_Q1_LOW_BETA_CONSTANT_R_OBSTRUCTION`.
- `W16_QUOTIENT_POINT_FITTING_NO_EXTRA_CONSTRAINT`.
- `W16_Q_GREATER_ONE_DECK_CHARACTER_COMPATIBILITY`.

Keep all active consumers, all 40 OPEN nodes, every route and all six research links.
Keep all statuses, scopes, AND/OR gates, logical edges and evidence files.
The generic VALUATIVE_DYNAMICS research link adds little, but deleting it is unnecessary
for this smallest cleanup. No broad negative-result or historical-theorem purge is justified.

## Archive prerequisite

Current `State.history/get`, `read` and `working_set` use only one archive.
A temporary graph with the five removals fails to resolve the new ROW8C ID through c63.
Using the full b775 commit resolves it, but replacing c63 loses canonical-only IDs.
Thus adding metadata alone or replacing the primary archive is unsafe.
Root must first implement ordered immutable fallback lookup with per-record origins,
evidence-file lookup and validation; retain c63 precedence. Do not infer a HEAD fallback.
Use the full 40-character commit: the short name `b775` is ambiguous with a Git blob.
Test one c63-only ID, one removed b775-only ID and their evidence paths independently.
Until this succeeds, all five node removals are blocked; prose cleanup can proceed separately.

## Safe prose compression

JSON supplies complete replacement boundary text for `W16_INTEGRALITY`,
`W16_SCOPE_ASSEMBLY` and `UFC_SIGN`. Only those fields change; preserve every
statement, status, next_test, evidence reference and file. The old boundary text is
byte-identical at the full additional archive. Compression removes experiment chronology
and repeated narrative, while preserving all unresolved global and same-source restrictions.

From `metadata.last_replenishment`, remove only `execution`, `new_packages` and
`concurrency_note`, whose historical values also exist at that immutable locator.
Keep `screened_mechanisms`, admission/retirement guards, decisions and current strategy.
No old job disposition becomes a current permission by shortening this history.

## Final missed-path check: mathematics is separate

No additional capsule earns admission in this bounded pass. The following gates
are substantial missing theorems, not final bookkeeping. Existing selected producer
pilots retain their review and source-admission requirements; this audit does not duplicate them.

**B0.** The exact terminal AND remains `B0_GLOBAL_SIGN` plus `RNS_SCOPE_ASSEMBLY`.
Cross-factor sign and universal literal-RNS reduction/descent are independent gaps.
Distinct actual affine factors are disjoint; inter-factor affine CRT/conductor gluing
cannot supply a new constraint. Positive clean-point ramification survives the known
identities. Any new capsule needs original polynomial lifts or infinity data and a
global sign consequence; no such new input was found here.

**G14.** The route ends at the singleton (4,5) sector, not JC2. It still needs
`G14_ADMISSION` AND `G14_SCOPE_ASSEMBLY`, followed by an independently justified
covering scope transfer. Full normalizer/discriminant identities do not force equal
marked fold values; the finite identity-system control is the existing falsifier.
Isolated-A4 and full based-meridian hypotheses remain additional obligations.
No missing local discriminant calculation repairs this whole-source gap.

**NEWTON_LINK.** Complete actual nonproper support and both source links must be
produced in one frame before a restriction has an admitted consumer. Chau ratios
cannot create that marking. Reusing an unmarked link classification merely relocates
the first gap; it does not complete a global path.

**SOURCE_AUTOMORPHISM.** Reviewed legal shears and joint subleading normalization
are useful adapters. Exact finite-jet-preserving two-step cycles defeat strict decrease
on every legal transition. A consumer-required full mark set and one-sided canonical
selection preserving it are still missing; named D0/E/M residues do not choose a
unique representative. No new invariant or terminating selector was identified.

**OPEN_SURFACE.** A named surviving actual carrier still needs an algebraic contraction
which preserves the original affine-plane source. Pseudo-plane and identical-dual-graph
but different-algebraicity controls prevent an analytic or graph-only replacement.
An unrestricted normalizer classification would be a new global theorem, not a
currently available completion of the route.

**POISSON/KALIMAN.** The Poisson route has a short conditional witness suffix:
`POISSON_PAIR` AND `POISSON_DECODE_VERIFY` imply `EXACT_COUNTEREXAMPLE`.
The exact native pair is absent; it must escape bottom, boundary-linear and affine
positive-profile exclusions and pass whole-plane critical and membership checks.
Excluding this fixed surface family would not prove unrestricted JC2. Kaliman no-drop
is explicitly a terminal reformulation; another counting or denominator statement
without a new source-global producer earns no capsule.

**Cross-program reuse.** Reuse the actual common source frame, normalizer and complete
prime data when already admitted; do not re-prove them independently in each lane.
This shares adapter obligations but does not identify sign, marked monodromy, affine
pole exclusion or curve-collision production. The earlier disjoint-boundary versus
finite-retention-defect pilot remains speculative and needs its own decisive control;
it is not a newly completed proof path and is not duplicated here.

All mathematical status remains governed by the live graph. Imported author/Astra
candidates still require fresh independent Luna review and controller admission.
No new theorem, closure, priority change or additional proof-path edge is proposed.
