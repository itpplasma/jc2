# R16-C0 exact observed-versus-audited branch/SHA record

17 September 2026. Checkpoint 21. Repository `itpplasma/jc2`.
Previous controller checkpoint: `bd51012164073da43622d562796cf91ae9506ddb`.

## Fresh refs immediately before publication

| Ref | Observed SHA | Audit |
|---|---|---|
| `main` | `23017138b9b7b71a880e78a8e00c6c78bdd06359` | R23 terminal-synthesis/preparameter delta audited; terminal OPEN |
| `worker/r16-c0-terminal-referee-20260916` | `bd51012164073da43622d562796cf91ae9506ddb` | checkpoint 20; unchanged before checkpoint construction |
| `worker/r22-coupled-repair-luna-20260917` | `4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b` | unchanged; strict ancestor of current main |
| `worker/r22-low-digits-luna-20260917` | `961d55701526920d4316a4fbd4688de90e4dd375` | unchanged; strict ancestor of current main |
| `worker/r22-split-cluster-sol-20260917` | `c209b79407654e58c3c1cdae44de76f63ab55626` | unchanged; strict ancestor of current main |
| `worker/r22-zero-root-sol-20260917` | `e40decb0f37822121254073da448972c53ad28c6` | unchanged; strict ancestor of current main |

Current main is 20 commits ahead of checkpoint-20 observed main `18a290853931e5d507b33031a4a6d47ccb9498ad`. New mathematical files are `research/r23-frontier/01-terminal-synthesis-and-divisibility.md` and `02-preparameter-nonsplitting.md`; later commits reconcile the R23 plan/proof graph and record that all worker tips are already ancestors.

## Requested producer refs

Fresh matching-ref reads show none of the ten requested R16/R15/one-shot producer refs is live. Their last audited mathematical pins remain:

| Packet | Last audited mathematical SHA |
|---|---|
| U3 universal descent | `4124e21cec7d236416f79dc260760e45a7baed4d` |
| U4 weighted Jung | `70f8839724b1c5f1e285cb85e7a1483b29e9ddf5` |
| G1 finite-end | `908d3567363fadc37e9be13c14e543e670de2ed4` |
| D1 stable lattice/different | `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17` |
| X3 minimal Poisson | `afd41f02a629375e468125df7761e73b6d20ce49` |
| HC3 coprime Pluecker | `53d9a4fee3f39b298fac675f56ae61234c56ea70` |
| P3 finite-image attachment | `f3e71f95fe54acf27819e0e3b28585dfc9275492` |
| R15-U2 arbitrary-degree fibre | `041f533d5d13027f2395a35e04ce250125de9e8d` |
| one-shot boundary/cokernel | `22d4f70d076d5e85e0618c957a982adfb118cffd` |
| one-shot Pluecker/Newton | `7574fda5ad0636b89e988bd2ee53bc2959aa42d2` |

Supporting pins retained: R15-P1 `b91484183ef88ad999f395a528b1a02dda18b2c6`, R15-P2 `2fd3e4eb3de015eceb3ce58624512eb6134c6e3a`, R15-X1 `777467962092a1060b8e94de28f9f89c12368c`, R14-X2 `a4a52d98d2058675f488e89827dcbbd79e2d388f`, R15-HC2 `5f3e63293b7c8fababd4f3609978ca9780dfba6b`.

## New audited delta

| Item | Source | Label | Audit |
|---|---|---|---|
| simple-cluster toric residue | R23 `01-terminal-synthesis-and-divisibility.md` | INDEPENDENT-PASS | index-one branch residue is `-a_i/alpha`; polynomial exactness forces first root shift to vanish |
| arbitrary-r simple-cluster native divisibility | same | INDEPENDENT-PASS | `ord_alpha p_j>=max(0,r-floor(j/2))`; maximal squarefree even-u face forces `p1=0` |
| low rows after `p1=0` | R23 `02-preparameter-nonsplitting.md` | INDEPENDENT-PASS | `q1=0`, exact row-2 common-root relation, row-4 common-root particular |
| pre-parameter nonsplitting | same | INDEPENDENT-PASS | any split before `delta` gives a proper Hensel factor and target field degree `<r`, contradicting the reviewed degree-r orbit |
| high-degree scalar-Faber coordinate band | R23 `01` | AUTHOR-PROOF | not independently promoted; all-index triangular proof not supplied in the synthesis text |
| focused preparameter checker | R23 `preparameter-verification.json` | EXACT-COMPUTATION | 6/6 symbolic checks; no field-degree proof |
| terminal Newton transverse step | R23 `02` | OPEN | determinant/equation identified; terminal consumer absent |

No full repository gate, producer-wide suite, Lean build or formal proof was run by this referee.

OPEN
