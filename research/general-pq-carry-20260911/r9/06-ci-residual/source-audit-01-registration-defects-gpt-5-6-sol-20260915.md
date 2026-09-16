# R9-06 source audit 01 — registration defects — GPT-5.6 Sol — 2026-09-15

BASELINE
- frozen main: `2eee20e8262c66033c8242ba76061f175d71436d`
- worker branch: `worker/r9-06-ci-residual-20260915`
- evidence class: AUDIT / OPEN

SUBSTANTIVE FINDING
The live registration queue records two defects directly relevant to the requested CI/norm descent route.

1. `check_r8_ci_norm_support.py` on disk is the Astra-Pro delivery. The separate GPT-5.6-Sol norm-support note names the same checker path, so the Sol checker was lost by a filename collision during the round-8 merge. The queue explicitly says it must be redelivered before that note can be registered.
2. `r8-ci-k4-axis-pivot-astra-20260915.md` cites a purported superseding note `r8-ci-half-band-sections-gpt-6-astra-pro-20260916.md`, but the registration queue records that this note does not exist in the repository.

EVIDENCE CONSEQUENCE
- The Sol norm-support theorem is an unregistered lead, not an accepted input. R9-06 must reconstruct the generic norm statement and its actual-ideal membership argument independently before use.
- The missing half-band note cannot be used to bridge bounded axis pivots to an all-band or all-d section theorem.
- These are evidence defects, not mathematical refutations of the norm route.

RELATED LIVE GRAPH STATUS
`docs/proof-graph.yaml` records `direct-resj-ci-alone-suffices-prefix-certificates` as AUTHOR-PROOF-review-pending. Its boundary explicitly says `(CI_d)` for the ACTUAL prefix at arbitrary d is unproved and that no all-d height argument or controlled flat specialization from the comparison model to `J_d` is supplied.

FIRST GAP AFTER THIS AUDIT
Reconstruct the exact R5 coefficient presentation and actual prefix dictionary. Then prove the generic finite-free norm identity directly inside this worker packet, without relying on the collided Sol checker. Only after both pieces are secure can a normalized-section theorem be formulated at the actual `J_d` scope.

PERSISTENCE DECISION
FOLLOW THROUGH. The defects invalidate shortcuts but not the preferred route. Next executable step: read the corrected-system/miner presentation and the exact R8 norm/free-cover notes at the frozen SHA, then separate abstract algebra that can be reproved from JC2-specific section claims that remain open.
