# R16-U3 universal descent: completed worker packet

Date: 2026-09-16. Author: GPT-6 Astra Pro. Independent review pending.
Branch: worker/r16-u3-universal-descent-20260916.
Terminal verdict: OPEN. This is a worker handoff, not a replacement for PLAN.md.

## Startup and provenance

Queried the full remote branch collection through the authorized GitHub connector. No R16 branch existed in that returned snapshot. Created only the assigned branch from main 9da00616268507be84b6c548bdf1ef222c43dde5. Comparison confirmed that main descends from 660359778a8a136cfa816317550827701eac6e66 by one status commit; main was rechecked unchanged before the mathematical checkpoint.

Actual returned startup heads:

- main: 9da00616268507be84b6c548bdf1ef222c43dde5
- R15 C0: 51e93e7afc81f0ff425fe56f6544ddeacbfe24f7
- R15 HC2: 5f3e63293b7c8fababd4f3609978ca9780dfba6b
- R15 P1: b91484183ef88ad999f395a528b1a02dda18b2c6
- R15 P2: 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a
- R15 U1: 522ed2acfebb32e5758d2e306d1b3defc82b6b78
- R15 U2: 041f533d5d13027f2395a35e04ce250125de9e8d
- R15 X1 theory: 777467962092a1060b9a8e94de28f9f89c12368c
- R15 X1 ERT: 112d1d5d3cfd32d2b8bb21b2eb8451ca8b808c6d
- one-shot boundary/cokernel: 22d4f70d076d5e85e0618c957a982adfb118cffd
- one-shot Pluecker/Newton: 7574fda5ad0636b89e988bd2ee53bc2959aa42d2

Read AGENTS.md, main PLAN.md, all U2 continuation mathematical notes 00-06, X1's unbounded weight theorem, HC2's mixed dual producer, the boundary packet's exact finite-end formula and all-Hamiltonian primitive descent, and the Pluecker/Newton packet's preparameter theorem, exact (2,3) prefix and marked nodal-pencil theorem. All imported author proofs retain their reviewed scopes. This was not a full replay of all branch code or independent review of every imported theorem.

## Working contract and outcome

TERMINAL CLAIM: unrestricted JC2 with all four polynomial inverse identities, or a genuine polynomial Keller counterexample.

PROVED-HERE at author-proof scope: exact two-ended and first-cross-row constraints; uniform ramification lower bound at finite-w q-pole ends; fixed-weight JD termination consumer; arbitrary-source normalized generic-fibre construction and exact Riemann-Hurwitz inventory; degree-one/four-inverse consumer; fixed-decoder field-degree restriction. See notes 01-04 for all hypotheses and symbolic proofs.

CONDITIONAL: JD implies B_2 producer exclusion; generic-fibre FE implies unrestricted degree one and all four inverse identities. Neither antecedent was proved.

NEGATIVE-CONTROLS: preserve the prior rational weight/ramification falsifier and Laurent (2,3) solution without pretending either lies in B_2; retain signed-width growth, rational repeated-root ends and the punctured-curve ramification control.

OPEN: universal JD; individual-end FE; arbitrary-source descent coverage and a common decreasing invariant under changing weights; solving or excluding the complete finite negative tails in the surviving nodal (2,3) system. No genuine-polynomial falsifier to JD or FE was found.

## Checkpoints and verification

Initial remote checkpoint: 613c8e56141456daed28cbf950e928ff42669eb9.
Mathematical checkpoint: 8e872d24a6ae9cf24128dec473e0ce15901d3a6c.
The final evidence checkpoint contains this updated handoff, notes 04-05, the executed checker and results. These are actual remote commits, not unpushed patch claims.

EXACT-COMPUTATION: 5,086 assertions pass; Python 3.13.5, SymPy 1.14.0. Script SHA256: 715638af111766e24d091f9b0669ebc10e0ec591116439bb1b137db6030cce1d. Finite checks supplement the symbolic proofs and do not establish JC2. No INDEPENDENT-PASS is claimed.

Shell git transport failed because github.com does not resolve in the execution container. Remote reads and commits used the authorized connector. Do not interpret this as a successful shell git fetch or a full-repository gate run. The repository-wide gate, proof-graph rebuild and independent promotion workflow were NOT run. No main/max/other-worker writes or theorem promotions were made.

Final status: OPEN; mathematical partial results and exact controls delivered for independent review, not terminal closure.
