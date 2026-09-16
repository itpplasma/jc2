# Exact observed branches and review scope

Date: 2026-09-16. Repository: itpplasma/jc2. These are sequential remote observations, not an atomic snapshot and not an assertion about unpublished local work. S1 is startup, S2 the first mid-review refresh, S3 the refresh consumed by checkpoint 2. Main was checked again before publication and remained at the listed SHA.

## Requested live heads at S3

| Role / exact branch | Observed SHA | Inspected contribution at this SHA |
|---|---|---|
| main | 9da00616268507be84b6c548bdf1ef222c43dde5 | AGENTS.md, PLAN.md, docs/proof-graph.yaml, integration note. |
| worker/r16-u3-universal-descent-20260916 | 37655a543d261b321dd391a0781c17f41e774f79 | Notes 01-03 read at unchanged parent 8e872d24a6ae9cf24128dec473e0ce15901d3a6c; compare and new note 04 read at this head. New checker/results and note 05 not independently replayed here. |
| worker/r16-u4-weighted-jung-20260916 | 60fa7d266c1745155ad8e39f1a3b3f2d62fa222b | Only 00-working-packet.md added; predictions, not a JD proof. |
| worker/r16-g1-finite-end-ramification-20260916 | 77df743d38165f0c477c46dfddce446df287be78 | Only 00-working-packet.md added; original-field rational control and planned tests, not FE. |
| worker/r16-d1-stable-lattice-different-20260916 | 316c89a1b10182bfd4990374e4d6d57e46030a6c | Only 00-working-packet.md added; no finite stable lattice or zero-different proof. |
| worker/r16-x3-minimal-poisson-counterexample-20260916 | 9da00616268507be84b6c548bdf1ef222c43dde5 | Same tree as inspected main; no new candidate. |
| worker/r16-hc3-coprime-pluecker-20260916 | 7dd4d89ef3a07e5362830f06f859e4c4885fbd45 | Only research/r16-hc3-coprime-pluecker-20260916/00-provenance.json added; explicitly no mathematical outcome. |
| worker/r16-p3-finite-image-attachment-20260916 | 5c13233a5a41872b2c26c9018941f43ed109e6d8 | Only 00-provenance-and-contract.md added; finite-image rational model, explicitly nonpolynomial. |
| worker/r15-u2-arbitrary-degree-fibre-20260916 | 041f533d5d13027f2395a35e04ce250125de9e8d | Continuation notes 01,03,05,06 read and scoped proofs reconstructed. |
| worker/oneshot-boundary-cokernel-20260916 | 22d4f70d076d5e85e0618c957a982adfb118cffd | Continuation notes 02-actual-finite-end-order and 08-all-hamiltonian-primitive-descent read; the latter's image/lift prerequisites not fully audited. |
| worker/oneshot-plucker-newton-20260916 | 7574fda5ad0636b89e988bd2ee53bc2959aa42d2 | Notes 01,02,04 and short separator script read; certificate replay and independent oracles passed. Full note 04 prerequisites not all audited. |

## Supporting frozen worker heads

| Exact branch | SHA | Scope |
|---|---|---|
| worker/r15-p1-residue-principalpart-20260916 | b91484183ef88ad999f395a528b1a02dda18b2c6 | STATUS and full note 02 read; native identity reconstructed; full imported image prerequisites not promoted. |
| worker/r15-p2-resolved-boundary-20260916 | 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a | STATUS and notes 02,03,05 read; guarded exit and inverse implications reconstructed. |
| worker/r14-x2-plane-construction-20260916 | a4a52d98d2058675f488e89827dcbbd79e2d388f | Decoder source read on this worker branch; returned blob 58f40b14422fe13c8b84d0eb1aa8a2d76e76903c; head resolved separately. |
| worker/r15-c0-terminal-duel-20260916 | 51e93e7afc81f0ff425fe56f6544ddeacbfe24f7 | Head observed; inherited review is provenance, not automatically a new C0 pass. |
| worker/r15-hc2-poisson-elimination-20260916 | 5f3e63293b7c8fababd4f3609978ca9780dfba6b | Head observed; not a new independent full HC2 review. |
| worker/r15-x1-poisson-counterexample-20260916 | 777467962092a1060b9a8e94de28f9f89c12368c | Head observed; halfspace theorem is an explicitly imported premise in the fixed-grading consumer. |
| worker/r15-x1-poisson-counterexample-ert-20260916 | 112d1d5d3cfd32d2b8bb21b2eb8451ca8b808c6d | Head observed; no new cap replay or promotion. |
| worker/r15-u1-gordian-synthesis-20260916 | 522ed2acfebb32e5758d2e306d1b3defc82b6b78 | Head observed; late quadratic/cubic statements retain their inherited author scope. |

## Observed changes during this run

S1: U3=613c8e56141456daed28cbf950e928ff42669eb9; U4=main; G1,D1,X3,HC3,P3 absent. The U3 sole addition was a 39-line contract. C0 was then created and checkpoint 1 published as 2504fb1590b43004b6c7009a75c6fedd3042a87e.

S2: U3=8e872d24a6ae9cf24128dec473e0ce15901d3a6c; U4=main; G1=main; D1=316c89a1b10182bfd4990374e4d6d57e46030a6c; X3=main; HC3=7dd4d89ef3a07e5362830f06f859e4c4885fbd45; P3 absent.

S3: exact table above. U3 notes 04-05 and checker files appeared; G1,U4,P3 published their first packets. Initial absent-branch observations are not reused as current status.

## Provenance defect, not proof defect

At main 9da00616268507be84b6c548bdf1ef222c43dde5, the graph's path research/general-pq-carry-20260911/r14/x2-plane-construction/04-native-poisson-producer.md returned 404. It exists on the X2 worker and was read there. The main integration narrative is not a substitute for retrieving a referenced file. No worker directory was silently recreated from a summary.

OPEN
