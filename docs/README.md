# Documentation index

## Read first

| File | Role |
|---|---|
| `../AGENTS.md` | stable authority, evidence, safety, and routing rules |
| `../PLAN.md` | sole live task queue and selected route |
| `target.md` | immutable terminal contract |
| `proof-graph.yaml` | mathematical dependencies and evidence statuses |
| `route-ledger.md` | established and retired mechanisms and hostile controls |
| `idea-triage.md` | admission and prioritization |
| `agent/research-workflow.md` | one research/review/integration cycle |
| `agent/mathematical-contract.md` | on-demand technical transfer checks |

At startup, query a compact selected slice with `python3 scripts/proof_context.py --frontier --tree` or `--node NODE_ID --tree N`, then open only its exact proof, scoped review, and closest control. Use `--frontier --tree --all-deps` only for complete closure. The script is an index, not an evidence certificate. Read the current dated strategy named by PLAN for rationale; older dated strategies are historical.

## Canonical references

`literature.md`, `literature-statements.yaml`, and `state-of-art-and-novelty.md` govern literature claims. The fetch list is `literature-manifest.yaml`; PDFs land in gitignored `literature/`. `unorthodox-ideas.md` is an idea index, not a queue. `frontier-agent-prompt.md` is a generic convenience prompt.

Presence on `main` is not promotion. A proof-graph node above `OPEN` must cite its scoped review; `AUTHOR-PROOF` remains pending review. The generated `proof-map/` is rebuilt from `proof-graph.yaml` with `python3 docs/proof-map/build_proof_map.py --build` and is never hand-edited. The repository gate checks graph paths, review records, canonical files, checkers, and literature registration.

## History and policy

`history/` contains archived dashboards, graphs, strategies, prompts, and the compressed project history. Nothing there is a live instruction. Other route artifacts must be read through their route-ledger entry, never inferred to be current from their filename or location.

External-source policy and audits live in `external-source-and-copyright-policy.md`, `external-source-audit-2026-09-09.md`, `literature-provenance-crosswalk-20260915.yaml`, and `audits/`.
