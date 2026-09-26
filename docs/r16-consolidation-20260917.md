# R16 branch consolidation — 17 September 2026

This checkpoint consolidates the fetched research branches into the controller
history before branch cleanup. The controller worktree was based on the then
current `origin/main` and merged every fetched `origin/worker/*` tip that was
not already an ancestor. The merged histories retain the individual research
packets, exact scripts, transcripts and machine-readable results; central
dashboard conflicts were resolved in favour of the unified `PLAN.md` and
`docs/proof-graph.yaml`, which were then updated for the R16 frontier.

The overnight structural result is recorded at its exact scope: R16-U5 and
R16-C0 independently support the positive-fan reduction and the rectangular
residual equation (RNS). RNS remains OPEN. The square-free marked `(2,3)` C0
result is also recorded as an independently checked scoped exclusion. Neither
result is promoted to an unrestricted JC2 proof, and no counterexample was
found.

The promising branch named “R5” in the handoff had no corresponding remote
ref; the matching fetched branch is `worker/r16-u5-positive-weight-cancellation-20260916`,
recorded as R16-U5 in the dashboard.

The proof-map generator was made deterministic when Graphviz or the TeX
toolchain is absent: YAML-derived validation and textual map generation still
run, while LaTeX compilation is reported as an environment limitation.

After this checkpoint is pushed to `main`, merged `worker/*` and `feature/*`
branches are deleted. The protected `max` lane is retained because it is the
separate Lean/formalization lane named by the repository contract.
