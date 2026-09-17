# R17 arbitrary-rank original-fibre / last-row worker

Base: current main fetched at startup, `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3` (17 September 2026). Work branch: `worker/r17-arbitrary-rank-last-row-20260917`. No historical worker branch was searched. All reads are from this pinned main. Main and sibling refs are not to be changed.

Terminal contract: unrestricted JC2 over C with four polynomial inverse identities, or an exact polynomial Keller counterexample. Current verdict: OPEN. Scoped new results require independent review.

## Mathematical inputs

Authoritative dashboard and graph: `PLAN.md`, `docs/proof-graph.yaml`. U2 connection: `research/general-pq-carry-20260911/r15/u2-arbitrary-degree-fibre/01-generic-fibre-connection.md`. Nonmonic cubic: same directory, `10-nonmonic-cubic-last-row.md`. Continuation: `05-all-power-one-unsaturated-row.md` (BP) and `06-arbitrary-repeated-block-critical-theorem.md` (RB). These are AUTHOR-PROOF inputs, not a new independent promotion. The worker will not repeat fixed-degree classifications.

## Recorded experiments, before execution

E1 — Whole-mate characteristic determinant. For monic `f=P(x,Y)-p`, let `R(x,p,z)=Norm(z-Q)` in the original rank-d algebra. Predict an exact determinant transport identity from `dQ/dx=-kappa/P_y`; compare the power-basis index/discriminant with the norm of `R_x`. Success produces a single object retaining all channels, not degree one by itself. Test polynomial automorphisms and rational primitives, and explicitly check whether a nonunit index can be eliminated rather than assumed absent.

E2 — Trace cancellation at repeated clusters. For a parameter-affine monic model `F(t,W)-p H(t)` with several repeated roots at `t=0`, individual `Q*theta_j` may have poles in rank >3. Test the SUM over every conjugate branch, rather than assuming each summand integral. Start with an arbitrary-multiplicity binomial cluster and then allow independent clusters and lower t-deformations. A positive calculation must be promoted by a symbolic local proof and must retain the polynomial-in-p condition; rational/formal primitives do not certify global polynomial origin.

E3 — Isolated-row bridge. Compare any surviving cluster obstruction literally with BP's divisibility hypotheses. A multi-row Newton initial polynomial is not a binomial unless proved so; repeated roots are not to be discarded. If the new invariant leaves coupled channels, record exactly which ones instead of invoking BP without its guards.

All experiments are discovery/calibration only. No bounded computation establishes arbitrary-rank closure. This file is an initial checkpoint; results and any failed conjectures will be recorded in subsequent notes.
