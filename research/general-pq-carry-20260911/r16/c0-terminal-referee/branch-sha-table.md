# R16-C0 exact observed-versus-audited branch/SHA record

Date: 2026-09-17. Checkpoint 7. Repository: `itpplasma/jc2`.
Previous controller checkpoint: `ac3fb702850ee72de56b0bdd9f344ddfc7868883`.

Observations are sequential authorized GitHub reads, not an atomic repository freeze.

## Requested producer branches

| Exact branch | Latest observed SHA | Checkpoint-7 audit status |
|---|---|---|
| `worker/r16-u3-universal-descent-20260916` | `4124e21cec7d236416f79dc260760e45a7baed4d` | Unchanged from checkpoint 6; prior INDEPENDENT-PASS PW audit retained. |
| `worker/r16-u4-weighted-jung-20260916` | `1ebfd33a349ff72424da97fc1e1c649aa0a4978b` | Unchanged from checkpoint 6. |
| `worker/r16-g1-finite-end-ramification-20260916` | `908d3567363fadc37e9be13c14e543e670de2ed4` | Unchanged from checkpoint 6. |
| `worker/r16-d1-stable-lattice-different-20260916` | `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17` | Unchanged from checkpoint 6. |
| `worker/r16-x3-minimal-poisson-counterexample-20260916` | `afd41f02a629375e468125df7761e73b6d20ce49` | Unchanged from checkpoint 6. |
| `worker/r16-hc3-coprime-pluecker-20260916` | `53d9a4fee3f39b298fac675f56ae61234c56ea70` | Unchanged from checkpoint 6. |
| `worker/r16-p3-finite-image-attachment-20260916` | `f3e71f95fe54acf27819e0e3b28585dfc9275492` | Unchanged from checkpoint 6. |
| `worker/r15-u2-arbitrary-degree-fibre-20260916` | `041f533d5d13027f2395a35e04ce250125de9e8d` | Unchanged. |
| `worker/oneshot-boundary-cokernel-20260916` | `22d4f70d076d5e85e0618c957a982adfb118cffd` | Unchanged. |
| `worker/oneshot-plucker-newton-20260916` | `7574fda5ad0636b89e988bd2ee53bc2959aa42d2` | Unchanged. |

## Supporting exact inputs

| Branch/ref | Latest observed SHA | Use |
|---|---|---|
| `worker/r15-p1-residue-principalpart-20260916` | `b91484183ef88ad999f395a528b1a02dda18b2c6` | Unchanged; G1/P1 scope retained. |
| `worker/r15-p2-resolved-boundary-20260916` | `2fd3e4eb3de015eceb3ce58624512eb6134c6e3a` | Unchanged; selected finite-image and `c_E>=2` guards retained. |
| `worker/r15-x1-poisson-counterexample-20260916` | `777467962092a1060b9a8e94de28f9f89c12368c` | Unchanged; halfspace theorem retained at audited scope. |
| `worker/r14-x2-plane-construction-20260916` | `a4a52d98d2058675f488e89827dcbbd79e2d388f` | Prior decoder audit retained; no new X3 pair. |
| `worker/r15-hc2-poisson-elimination-20260916` | `5f3e63293b7c8fababd4f3609978ca9780dfba6b` | Unchanged. |

## Material provenance changes beyond the frozen requested list

| Branch/ref | Latest observed SHA | Audited scope |
|---|---|---|
| `main` | `1e72d05626576b0cdf9a91815dee31803e9c803c` | Advanced one commit from checkpoint-6 main `9da006...`; only two PLAN lines assigning a bounded cubic highest-row audit. No theorem promotion. |
| `worker/r16-u5-positive-weight-cancellation-20260916` | `c41e72f079b67e90e7397ef42b6a97731115baec` | New adjacent terminal lane. Decisive notes `01`, `02`, `04`, `05`, `06`, `07`, `09` read. Positive-cancellation/degree-divisibility equivalence, fan-root gluing, radial certificate, guarded source shear, rectangular reduction and conditional four-inverse consumer independently reconstructed. Universal RNS remains OPEN. |
| `worker/oneshot-marked-ramification-20260916` | `4e9c1bfc0beec02d30c1c3f14ffeded3f65d8566` | Supplementary surface lane. Notes `01` and `03` read at exact pin. Square-free maximal-(2,3) exclusion for `deg T>=3` independently reconstructed; original two-root Chebyshev sector remains OPEN. |

## Exact comparison baseline

Checkpoint 6 already audited every explicitly requested producer at the exact SHAs above. Therefore there is no requested-branch mathematical delta in checkpoint 7. The new review exists because of the main provenance change and the directly relevant new U5 / marked-ramification publications.

Independent exact referee execution in checkpoint 7: 41 SymPy assertions, all passing. These comprise 30 unequal-root U5 certificates, five concrete RNS bilinear identities, one marked-tail syzygy, and five repeated-root valuation calibrations. Author-side U5 reports 636 exact assertions and marked-ramification reports 601; those full producer suites were not replayed here.

No main, producer or sibling ref is written by this checkpoint.

OPEN