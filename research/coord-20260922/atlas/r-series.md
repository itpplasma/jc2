# Atlas slice: r-series (r16-r29), checkpoints, ed7c4/critical-review, oneshot/marked-ramification-20260916

Base b2b8e751. Method: git log dates, first ~20-25 lines of lead files,
`grep -c <name> docs/proof-graph.yaml PLAN.md docs/frontier-index.md docs/route-ledger.md`.
None of the 39 directories in this slice is named in PLAN.md or
docs/frontier-index.md. Two are genuine MISSING flags; the rest are
correctly-retired history (documented in route-ledger.md, not "missed").

## MISSING (relevant to live frontier, not cross-referenced)

1. **GGHV/Family-F2 fixed-degree lineage** (r16 -> r26, the whole
   degree-pair-exclusion campaign; see group table below). Route-ledger.md
   "R26 demotion" (18 Sep) explicitly retires it and **retains** packet
   `research/r26-degree125-frontier/23-universal-endpoint-ode-and-d2-resonance.md`
   as an AUTHOR-PROOF control lemma (common-prefix endpoint ODE,
   `(d,e)=(2,2)` residue obstruction). docs/frontier-index.md's "Retired or
   parked" section lists generic mechanisms (connection denominators, A1
   scalar trace, Hodge index, line counts) but never names this campaign
   or its retained control, and the control is not in the Controls table.
   Relevance: MEDIUM to degree-realizability (G) / R/degree-realizability
   and to the F hedge's field-degree construction — worth one line in
   "Retired or parked" plus a check whether packet 23's control still binds
   the live A1/F lanes.
2. **research/r18-literature-constraints/** (17 Sep, `python3
   scripts/fetch_literature.py` against `docs/literature-manifest.yaml`):
   the project's only systematic literature-ingestion programme (GGHV
   arXiv:2204.14178 degree bounds, "Heitmann corner and Kaliman" note
   02-heitmann-corner-and-kaliman.md). Every extracted claim is tagged
   QUOTED-CHECKED/SECONDARY, never PROVED HERE. Last touched 17 Sep, 5 days
   before the 22 Sep Kaliman-connection-restart route now leading the tree;
   not cited from `research/autonomous-20260922/connection-kaliman-restart/`.
   Relevance: HIGH — this is exactly the "check against literature"
   programme the user asked to never lose; it should be re-run/cross-checked
   against the current Kaliman node before trusting that route is
   literature-complete.

## Retired GGHV/Family-F2 degree-pair lineage (pre-R23 -> R26), OPEN/demoted, correctly absent from index

| Programme | Path(s) | Dates | Claims/status | Stopped at |
|---|---|---|---|---|
| r16 triad (hc3-coprime-pluecker, u4-weighted-jung, x3-minimal-poisson) | research/r16-*-20260916/ | 16 Sep | Poisson/Jung/Pluecker exploratory notes; only u4 hits proof-graph (12 nodes) | Superseded by r17-r22 continuation |
| r17 (+ rns-cas-union, rns-terminal-solver) | research/r17/, research/r17-rns-*-20260917/ | 17-20 Sep | RNS terminal-solver work; r17 itself: 64 graph nodes, all EXACT-COMPUTATION-SCOPED/INDEPENDENT-PASS | Folded into r20-r22 |
| r18-literature-constraints | research/r18-literature-constraints/ | 17 Sep | QUOTED-CHECKED literature extraction (GGHV, Heitmann/Kaliman) | see MISSING #2 above |
| r20 family (bare, compositeness, dicritical, kaliman-transfer, prior-art-residue, residue-ab, residue-rank) | research/r20*/ | 17 Sep | Residue/compositeness lemmas feeding common-prefix; r20-prior-art-residue audits checkpoint-13 slope-one/Liouville claim (verdict recorded, not reproduced here) | Folded into r21/r22 |
| r21 family (bare, branches-infinity, coupled-ab, faber-tension, ggv-lowerside, low-digits, reverse-af, zero-root-face) | research/r21*/ | 17 Sep | Coupled-AB / Faber-tension exploratory branch work | Folded into r22-r23 |
| r22 family (coupled-repair, low-faber-support, split-cluster) | research/r22*/ | 17-18 Sep | Worker branches later audited in R23 reconciliation (see r22-split-cluster-sol / r22-zero-root-sol / r22-coupled-repair-luna / r22-low-digits-luna rows in r23) | Integrated by R23 |
| r23-frontier | research/r23-frontier/ | 17 Sep | "R23 complete live-branch reconciliation": audits 5 worker refs (r22-split-cluster-sol INDEPENDENT-PASS-sustained, r22-zero-root-sol sustained, r22-coupled-repair-luna repaired+integrated w/ 2 caveats, r22-low-digits-luna integrated, r16-c0-terminal-referee checkpoints 18/19 retained). Terminal verdict OPEN | route-ledger.md: "history and route control", superseded by R24/R25 |
| r24-common-prefix | research/r24-common-prefix/ | 17-20 Sep | Largest node in slice: 139 proof-graph hits, 4 route-ledger citations (common-prefix endpoint/resonance theorems, Q3 smallest-polar-budget Luna review) | Continuation folded into R25/R26; still cited as provenance |
| r25-terminal-algebraization | research/r25-terminal-algebraization/ | 17-20 Sep | 55 graph nodes; "current R25 override graph" = docs/history/proof-graph-r25-global.yaml per route-ledger | Superseded by R26, then by 22-Sep frontier |
| r26-degree125-frontier | research/r26-degree125-frontier/ | 18 Sep | Fixed-degree (75,125) Family F2 exclusion, K1-K7/Q12-Q18/S211-S22; 68 graph nodes (27 AUTHOR-PROOF, 4 OPEN, rest closed/compatible/control) | **DEMOTED 18 Sep** (route-ledger.md "R26 demotion"): fails AGENTS.md uniformity filter, 22 packets/6h with no independent review, dashboard retargeted 7x. Only packet 23 retained as control (see MISSING #1) |
| r27-trace-residue | research/r27-trace-residue/ | 18 Sep | 6 graph nodes, small follow-on lemma set | Absorbed, no further ledger mention |
| r28-integrable-systems | research/r28-integrable-systems/ | 18-20 Sep | 32 graph nodes | No ledger citation found; check before reuse |
| r29 triad (local-repeated-root-polar, q3-submersion-search, trace-identity-differential) | research/r29-*-20260918/ | 18-19 Sep | local-repeated-root-polar: 159 graph nodes (3 IPWS, 2 INDEPENDENT-PASS, 1 REFUTED); other two: 0 graph hits, likely dead-end scratch | Tail of the campaign; no ledger row |

## Adjacent admin/audit programmes, correctly absent from index

| Programme | Path(s) | Dates | Claims/status | Stopped at |
|---|---|---|---|---|
| checkpoints | research/checkpoints/ | 09-17 Sep | Snapshot dashboards (2026-09-09-fibration, -resumed, 09-11 universal-frontier-conclusion); mentioned once in PLAN.md ("checkpoints and new strategy") and once in route-ledger | Superseded by later dated strategy files |
| review-ed7c4-20260920 | research/review-ed7c4-20260920/ | 20 Sep | "Exact controls for the ed7c4 audit" — author-written, not independent review; checks the non-Keller F_m/affine-ramification distinction and exhausts subgroups of a 48-element wreath group (D0/22, D0/25) | 0 graph/ledger hits found by name-grep; cross-check docs/reviews/ed7c4-audit-20260920.md separately before treating as closed |
| critical-review-response-20260920 | research/critical-review-response-20260920/ | 20 Sep | "Corrected mathematics for the 20 September strategy audit" (E1 stratification/Euler char fix); AUTHOR-DERIVATION, fresh independent review required | Cited once in route-ledger ("reviews/critical-review-response-20260920.md"); 18 graph hits — check those nodes' current status before reuse |
| oneshot-continuation-20260916 | research/oneshot-continuation-20260916/ | 16 Sep | 03-torsion-classification: full torsion module of Poisson cokernel (T1 formula), self-contained proof, independent review pending; also finite-window/quadratic-separator no-go notes | 0 graph/ledger hits — orphaned; verify no later note supersedes T1 silently |
| oneshot-plucker-newton-20260916 | research/oneshot-plucker-newton-20260916/ | 16 Sep | Newton-polygon/Pluecker obstruction notes (01-04), feeds marked-ramification below | 0 graph/ledger hits |
| marked-ramification-20260916 | research/marked-ramification-20260916/ | 16 Sep | "Marked ramification forced by a (2,3) Darboux pair", AUTHOR-PROOF, independent review pending; unbounded necessary-condition theorem, not full exclusion | 1 graph hit only |

## Notes for the coordinator

- Everything under "Retired GGHV/Family-F2" is legitimately silent in
  PLAN.md/frontier-index.md — it predates the 22-Sep restart and route-ledger.md
  already carries the demotion/history record. Do not resurrect without a
  concrete new trigger, per route-ledger's own "Control that decides
  re-promotion" clause on R26.
- The two MISSING items above are the only actionable gaps in this slice.
