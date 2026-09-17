# docs/ index

Four files are canonical and maintained. Everything else here is evidence from
a route that has been superseded, retired or refuted, kept because notes cite
it. Do not treat an old file as current because it is in `docs/`.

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

`proof-map/` is generated from `proof-graph.yaml` by
`python3 docs/proof-map/build_proof_map.py --build`; never edit it by hand.
`scripts/drift_check.py`, run by the gate, enforces that the four canonical
files exist, that the dashboard has not turned into a log, that every graph
node points at files that exist, that at least one node carries a checker, and
that every DOI cited in `docs/` appears in `literature.md`.

## Policy and audit

`external-source-and-copyright-policy.md`, `external-source-audit-2026-09-09.md`,
`literature-provenance-crosswalk-20260915.yaml`, `audits/`,
`hard-blockers-20260914.md` (the controller's assessment of what the corner
machine could not reach).

## History

`history/` holds the archived dashboards, one per route change, plus the
archived proof graphs. The filename says which route was being replaced.

## Evidence from earlier routes

The remaining files (`b16-*`, `jc2-universal-bridge*`, `two-ended*`,
`normalization-boundary-budget.md`, `full-normalization-ruling.md`,
`keller-gauss-manin-poles.md`, `proof.md`, and the rest) belong to routes that
are recorded in `route-ledger.md`. Read the ledger entry before reading the
file, and never cite one of them as current status.
