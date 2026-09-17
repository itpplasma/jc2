# R16-C0 exact observed-versus-audited branch/SHA record

17 September 2026. Checkpoint 18. Repository `itpplasma/jc2`.
Previous controller checkpoint: `3cc3c5d1d1094a892306033abe48f012cf65eba9`.

## Fresh refs immediately before publication

| Ref | Observed SHA | Audit |
|---|---|---|
| `main` | `122cffd3b4d6e1a4fdcd0682ddb644d207e5ca23` | R21 delta audited; terminal OPEN |
| `worker/*` collection | empty | all producer/controller worker refs had been retired before this checkpoint |
| previous controller checkpoint | `3cc3c5d1d1094a892306033abe48f012cf65eba9` | checkpoint 17; already integrated into current main |

The assigned controller ref was recreated non-forcibly from current main after a fresh empty worker-ref check. No main or sibling ref was written.

## Requested producer refs

All ten explicitly requested refs remain absent live. Their last audited mathematical pins remain unchanged and receive DUPLICATE for this delta:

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

## New audited published delta after checkpoint 17

| Published item | SHA / path | Label | Audit |
|---|---|---|---|
| Faber tension resolution | `122cffd3b4d6e1a4fdcd0682ddb644d207e5ca23`, `research/r21-faber-tension/01-resolution.md` | DUPLICATE | Same substantive theorem and same product-rule repair already independently passed at checkpoint 17. |
| GGV slope-one collision | `0687784909931cc8b57f6ad59df4997195e20706`, `research/r21-ggv-lowerside/01-collision-verdict.md` | INDEPENDENT-PASS | Primary arXiv Cor. 1.6 checked; bare slope-one exclusion is prior art. |
| Zero-root face gap | `ecef0d76112f49bdac91d33fe07ee03477e4aa19` | INDEPENDENT-PASS | R20 dicritical theorem has an explicit nonzero-root antecedent and says nothing when C is a pure monomial. |
| Reverse A_f first layer | `982841cf934ff6d2decffa25498d23309f745228` | EXACT-COMPUTATION | One `(72,108)` corner, one M and selected perturbations only. |
| Low-digit artifact | `research/r21-low-digits/verification.json` on main | INVALID | Published FAIL disagrees with the current script's tautological r=1 check; not accepted as current-script evidence. |

No full repository gate or formal build was run by this referee.

OPEN