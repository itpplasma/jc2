# R16-C0 exact observed-versus-audited branch/SHA record

17 September 2026. Checkpoint 19. Repository `itpplasma/jc2`.
Previous controller checkpoint: `9178b2ad1a919feb5287a514314cbb9d098a6c75`.

## Fresh refs immediately before publication

| Ref | Observed SHA | Audit |
|---|---|---|
| `main` | `e8aee4507fb35c8caf69ec57bce2eba7931e06cd` | R21/R22 integrated delta audited; terminal OPEN |
| `worker/r16-c0-terminal-referee-20260916` | `9178b2ad1a919feb5287a514314cbb9d098a6c75` | checkpoint 18; unchanged before checkpoint construction |
| `worker/r22-coupled-repair-luna-20260917` | `4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b` | new coupled `(2,3)` row-2 theorem audited |
| `worker/r22-low-digits-luna-20260917` | `961d55701526920d4316a4fbd4688de90e4dd375` | new associated-graded scalar-Faber support theorem audited |
| `worker/r22-split-cluster-sol-20260917` | `c209b79407654e58c3c1cdae44de76f63ab55626` | already ancestor of current main; finite-limit theorem audited |
| `worker/r22-zero-root-sol-20260917` | `e40decb0f37822121254073da448972c53ad28c6` | already ancestor of current main; zero-root theorem audited |

`main` advanced 17 commits beyond checkpoint-18 observed main `122cffd3b4d6e1a4fdcd0682ddb644d207e5ca23`. The latest two commits concern a temporary snapshot workflow and its removal, not mathematics.

## Requested producer refs

Fresh matching-ref reads show `worker/r16-*` contains only the controller; `worker/r15-*` and `worker/oneshot-*` are empty. All ten explicitly requested producer refs therefore remain absent live. Their last audited mathematical pins are unchanged and receive DUPLICATE for this delta:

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
| zero-root face exclusion | main `research/r21-zero-root-face/01-zero-root-exclusion.md` | INDEPENDENT-PASS | shared signed face is nonmonomial; signed-line specialization preserves distinct x-exponents; C has a nonzero root |
| split-subbranch finite Q-limit | main/R22 split `01-branchwise-finite-limit.md` | INDEPENDENT-PASS | exact original-fibre derivative + parameter-contact bound; no total ramification |
| target orbit degree | main/R22 split `02-target-monodromy-obstruction.md` | CONDITIONAL | internal orbit argument sound; CHAU04-T1 frame-transfer caveat not newly discharged |
| Kummer monodromy controls | same | NEGATIVE-CONTROL | exact rational Jacobian-kappa controls, simultaneous polynomiality fails |
| low D-adic quarantine | main `research/r21-low-digits/00-low-digits.md` | INDEPENDENT-PASS | exact index count |
| resonant/nonresonant F(P) shear action | main `research/r21-low-digits/01-support-restrictions.md` | INDEPENDENT-PASS | exact digit support and legal degree cap |
| universal no-sharper-rectangle claim | same | INVALID | only one candidate bidegree bound was falsified; absence of every sharper consequence is unproved |
| scalar-Faber associated-graded support | `961d5570...`, `research/r22-low-faber-support/01-associated-graded-support.md` | INDEPENDENT-PASS | exact binomial coefficient formula; modes `m>c`, `h∤m` forced zero |
| coupled `(2,3)` row-2 double vanishing | `4b3911bf...`, `research/r22-coupled-repair/01-coupled-row2-verdict.md` | INDEPENDENT-PASS | raw row-2 constant forces p1(alpha)=0; Delta then forces p1'(alpha)=0 |
| row-1 shortcut `d1=0` | same | INVALID | delta=1 permits homogeneous `d1=lambda C^2`; conclusion survives because it does not affect row-2 constant |
| repaired low-digit JSON | current main | EXACT-COMPUTATION | now 86/86 PASS; finite regression only |

No full repository gate or formal build was run by this referee.

OPEN