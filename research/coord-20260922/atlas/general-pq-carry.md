# Atlas slice: general-pq-carry-20260911

Cataloguer pass, 22 Sept 2026, base `b2b8e751`. ~1400 files, 2153 commits,
11-19 Sept 2026. This is ONE continuous programme run in sequential rounds
(flat r1-r8 files at top level, then `r9/`..`r16/` subdirectories), plus a
few side-branches. It is a fully independent, explicit/computational attack
on the unrestricted target (approximate roots + Guccione-Guccione-Valqui
canonical Keller systems + p,q "digit-carry" combinatorics on Newton-Puiseux
data), methodologically disjoint from the live Kaliman/genus-drop/pi_1
frontier.

## MISSING (relevant but not named in docs/frontier-index.md or PLAN.md)

1. **The whole programme and its lineage.** `docs/route-ledger.md` (not
   frontier-index.md, not PLAN.md) tracks this programme's *later* rounds
   under the names R23/R24/R25 (`research/r23-frontier/`, presumably
   `research/r24-*`, `research/r25-terminal-algebraization/` — outside this
   slice) and records: R24 built an AUTHOR-PROOF "global polynomial
   approximate root" in the strongest sector; **R25 showed its
   target-membership descent branch fails there** (route-ledger.md:807) —
   i.e. this entire explicit-approximate-root route is effectively
   RETIRED. frontier-index.md's terse "Retired or parked" list does not
   name it (only "A1 scalar trace, moment and finite-jet searches" etc.,
   which reads as a different, smaller item). A future agent who reads only
   `docs/frontier-index.md` (the mandated first read) will not know this
   large, dead-end route exists and could restart it. **Recommend one line
   added to frontier-index.md's Retired section citing route-ledger.md:807
   and `research/general-pq-carry-20260911/` as the route's origin.**
2. **`alpha1-r-collapse-feature/`** (14 Sept): a complete, self-contained
   AUTHOR-PROOF patch for a "uniform alpha=1 r-collapse" claim, stored only
   as an unapplied `git apply` patch series
   (`alpha1-r-collapse-feature/patch/part*.patch`), by design never merged
   into `main`, `PLAN.md`, or `docs/proof-graph.yaml` (grep: 0 hits in
   proof-graph.yaml). It is genuinely orphaned — no record anywhere says
   whether it was superseded or simply dropped. Needs an explicit
   disposition decision (apply-and-review, or mark superseded-by-<X> in
   route-ledger.md).
3. **`research/r23-frontier/`** (downstream of this dir, outside this
   slice, 19 Sept, INDEPENDENT-PASS toric-residue/simple-cluster
   divisibility results per `r16/c0-terminal-referee/terminal-status.md`):
   15 proof-graph.yaml entries, 0 mentions in PLAN.md/frontier-index.md.
   Flag for whichever slice owns `research/r23-frontier/` / R24 / R25.

## Programme table

| Sub-programme | Path(s) | Dates | Status | Stopped at | In index? |
|---|---|---|---|---|---|
| Main p,q-carry round sequence | `./` (flat files, r1-r8 style), `r9/`..`r16/` | 11-19 Sep | Mixed: central node `ORIGINAL_DEGREE_ONE` OPEN in proof-graph; several CONDITIONAL-REVIEWED-CANDIDATE (`DEGREE_ONE_FOUR_IDENTITIES`, `P1_R14_RESTRICTED_CLASSES`); r16 closes with 2 INDEPENDENT-PASS bounded lemmas (`R16_U3_POSITIVE_WEIGHT_DESCENT`, `R16_U5_STRUCTURAL_REDUCTION`), both explicitly scoped, not full JC2 | r16 terminal referee (`r16/c0-terminal-referee/terminal-status.md`, 17-19 Sep), handed to r23-frontier, retired at R25 (see above) | No (path/round names absent from PLAN.md, frontier-index.md; lineage only in route-ledger.md under different names) |
| `alpha1-r-collapse-feature/` | same | 14 Sep | AUTHOR-PROOF, unintegrated patch | never applied to main | No — 0 proof-graph hits |
| `current-five-certificates/` | same | ~15 Sep (r7) | data only (JSON), not a claim | n/a | n/a |
| `controller-uniform/` | same | 14 Sep | review-process harness (GPT-Luna verdicts on worker notes), not a claim | ongoing review log | n/a |
| `cas/` | same | throughout | CAS discovery/replay tooling (Singular/uv scripts), not a claim | n/a | n/a |
| `formal/identities/` (T5) | same | ~15 Sep | data extraction of (2,3)/(2,5)/(2,7) chart-system certificates for formalization (ties to `../../jc2-formal`) | delivered JSON identity files | n/a |
| `checks/`, `search/`, `packets/` | same | throughout | scratch/support scripts and per-round packet bundles for the main sequence | n/a | n/a |
| `LITERATURE.md` / `LITERATURE-FULL-AUDIT-20260915.md` | same | 12/15 Sep | scoped bibliography: Abhyankar-Moh/Russell/Moh approximate-root chain, GGV canonical-system papers, 2026 `(72,108)`/`(75,125)` degree-frontier exclusions (Helali et al.) | current | n/a — feeds route-ledger's literature comparisons, not itself indexed |
| `PROVENANCE.md` / `PROVENANCE-FULL-AUDIT-20260915.md` | same | 12/15 Sep | explicit non-novelty disclaimers (inherited Abhyankar-Moh/GGV machinery; fixed-tuple closures are "regression/example work," not new degree-frontier theorems) | current | n/a |

## Relevance to live frontier

Low-medium, and indirect. This programme does not touch the covering route
(T1-T3, torsion notes 19/47), reducible unions/graph duals, the Kaliman
genus-drop budget, the W16 same-source dictionary, or the F hedge — it is a
disjoint, purely computational Newton-Puiseux/approximate-root attack on
canonical GGV systems for specific degree tuples. Its only structural
overlap with the live frontier is generic "algebraic input on polynomial
curves" (approximate roots, degree bounds, Newton-Puiseux data), and the
literature/provenance notes are a genuinely useful, already-vetted
bibliography on approximate roots that the live routes have not
cross-checked. Per route-ledger.md its direct continuation (R25) already
failed on the target-membership descent step, so as a *route* it is
correctly dead; the live-document gap is purely a bookkeeping one (item 1
above), not a missed mathematical opportunity.
