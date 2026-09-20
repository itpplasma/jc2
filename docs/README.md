# docs/ index

The files in the table below are canonical and maintained. Everything else here
is evidence from a route that has been superseded, retired or refuted, kept
because notes cite it. Do not treat an old file as current because it is in
`docs/`.

## Canonical

| File | Role |
|---|---|
| `../PLAN.md` | the live dashboard - the only one |
| `route-ledger.md` | every route tried, the control that killed each dead one, the standing hostile controls |
| `literature.md` | DOI-verified bibliography with a "does not give" line per entry |
| `proof-graph.yaml` | dependency graph, node statuses, blocked inferences |
| `literature-statements.yaml` | imported theorems in our notation, with citations, hypotheses and consumers |
| `literature-manifest.yaml` | the fetch list for `scripts/fetch_literature.py`; PDFs land in the gitignored `literature/` |
| `target.md` | the immutable terminal contract |
| `frontier-agent-prompt.md` | generic frontier Goal Mode convenience prompt; `PLAN.md` remains authoritative |
| `critical-review-20260918.md` | historical 18 September ruling that demoted R26; superseded for live routing by `PLAN.md` and the 20 September route-ledger triage |
| `unorthodox-ideas.md` | the idea pool (K1-K6) that the PLAN.md fallback re-ranks; ideas, not results |
| `history/history-compressed-20260918.md` | the compressed project history, R1 to R27 |

`proof-graph.yaml` is the only graph. It was consolidated on 18 September 2026
and its live metadata is now `version: r30-live-20260920`; the eleven sibling graphs
`proof-graph-r23.yaml` ... `proof-graph-r26-endpoint-cubic.yaml` are in
`history/`; every node imported from them keeps its recorded status and carries
`imported_from`. Presence on `main` is not evidence promotion: a node rises
above `OPEN` only through the record named in its `review:` field, and
`scripts/drift_check.py` prints how many `AUTHOR-PROOF` nodes are still
`pending`.

The R26 nodes and packets (`(75,125)` Family F2, the S211/S22 passports and the
endpoint ODE) are evidence of a **demoted** historical lane: they carry
`execution: DEMOTED-BOUNDED-LANE` and are not a primary exclusion route. Read
both the "R26 demotion" section and the 20 September coordinator triage in
`route-ledger.md` before citing any of them.

`proof-map/` is generated from `proof-graph.yaml` by
`python3 docs/proof-map/build_proof_map.py --build`; never edit it by hand.
`scripts/drift_check.py`, run by the gate, enforces that the four canonical
files exist, that the dashboard carries one status line per lane, that every graph
node points at files that exist, that every node above `OPEN` names an existing
tracked `review:` record (or, for `AUTHOR-PROOF`, the literal `pending`), that
at least one node carries a checker, and that every DOI cited in `docs/`
appears in `literature.md`.

## Policy and audit

`external-source-and-copyright-policy.md`, `external-source-audit-2026-09-09.md`,
`literature-provenance-crosswalk-20260915.yaml`, `audits/`,
`hard-blockers-20260914.md` (the controller's assessment of what the corner
machine could not reach).

## History

`history/` holds the archived dashboards, one per route change, the archived
proof graphs (including the eleven R23-R26 siblings), the compressed history,
and in `history/prompts/` the retired continuation prompts. The filename says
which route was being replaced. Nothing in `history/` is an instruction.

## Evidence from earlier routes

The remaining files (`b16-*`, `jc2-universal-bridge*`, `two-ended*`,
`normalization-boundary-budget.md`, `full-normalization-ruling.md`,
`keller-gauss-manin-poles.md`, `proof.md`, and the rest) belong to routes that
are recorded in `route-ledger.md`. Read the ledger entry before reading the
file, and never cite one of them as current status.
