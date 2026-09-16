# R16-C0 exact observed branches and inspected scope

Date: 2026-09-16. Checkpoint 6. Repository: `itpplasma/jc2`.

The table separates latest authorized remote observations from mathematics actually audited. Observations are sequential reads, not an atomic repository freeze.

## Requested branches

| Exact branch | Latest observed full SHA | Checkpoint-6 audit scope |
|---|---|---|
| `worker/r16-u3-universal-descent-20260916` | `4124e21cec7d236416f79dc260760e45a7baed4d` | **New.** Compared against checkpoint-5 pin `e7eb4cdb0dbf55b4b3d97c112f8ac70c8888a803`: exactly one commit, adding only `03-legal-descent.md`. Blob `23821ae2d6779528acfba14dfef8e376a581f580` read completely; Theorem PW independently reconstructed and exact controls independently sampled. |
| `worker/r16-u4-weighted-jung-20260916` | `1ebfd33a349ff72424da97fc1e1c649aa0a4978b` | Unchanged from checkpoint 5; prior exact audit retained. |
| `worker/r16-g1-finite-end-ramification-20260916` | `908d3567363fadc37e9be13c14e543e670de2ed4` | Unchanged from checkpoint 5; prior exact audit retained. |
| `worker/r16-d1-stable-lattice-different-20260916` | `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17` | Unchanged from checkpoint 5; prior exact audit retained. |
| `worker/r16-x3-minimal-poisson-counterexample-20260916` | `afd41f02a629375e468125df7761e73b6d20ce49` | Unchanged from checkpoint 5; prior exact audit retained. |
| `worker/r16-hc3-coprime-pluecker-20260916` | `53d9a4fee3f39b298fac675f56ae61234c56ea70` | Unchanged from checkpoint 5; prior exact audit retained. |
| `worker/r16-p3-finite-image-attachment-20260916` | `f3e71f95fe54acf27819e0e3b28585dfc9275492` | Unchanged from checkpoint 5; prior exact audit retained. |
| `worker/r15-u2-arbitrary-degree-fibre-20260916` | `041f533d5d13027f2395a35e04ce250125de9e8d` | Rechecked unchanged. |
| `worker/oneshot-boundary-cokernel-20260916` | `22d4f70d076d5e85e0618c957a982adfb118cffd` | Rechecked unchanged. |
| `worker/oneshot-plucker-newton-20260916` | `7574fda5ad0636b89e988bd2ee53bc2959aa42d2` | Rechecked unchanged. |

## Supporting exact inputs

| Branch / ref | Full SHA | Checkpoint-6 use |
|---|---|---|
| `main` | `9da00616268507be84b6c548bdf1ef222c43dde5` | Rechecked unchanged; not written. |
| `worker/r15-p1-residue-principalpart-20260916` | `b91484183ef88ad999f395a528b1a02dda18b2c6` | Unchanged; no new U3 PW dependency. |
| `worker/r15-p2-resolved-boundary-20260916` | `2fd3e4eb3de015eceb3ce58624512eb6134c6e3a` | Unchanged; P2 selected finite-image and `c_E>=2` guards remain in force. |
| `worker/r15-x1-poisson-counterexample-20260916` | `777467962092a1060b9a8e94de28f9f89c12368c` | Unchanged; theorem W remains at checkpoint-5 audited scope. |
| `worker/r14-x2-plane-construction-20260916` | `a4a52d98d2058675f488e89827dcbbd79e2d388f` | Unchanged; no new decoder claim. |
| `worker/r15-hc2-poisson-elimination-20260916` | `5f3e63293b7c8fababd4f3609978ca9780dfba6b` | Unchanged; no new HC2-dependent claim. |

## Exact delta from checkpoint 5

Controller baseline: `ed6cd17554350afa3a66f7656801daa6dca8134a`.

Producer delta:

    e7eb4cdb0dbf55b4b3d97c112f8ac70c8888a803
      -> 4124e21cec7d236416f79dc260760e45a7baed4d

GitHub compare reports `ahead_by=1`, `behind_by=0`, with only

    research/general-pq-carry-20260911/r16/u3-universal-descent/03-legal-descent.md

added. The commit is `4124e21cec7d236416f79dc260760e45a7baed4d`, message `R16-U3: prove positive-weight cancellation lowers ordinary degree`.

## Audited effect

The new theorem does not provide universal positive divisibility or universal coverage. It does remove a distinct termination obligation for target-only descent whose weight may vary through the strictly positive quadrant: once each legal step has `in_omega(Q)=c in_omega(P)^m` (or its symmetric form), ordinary `deg(P)+deg(Q)` strictly decreases. Source-changing iterations remain outside this invariant.

Independent exact regression performed in this checkpoint: 20 exact tame automorphism controls built from three elementary triangular compositions; all `1<=a,b<=4`; 207 exact power-relation cancellations; zero failures of total-degree decrease. This supplements rather than replaces the proof reconstruction.

No producer, main or sibling ref was written during the audit phase. The controller branch is the only intended write target.

OPEN
