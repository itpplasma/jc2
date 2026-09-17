# R16-C0 exact observed-versus-audited branch/SHA record

Date: 2026-09-17. Checkpoint 8. Repository: `itpplasma/jc2`.
Previous preserved controller checkpoint: `ddb63071eacdfc62be91e781262de0c373500e26`.

The repository underwent a history-preserving R16 consolidation after checkpoint 7. `docs/r16-consolidation-20260917.md` states that fetched worker tips were merged and merged `worker/*` / `feature/*` refs were then deleted. Authorized ref reads confirm that the named R16 worker refs, including the controller ref, were absent before this checkpoint. The controller ref was therefore recreated from current `main` `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3`; no producer or `main` ref was changed.

## Requested producer histories

| Requested branch | Last checkpoint-7 audited SHA | Current observation | Checkpoint-8 label |
|---|---|---|---|
| `worker/r16-u3-universal-descent-20260916` | `4124e21cec7d236416f79dc260760e45a7baed4d` | ref deleted by consolidation; exact commit remains reachable from `main`, and is still the latest commit touching the U3 packet | DUPLICATE |
| `worker/r16-u4-weighted-jung-20260916` | `1ebfd33a349ff72424da97fc1e1c649aa0a4978b` | ref deleted; audited head remains in consolidated history; latest mathematical packet commit remains `70f8839724b1c5f1e285cb85e7a1483b29e9ddf5`; `1ebfd...` only repaired a proof-graph dependency | DUPLICATE |
| `worker/r16-g1-finite-end-ramification-20260916` | `908d3567363fadc37e9be13c14e543e670de2ed4` | ref deleted; exact commit remains latest G1 packet commit on `main` | DUPLICATE |
| `worker/r16-d1-stable-lattice-different-20260916` | `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17` | ref deleted; exact commit remains latest D1 packet commit on `main` | DUPLICATE |
| `worker/r16-x3-minimal-poisson-counterexample-20260916` | `afd41f02a629375e468125df7761e73b6d20ce49` | ref deleted; exact commit remains latest X3 packet commit on `main` | DUPLICATE |
| `worker/r16-hc3-coprime-pluecker-20260916` | `53d9a4fee3f39b298fac675f56ae61234c56ea70` | ref deleted; exact commit remains latest HC3 packet commit on `main` | DUPLICATE |
| `worker/r16-p3-finite-image-attachment-20260916` | `f3e71f95fe54acf27819e0e3b28585dfc9275492` | ref deleted; exact commit remains latest P3 packet commit on `main` | DUPLICATE |
| `worker/r15-u2-arbitrary-degree-fibre-20260916` | `041f533d5d13027f2395a35e04ce250125de9e8d` | consolidated history retains this as latest R15-U2 packet commit | DUPLICATE |
| `worker/oneshot-boundary-cokernel-20260916` | `22d4f70d076d5e85e0618c957a982adfb118cffd` | consolidated history retains this as latest one-shot continuation commit | DUPLICATE |
| `worker/oneshot-plucker-newton-20260916` | `7574fda5ad0636b89e988bd2ee53bc2959aa42d2` | consolidated history retains this as latest packet commit | DUPLICATE |

Supporting checkpoint-7 pins remain unchanged in consolidated history: R15-P1 `b91484183ef88ad999f395a528b1a02dda18b2c6`, R15-P2 `2fd3e4eb3de015eceb3ce58624512eb6134c6e3a`, R15-X1 `777467962092a1060b9a8e94de28f9f89c12368c`, R14-X2 `a4a52d98d2058675f488e89827dcbbd79e2d388f`, and R15-HC2 `5f3e63293b7c8fababd4f3609978ca9780dfba6b`.

## Current canonical provenance

`main` is `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3`, 362 commits ahead of checkpoint 7 with checkpoint 7 as an ancestor. The substantive R16 consolidation commit is `55b3b26721bc613be2af4153e74aff85d9aa5d85`; subsequent `aa86c8aef4d4b14b61763893fb6caae98b39973b`, `8ac721792080411aa40f419fb491323e740ed5d5`, and `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3` repair generated proof-map/status metadata. The latest commit changes only one PLAN status line and supplies no theorem.

The consolidated `PLAN.md` and `docs/proof-graph.yaml` explicitly retain `repository_status: OPEN`, `terminal_success: false`, the independently reviewed U5 reduction, and `RNS_RECTANGULAR_RESIDUAL` as the primary open frontier. No requested producer has new post-checkpoint-7 mathematics.

No mathematical checker was rerun in checkpoint 8 because there is no new requested mathematical result. Checks executed here were provenance/ref/path comparisons only. No repository-wide gate or formal build was run.

OPEN