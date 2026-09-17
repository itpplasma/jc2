# R16-C0 exact observed-versus-audited branch/SHA record

Date: 2026-09-17. Checkpoint 11. Repository: `itpplasma/jc2`.
Previous controller checkpoint: `2f97a97d2c55dae817c81f702159758c4c34e442`.

## Requested producer refs

Fresh branch searches show: `worker/r16` contains only the controller; `worker/r15` and `worker/oneshot` contain no branches. The requested producer refs therefore remain absent after consolidation. Their last audited mathematical commits are unchanged:

| Requested packet | Last audited mathematical SHA | Current observation | Label |
|---|---|---|---|
| U3 universal descent | `4124e21cec7d236416f79dc260760e45a7baed4d` | ref absent; integrated packet unchanged | DUPLICATE |
| U4 weighted Jung | `70f8839724b1c5f1e285cb85e7a1483b29e9ddf5` | ref absent; integrated packet unchanged | DUPLICATE |
| G1 finite-end | `908d3567363fadc37e9be13c14e543e670de2ed4` | ref absent; integrated packet unchanged | DUPLICATE |
| D1 stable lattice/different | `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17` | ref absent; integrated packet unchanged | DUPLICATE |
| X3 minimal Poisson | `afd41f02a629375e468125df7761e73b6d20ce49` | ref absent; integrated packet unchanged | DUPLICATE |
| HC3 coprime Pluecker | `53d9a4fee3f39b298fac675f56ae61234c56ea70` | ref absent; integrated packet unchanged | DUPLICATE |
| P3 finite-image attachment | `f3e71f95fe54acf27819e0e3b28585dfc9275492` | ref absent; integrated packet unchanged | DUPLICATE |
| R15-U2 | `041f533d5d13027f2395a35e04ce250125de9e8d` | ref absent; integrated packet unchanged | DUPLICATE |
| one-shot boundary/cokernel | `22d4f70d076d5e85e0618c957a982adfb118cffd` | ref absent; integrated packet unchanged | DUPLICATE |
| one-shot Pluecker/Newton | `7574fda5ad0636b89e988bd2ee53bc2959aa42d2` | ref absent; integrated packet unchanged | DUPLICATE |

Supporting pins remain R15-P1 `b91484183ef88ad999f395a528b1a02dda18b2c6`, R15-P2 `2fd3e4eb3de015eceb3ce58624512eb6134c6e3a`, R15-X1 `777467962092a1060b9a8e94de28f9f89c12368c`, R14-X2 `a4a52d98d2058675f488e89827dcbbd79e2d388f`, and R15-HC2 `5f3e63293b7c8fababd4f3609978ca9780dfba6b`.

## Central refs

| Ref | Observed SHA | Audit |
|---|---|---|
| `main` | `9f2bc7bae8490edadc33cdc697a5e70f544e4361` | One commit after checkpoint-10 main; only PLAN provenance for exhaustive finite-certificate replay. DUPLICATE as mathematics. |
| controller before checkpoint 11 | `2f97a97d2c55dae817c81f702159758c4c34e442` | Checkpoint 10; re-read immediately before creating this checkpoint. |

## Live R17 continuations

| Branch | Checkpoint-10 audited SHA | Current observed/audited SHA | Review delta |
|---|---|---|---|
| `worker/r17-astra-terminal-synthesis-20260917` | `c7b5936fe66879c9f5bb8be32f7290d38776475a` | `c7b5936fe66879c9f5bb8be32f7290d38776475a` | DUPLICATE |
| `worker/r17-arbitrary-rank-last-row-20260917` | `f7847086c1bced4256bab30366d9df0bdf971b2e` | `f7847086c1bced4256bab30366d9df0bdf971b2e` | DUPLICATE |
| `worker/r17-constructive-counterexample-20260917` | `190f2384a92868d7dea15e771c042b59792f03d8` | `190f2384a92868d7dea15e771c042b59792f03d8` | DUPLICATE |
| `worker/r17-rns-terminal-solver-20260917` | `18f965dfb5e91c4140352bda4cb0d0b23cf378de` | `18f965dfb5e91c4140352bda4cb0d0b23cf378de` | DUPLICATE |
| `worker/r17-conductor-gluing-20260917` | `69a62303497473066bd48488355fa931e1662de9` | `69a62303497473066bd48488355fa931e1662de9` | DUPLICATE |
| `worker/r17-repeated-root-valuation-tower-20260917` | `2b96bc8e4d1702896e8cd4ad278b958901792364` | `96650b1933fd3a7a87ef887f8d83929e9629369f` | INDEPENDENT-PASS: all-row native half-divisibility `a^r|p1^2`; r=2 gives `a|p1` for all coprime s. |
| `worker/r17-repeated-face-global-closer-20260917` | not present in checkpoint 10 | `3a8a69a6717fdd56c1ee0860738bc96724d69445` | INDEPENDENT-PASS: shared first signed face is `H_E^r,H_E^s`; normal-cofactor rigidity forbids literal Keller-preserving stripping. Latest collision-control file is preregistration only (OPEN). |
| `worker/r17-rns-cas-union-20260917` | `1c9a5d30437332cea6e5048beefbb5b3ebbb0384` | `3c087fa484768899692488f0e2b5db06a9870959` | EXACT-COMPUTATION: aggregate exhaustive replay of all 1005 committed finite certificates; no universal promotion. |

No observed branch supplies terminal PROOF or COUNTEREXAMPLE. No repository-wide gate or formal build was executed by checkpoint 11.

OPEN