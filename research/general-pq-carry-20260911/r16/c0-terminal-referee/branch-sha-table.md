# R16-C0 exact observed-versus-audited branch/SHA record

17 September 2026. Checkpoint 17. Repository `itpplasma/jc2`.
Previous controller checkpoint: `81a719672f0d3a03a98e841463a299eb6b8a818e`.

## Fresh refs immediately before publication

| Ref | Observed SHA | Audit |
|---|---|---|
| `main` | `e262301b6d0c5362bbb776b189bbce4ae1033252` | R20 wave audited; no terminal claim |
| previous controller commit | `81a719672f0d3a03a98e841463a299eb6b8a818e` | checkpoint 16; ref itself had been retired |
| `worker/r17-repeated-face-global-closer-20260917` | `a40b65e7c684c19ae20433fa52d66d2447d4c82f` | new torsion isomorphism and resonant gauge audited |
| `worker/r20-approxroot-faber-terminal-20260917` | `43026cc822f7212951bed7381178c4ee8a846c98` | corrected all-rank D-adic/Faber packet independently audited |

The controller ref was absent from the fresh worker collection because main had retired it after integrating checkpoints 14-15. Checkpoint 16 remains a valid commit but is not on current main. Checkpoint 17 preserves both histories by taking current main and checkpoint 16 as parents; no producer or main ref is written.

## Requested producer refs

All ten explicitly requested refs are absent as live refs. Their last audited mathematical pins remain unchanged and receive DUPLICATE for this delta:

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

## New audited exact files

- main `research/r20-compositeness/00-top-equation.md`: INVALID product-rule factor, superseded by live R20 worker.
- main `research/r20-residue-ab/00-branch-expansion.md`, `01-coefficient-formula.md`, `02-verdict.md`: INDEPENDENT-PASS at the stated narrow A<B scope.
- main `research/r20-dicritical/00-branch-construction.md`, `01-degrees-and-comparison.md`, `02-verdict.md`: CONDITIONAL on H-gen; split clusters OPEN.
- main `research/r20-kaliman-transfer/02-verdict.md`: INVALID unrestricted transfer, exact automorphism falsifier.
- repeated-face `reconstruction-20260917/06-cross-branch-torsion-composition.md`: INDEPENDENT-PASS module isomorphism.
- repeated-face `reconstruction-20260917/08-high-channel-gauge-and-exact-gap.md`: INDEPENDENT-PASS resonant target gauge.
- R20 live `research/r20/approxroot-faber-terminal/01-canonical-d-adic-jacobian.md`, `02-faber-equivalence.md`: INDEPENDENT-PASS.

No full repository gate or formal build was run by this referee.

OPEN
