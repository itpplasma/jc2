# R16-C0 exact observed-versus-audited branch/SHA record

17 September 2026. Checkpoint 20. Repository `itpplasma/jc2`.
Previous controller checkpoint: `cd6c98db69fcdcb1e460f78c2109544686dfd12a`.

## Fresh refs immediately before publication

| Ref | Observed SHA | Audit |
|---|---|---|
| `main` | `18a290853931e5d507b33031a4a6d47ccb9498ad` | R23 reconciliation audited; terminal OPEN |
| `worker/r16-c0-terminal-referee-20260916` | `cd6c98db69fcdcb1e460f78c2109544686dfd12a` | checkpoint 19; unchanged immediately before checkpoint construction |
| `worker/r22-coupled-repair-luna-20260917` | `4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b` | unchanged from checkpoint 19; R23 publishes proof-scope repair |
| `worker/r22-low-digits-luna-20260917` | `961d55701526920d4316a4fbd4688de90e4dd375` | unchanged from checkpoint 19; R23 corrects associated-graded interpretation |
| `worker/r22-split-cluster-sol-20260917` | `c209b79407654e58c3c1cdae44de76f63ab55626` | unchanged; R23 discharges Chau frame caveat |
| `worker/r22-zero-root-sol-20260917` | `e40decb0f37822121254073da448972c53ad28c6` | unchanged; DUPLICATE for this delta |

Current main is five commits ahead of checkpoint-19 observed main `e8aee4507fb35c8caf69ec57bce2eba7931e06cd`. Commit `18a290853931e5d507b33031a4a6d47ccb9498ad` selectively integrates the unique coupled and low-Faber worker commits and publishes `research/r23-frontier/00-branch-ingest-review.md`, including the Chau adapter and two hostile scope repairs.

## Requested producer refs

Fresh matching-ref reads show `worker/r16-*` contains only the controller and R22 workers listed above; none of the ten named R16/R15/one-shot producer refs is live. Their last audited mathematical pins remain:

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

Supporting pins retained: R15-P1 `b91484183ef88ad999f395a528b1a02dda18b2c6`, R15-P2 `2fd3e4eb3de015eceb3ce58624512eb6134c6e3a`, R15-X1 `777467962092a1060b9a8e94de28f9f89c12368c`, R14-X2 `a4a52d98d2058675f488e89827dcbbd79e2d388f`, R15-HC2 `5f3e63293b7c8fababd4f3609978ca9780dfba6b`.

## New audited delta

| Item | Source | Label | Audit |
|---|---|---|---|
| R23 integration of existing R22 packets | main `18a29085...` | DUPLICATE | history/provenance integration itself is not new mathematics |
| Chau RNS frame adapter | `research/r23-frontier/00-branch-ingest-review.md` | INDEPENDENT-PASS | linear determinant-one shear makes both components monic with `deg=deg_Y`; CHAU04-T1 applies literally |
| simple-root target orbit/index-one classification | same | INDEPENDENT-PASS | normalization coordinate degrees retain `(r,s)` factor; `ell<=r` forces `ell=r`; ramified source subbranch would repeat a target value |
| coupled `(2,3)` double vanishing, repaired | same | INDEPENDENT-PASS | scope `B-A=1`, simple root; row 2 gives p1=0 and cluster trace supplies the degenerate Delta=0 step |
| checkpoint-19 reuse of old Delta relation | same | INVALID | old derivation assumed p1(alpha)!=0; cannot be applied after p1(alpha)=0 |
| Faber leading-index theorem + dimension bound | same + `research/r22-low-faber-support/01-associated-graded-support.md` | INDEPENDENT-PASS | associated-graded support restriction is correct |
| checkpoint-19 coefficientwise Faber forced-zero claim | same | INVALID | higher Faber modes can contribute lower homogeneous layers; no triangular elimination theorem supplied |
| R23 exact scoped replays | same | EXACT-COMPUTATION | coupled 22; split 4741+79; Faber 26+28+28; ingest 474 |

No full repository gate, Lean build or formal proof was run by this referee.

OPEN