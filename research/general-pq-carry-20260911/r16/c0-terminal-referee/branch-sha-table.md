# R16-C0 exact observed-versus-audited branch/SHA record

Date: 2026-09-17. Checkpoint 9. Repository: `itpplasma/jc2`.
Previous controller checkpoint: `922c74c0a2a6991a517e6f8eb689f54c36cf590e`.

## Requested producer refs

The R16/R15 worker refs named by the standing review prompt remain absent after the documented consolidation. Their exact checkpoint-8 audited commits remain reachable in consolidated history and no later mathematical packet under those requested refs was observed.

| Requested packet | Last audited mathematical SHA | Current observation | Label |
|---|---|---|---|
| U3 universal descent | `4124e21cec7d236416f79dc260760e45a7baed4d` | ref absent; consolidated packet unchanged | DUPLICATE |
| U4 weighted Jung | `70f8839724b1c5f1e285cb85e7a1483b29e9ddf5` (`1ebfd33a349ff72424da97fc1e1c649aa0a4978b` branch tip was metadata repair) | ref absent; packet unchanged | DUPLICATE |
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
| `main` | `b895864b5c5b5189b9f1c0e55a553522dedbd8c9` | One commit after checkpoint-8 main; only PLAN status lines for R17 sparse CAS. DUPLICATE as mathematics. |
| controller before checkpoint 9 | `922c74c0a2a6991a517e6f8eb689f54c36cf590e` | Checkpoint 8; re-read before write. |

## New adjacent R17 continuation refs

These refs were discovered from current live refs/PLAN and directly continue checkpoint-8 open nodes; they are audited as new repository work, not substituted retroactively for the deleted requested branches.

| Branch | Observed/audited SHA | Result scope |
|---|---|---|
| `worker/r17-astra-terminal-synthesis-20260917` | `c7b5936fe66879c9f5bb8be32f7290d38776475a` | INDEPENDENT-PASS: Wronskian gap; one-block cyclic termination; cyclic multi-row automorphism classification; rational one-block classification/gluing. Terminal OPEN. |
| `worker/r17-arbitrary-rank-last-row-20260917` | `f7847086c1bced4256bab30366d9df0bdf971b2e` | INDEPENDENT-PASS: whole-cluster `yF(yL(xy))+D(x)` no-mate theorem. NEGATIVE-CONTROL: arbitrary mixed remainder need not be critical. Terminal OPEN. |
| `worker/r17-rns-terminal-solver-20260917` | `33fc0c55acf2032217619ddd3f0a7e680143f7c7` | INDEPENDENT-PASS: <=3 lower-monomial component exclusion; complete edge/first-two-row constraints. EXACT-COMPUTATION: bounded module certificates. Terminal OPEN. |
| `worker/r17-constructive-counterexample-20260917` | `190f2384a92868d7dea15e771c042b59792f03d8` | INDEPENDENT-PASS: four-chain RNS obstruction. AUTHOR-PROOF: multiplicity-four Poisson first-root exclusion. No actual pair. |
| `worker/r17-rns-cas-union-20260917` | `cf5c8e3b2774c1e473e03100f7a6f15fee3b6a95` | DUPLICATE/EXACT-COMPUTATION: replay/integration of RNS terminal evidence; no stronger universal theorem audited. |
| `worker/r17-conductor-gluing-20260917` | `8e937851b1a7b1d32459a65ddb6ada155bdd065e` | OPEN: working packet/predictions only. |

No current R17 packet claims terminal PROOF or COUNTEREXAMPLE. No full repository gate was executed by this referee checkpoint.

OPEN