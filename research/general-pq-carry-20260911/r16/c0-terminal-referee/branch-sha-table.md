# R16-C0 exact observed-versus-audited branch/SHA record

Date: 2026-09-17. Checkpoint 10. Repository: `itpplasma/jc2`.
Previous controller checkpoint: `2d86a578f36cc56203a8fa6fe74e14ca48d5281b`.

## Requested producer refs

The R16/R15 worker refs named by the standing review prompt remain absent after consolidation. Their exact checkpoint-9 audited mathematical commits remain reachable in consolidated history; no later packet was observed under those requested refs.

| Requested packet | Last audited mathematical SHA | Current observation | Label |
|---|---|---|---|
| U3 universal descent | `4124e21cec7d236416f79dc260760e45a7baed4d` | ref absent; consolidated packet unchanged | DUPLICATE |
| U4 weighted Jung | `70f8839724b1c5f1e285cb85e7a1483b29e9ddf5` | ref absent; packet unchanged | DUPLICATE |
| G1 finite-end | `908d3567363fadc37e9be13c14e543e670de2ed4` | ref absent; packet unchanged | DUPLICATE |
| D1 stable lattice/different | `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17` | ref absent; packet unchanged | DUPLICATE |
| X3 minimal Poisson | `afd41f02a629375e468125df7761e73b6d20ce49` | ref absent; packet unchanged | DUPLICATE |
| HC3 coprime Pluecker | `53d9a4fee3f39b298fac675f56ae61234c56ea70` | ref absent; packet unchanged | DUPLICATE |
| P3 finite-image attachment | `f3e71f95fe54acf27819e0e3b28585dfc9275492` | ref absent; packet unchanged | DUPLICATE |
| R15-U2 | `041f533d5d13027f2395a35e04ce250125de9e8d` | ref absent; integrated packet unchanged | DUPLICATE |
| one-shot boundary/cokernel | `22d4f70d076d5e85e0618c957a982adfb118cffd` | ref absent; integrated packet unchanged | DUPLICATE |
| one-shot Pluecker/Newton | `7574fda5ad0636b89e988bd2ee53bc2959aa42d2` | ref absent; integrated packet unchanged | DUPLICATE |

Supporting pins remain R15-P1 `b91484183ef88ad999f395a528b1a02dda18b2c6`, R15-P2 `2fd3e4eb3de015eceb3ce58624512eb6134c6e3a`, R15-X1 `777467962092a1060b9a8e94de28f9f89c12368c`, R14-X2 `a4a52d98d2058675f488e89827dcbbd79e2d388f`, and R15-HC2 `5f3e63293b7c8fababd4f3609978ca9780dfba6b`.

## Central refs

| Ref | Observed SHA | Audit |
|---|---|---|
| `main` | `1652dbe5a0feb653b4c9e5f14bfae667b59b0618` | Two commits after checkpoint-9 main; only `PLAN.md` status additions. DUPLICATE as mathematics. |
| controller before checkpoint 10 | `2d86a578f36cc56203a8fa6fe74e14ca48d5281b` | Checkpoint 9, re-read immediately before write. |

## Live R17 continuations

| Branch | Checkpoint-9 audited SHA | Current observed/audited SHA | Review delta |
|---|---|---|---|
| `worker/r17-astra-terminal-synthesis-20260917` | `c7b5936fe66879c9f5bb8be32f7290d38776475a` | `c7b5936fe66879c9f5bb8be32f7290d38776475a` | DUPLICATE |
| `worker/r17-arbitrary-rank-last-row-20260917` | `f7847086c1bced4256bab30366d9df0bdf971b2e` | `f7847086c1bced4256bab30366d9df0bdf971b2e` | DUPLICATE |
| `worker/r17-constructive-counterexample-20260917` | `190f2384a92868d7dea15e771c042b59792f03d8` | `190f2384a92868d7dea15e771c042b59792f03d8` | DUPLICATE |
| `worker/r17-rns-terminal-solver-20260917` | `33fc0c55acf2032217619ddd3f0a7e680143f7c7` | `18f965dfb5e91c4140352bda4cb0d0b23cf378de` | INDEPENDENT-PASS: all-row recurrence, `(2,3)` `a|p1`, two-edge monomial theorem, first mixed-face simple-root exclusion. CONDITIONAL: RNS-to-U5 terminal consumer. |
| `worker/r17-repeated-root-valuation-tower-20260917` | not present in checkpoint 9 | `2b96bc8e4d1702896e8cd4ad278b958901792364` | INDEPENDENT-PASS: all-k recurrence/constant-row multiplicity classifier. NEGATIVE-CONTROL: repeated endpoint solutions survive one edge. |
| `worker/r17-conductor-gluing-20260917` | `8e937851b1a7b1d32459a65ddb6ada155bdd065e` | `69a62303497473066bd48488355fa931e1662de9` | INDEPENDENT-PASS: exact conductor/Jacobian/resultant/local branch identities. NEGATIVE-CONTROL: symplectic local sheets can glue nonnormally. |
| `worker/r17-rns-cas-union-20260917` | `cf5c8e3b2774c1e473e03100f7a6f15fee3b6a95` | `1c9a5d30437332cea6e5048beefbb5b3ebbb0384` | EXACT-COMPUTATION: enlarged four-/five-term finite support campaigns; no universal promotion. |

No live R17 branch supplies terminal PROOF or COUNTEREXAMPLE. No repository-wide gate or formal build was executed by this referee checkpoint.

OPEN