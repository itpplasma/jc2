# Atlas slice: early (09-09..09-12 research/, plus remaining research/ and docs/*.md)

Base commit b2b8e751. Method: git log dates, grep of docs/proof-graph.yaml +
docs/route-ledger.md + PLAN.md + docs/frontier-index.md for each name, file
headers only (no full reads). MISSING = relevant to the live frontier
(Kaliman/genus-drop, covering route T1-T3, A1, F, algebraic input) and not
named in PLAN.md or docs/frontier-index.md.

## MISSING (flagged)

1. **Normalization/ramification/boundary author-proof corpus** (docs/, ~26
   files, 8-9 Sep 2026: `keller-gauss-manin-poles.md`,
   `keller-lift-and-operator-boundary.md`, `full-normalization-ruling.md`,
   `generic-fiber-mordell-weil.md`, `normalization-boundary-budget.md`,
   `plane-boundary-and-fibers.md`, `projective-and-holomorph-exclusion.md`,
   `same-normalization-contact-compatibility.md`,
   `same-normalization-infinity-balance.md`,
   `simple-ramification-and-replicated-budget.md`,
   `ramification-controls-normalization-singularities.md`,
   `cubic-ramification-and-residue-cover-bound.md`, `exact-chord-potential.md`,
   `exact-plane-curve-obstruction.md`, `finite-boundary-carrier.md`,
   `conductor-companion-intersection.md`, `coupled-shear-rank.md`,
   `source-degree-ratio.md`, `target-coordinate-minimum.md`,
   `uniform-small-support-monodromy.md`, `unramified-boundary-refinement.md`,
   `zero-correction-cyclic-germs.md`, `nonlinear-triangular-target-fibers.md`,
   `hc4-dc2-frontier-transfer.md`, `all-affine-target-sections.md`).
   Claims: all "PROVED HERE ... AUTHOR PROOF; independent review pending" on
   the actual Keller normalization, boundary conductor, and ramification
   structure (X = normalization, boundary carrier, sheet/conductor budgets).
   Stopped: each ends at "JC2 remains OPEN", no follow-up promotion.
   Status: 0 proof-graph.yaml hits, 0 route-ledger hits for 24/26 of them
   (`generic-fiber-mordell-weil`, `conductor-companion-intersection` have 1
   stray hit each, likely incidental). Not in PLAN.md or frontier-index.md.
   RELEVANCE: HIGH — this is exactly the normalization/ramification-budget
   material the live `genus-drop-attack` budget (X = C^2 ∪ Z, conductor,
   sheet counts) and `drop-sites-target` nodes now redo from scratch. Worth a
   pass to confirm no lemma here is silently re-derived or contradicted.

2. **`research/general-pq-carry-20260911/`** (09-11..09-19, hub dir with
   `r16/` subtree feeding `research/r21-*`, `r24-common-prefix`,
   `r30-general-polar-rules`, `research/marked-ramification-20260916`). 80
   proof-graph.yaml hits (mix of AUTHOR-PROOF, INDEPENDENT-PASS(-WITH-SCOPE),
   EXACT-COMPUTATION-SCOPED, REFUTED, OPEN — e.g. `R21_ZERO_ROOT_FACE`
   INDEPENDENT-PASS, `R16_C0_MARKED_23_SQUAREFREE` INDEPENDENT-PASS,
   `R16_C0_REFEREE_FRONTIER` OPEN). Stopped: `R20_HGEN_GAP` still OPEN per
   the R21 boundary note. Not named in PLAN.md/frontier-index.md by this
   path or by "general-pq-carry". RELEVANCE: MEDIUM-HIGH (algebraic input on
   polynomial curves / literal RNS coefficient search) — this is the origin
   of the whole numbered r16-r30 lane; that lane is presumably another
   slice's territory, but its root directory sits in mine and is invisible
   from the frontier index. Flag for whichever slice owns r16-r30 to confirm
   it is (or is not) folded into the live tree.

3. **`research/strategy-screen-20260909/`** + 34 satellite
   `research/*-obstruction-20260909.md` / certificate notes (added in the
   same 9 Sep commit run, e.g. `keller-fiber-degree-obstruction`,
   `stafford-jc2-*-obstruction`, `squareline-twisted-tangent-obstruction`,
   `catalan-collision-certificate-obstruction`, `inverse-certificate-exponent-obstruction`,
   `doubled-keller-affine-quadratic-polarization-obstruction`, `source-root-obstruction`,
   `canonical-euclidean-localization-obstruction`, `hg-quartic-groupoid-counterexample`,
   `stopped-global-ruling`, `symplectic-finite-groupoid-control`,
   `unconventional-flow-dmodule`, and 21 more with the same date/commit
   pattern) plus 2 later continuations (`quadratic-deformation-obstruction-20260910.md`,
   `boundary-semigroup-contact-obstruction-20260912.md`). Claim: "screen ten
   JC2 strategies; retain three exact producers and record falsification
   certificates." Stopped: each note is itself a closed falsifier (an
   exclusion), no open thread. Status: 0 hits anywhere in
   proof-graph/route-ledger/PLAN/frontier-index. RELEVANCE: LOW-MEDIUM
   (mostly refuted approaches) but zero traceability — a future agent could
   re-attempt one of these 34 excluded strategies with no record it was
   already closed. Worth a one-line pointer from route-ledger's retired
   section.

4. **`docs/jc2-assembly.md`** (undated header, "the exact all-corner
   implication") and **`docs/jc2-universal-bridge.md`** /
   **`docs/jc2-universal-bridge-joint-routing.md`** (15 Sep, GPT-6
   Astra Pro / GPT-5.6 Sol, "AUTHOR PROOF; independent review pending",
   references a `docs/jc2-universal-bridge.yaml` schema not seen elsewhere
   in this slice). 0 proof-graph/route-ledger/PLAN/frontier-index hits.
   RELEVANCE: HIGH by name (claims a universal bridge/assembly of the whole
   implication chain) — needs a maintainer check that this was either
   folded into the current Kaliman-direction proof or explicitly
   superseded, not just dropped.

5. **`docs/bp23-controls.md`** (21 Sep, "compact current control index",
   inspects source `2cfa527e`) — 0 hits in frontier-index.md/PLAN.md; says
   of itself "not a replacement [for] `docs/route-ledger.md`". RELEVANCE:
   MEDIUM — recent enough to possibly still be a live control set; confirm
   whether its controls are already subsumed by the frontier-index control
   table before treating it as stale.

## Untracked but administrative/historical (not flagged as missing)

Process, strategy-review, and integration snapshots that read as superseded
working notes rather than live claims (headers only checked): `docs/critical-review-20260917.md`,
`docs/critical-review-20260918.md`, `docs/external-source-audit-2026-09-09.md`,
`docs/external-source-and-copyright-policy.md`, `docs/frontier-agent-prompt.md`,
`docs/hard-blockers-20260914.md`, `docs/paper-frontier-checkpoint.md`,
`docs/paper-producer-obstructions.md`, `docs/parallel-inversion-assignment.md`,
`docs/proof-map-review-20260920.md`, `docs/r9-r10-integration-20260916.md`,
`docs/r11-integration-20260916.md`, `docs/r12-16-fable-terminal-review.md`,
`docs/r12-conflict-ledger.md`, `docs/r12-synthesis.md`,
`docs/r15-integration-20260916.md`, `docs/r16-consolidation-20260917.md`,
`docs/registration-queue-20260915.md`, `docs/registration-queue-r9-r10-20260916.md`,
`docs/state-of-art-and-novelty.md`, `docs/strategy-control-kflat-20260920.md` (+
`-luna-review`), `docs/strategy-review-20260920.md`, `docs/strategy-review-20260921-bp22.md`,
`docs/strategy-review-20260921-bp23.md`, `docs/strategy-review-20260921-bp24.md`,
`docs/strategy-review-20260922-lane-a.md`, `docs/b16-corrected-system-{audit,contract,contract-snapshot-update}.md`.
`docs/idea-triage.md` and `docs/unorthodox-ideas.md` (currently modified in
the working tree) are the live admission/ideas docs named by CLAUDE.md and
PLAN.md respectively — current, not missing.

## Early research/ directories, 09-09..09-11 (tracked here, all untracked elsewhere)

Single-shot literal-coefficient / RNS-precursor chase, all feeding toward
`general-pq-carry-20260911` above, 0 proof-graph hits individually: `cx-20260910`
(counterexample mechanism, 09-10..09-11), `coefficient-jc2-20260910` (HC4
coefficient core), `counterexample-target-20260910` (collapsed to degree pair
(72,108) — same pair R21 later worked, see item 2), `external-inputs-20260910`
(square-free-input audit), `next-69-remainder-20260911`, `nonzero-carry-20260910`,
`pole-local-resonance-20260910`, `polynomial-part-carry-20260910`,
`polynomial-part-crossing-20260910`, `residual-escape-globalization-20260910`,
`resonance-regularity-reformulation-20260910`, `row-template-restoration-20260910`,
`scalar-tail-descent-20260910` (..09-12), `second-polynomial-quotient-20260910`,
`signed-weight-resonance-20260910`, `tail-block-overlap-20260910`,
`tail-compatibility-20260910`, `two-line-compatibility-20260910`,
`full-recurrence-20260910`, `magnus-adapter-20260910`, `gm-symmetry-lift-20260910`.
RELEVANCE: MEDIUM (same (72,108)=(g,r,s)=(36,2,3) shape as R21 in item 2) —
covered by item 2's flag, not separately actionable.

Standalone exploratory probes, each isolated (no descendants found by name
in proof-graph): `bigger-picture-screen-20260909` (09-09, broad framework
test: surface/Hamiltonian-groupoid/magnus), `nonlinear-inversion-20260909`
(target-degree rigidity), `stafford-generalization-20260909` (diagonal
defect / Stafford coefficient bound), `boundary-valuation-20260910` (two
chart-end boundary-valuation setup), `cluster-certificate-search-20260910`
(instrumented cluster search + transfer intake). RELEVANCE: LOW —
exploratory, no surviving claim found in proof-graph; not flagged.

`research/20260911-dual-track-update.md` — untracked status note, low
relevance (process log, not a claim).

## In-index already (sanity check, not re-flagged)

`docs/control-normalization.md`, `docs/irreducible-fiber-genus.md`,
`docs/obstructions.md`, `docs/proof.md`, `docs/target.md` are named directly
in docs/frontier-index.md or PLAN.md — current, correctly tracked.
