# R16-C0 hostile terminal referee

Date: 2026-09-17. Checkpoint 8: post-consolidation provenance review.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous preserved checkpoint: `ddb63071eacdfc62be91e781262de0c373500e26`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, explicit polynomial `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No newly published result satisfies either contract.

Each result below receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Material provenance change

**INDEPENDENT-PASS — R16 consolidation and branch cleanup.** Authorized GitHub reads show that the controller and requested R16 worker refs were absent before this checkpoint. The current repository note `docs/r16-consolidation-20260917.md` states that every fetched worker tip not already ancestral was merged into the controller history and merged `worker/*` / `feature/*` branches were then deleted. Current `main` is `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3`; checkpoint 7 `ddb63071eacdfc62be91e781262de0c373500e26` is an ancestor. The substantive consolidation commit is `55b3b26721bc613be2af4153e74aff85d9aa5d85`. The assigned controller ref was therefore recreated from current `main`; no `main` or producer ref was modified.

**DUPLICATE — requested producer mathematics.** Path-specific history on consolidated `main` shows no mathematical result later than checkpoint 7 for any requested packet. The exact previously audited tips remain:

- U3 `4124e21cec7d236416f79dc260760e45a7baed4d`
- U4 audited branch tip `1ebfd33a349ff72424da97fc1e1c649aa0a4978b`; latest mathematical packet commit `70f8839724b1c5f1e285cb85e7a1483b29e9ddf5`
- G1 `908d3567363fadc37e9be13c14e543e670de2ed4`
- D1 `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17`
- X3 `afd41f02a629375e468125df7761e73b6d20ce49`
- HC3 `53d9a4fee3f39b298fac675f56ae61234c56ea70`
- P3 `f3e71f95fe54acf27819e0e3b28585dfc9275492`
- R15-U2 `041f533d5d13027f2395a35e04ce250125de9e8d`
- one-shot boundary/cokernel `22d4f70d076d5e85e0618c957a982adfb118cffd`
- one-shot Pluecker/Newton `7574fda5ad0636b89e988bd2ee53bc2959aa42d2`

Supporting R15 P1/P2/X1, R14 X2 and R15 HC2 inputs remain at their checkpoint-7 pins. No new dependent claim required a fresh promotion of those inputs.

## Current central state

**INDEPENDENT-PASS — no unsupported promotion in the consolidated dashboard.** Current `PLAN.md` states unrestricted JC2 is OPEN and no exact polynomial counterexample exists. Current `docs/proof-graph.yaml` records `repository_status: OPEN`, `terminal_success: false`, `primary_frontier: RNS_RECTANGULAR_RESIDUAL`, and the rule `presence_on_main_is_not_evidence_promotion`. It retains the checkpoint-7 U3/U5 structural passes at their exact scope and leaves RNS, positive-end JD, arbitrary-plane transfer, FE, D1 global stability/zero different, P3 impossibility/exhaustion, residual surface regimes, and the X3 bracket-one producer OPEN.

**DUPLICATE — latest main status commit.** `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3` changes one PLAN status line to prepare an audited RNS attack. It contains no new theorem, exact solution, contradiction, or terminal claim.

## Cross-lane terminal tests

| Composition | Label | Hostile result |
|---|---|---|
| U3 coverage + U4 divisibility + strict termination | OPEN | Fixed-grading/positive-move termination is already understood, but positive-end JD and static arbitrary-plane coverage for the fixed-surface route remain absent. The separate original-plane U5 reduction still stops at RNS. |
| G1 finite-end + P1 componentwise data | OPEN | Universal individual finite-end unramifiedness is not proved; componentwise residue data do not imply it. |
| D1 zero different | OPEN | Local inverse-different and rational controls do not produce stability of the actual finite normalization or unit different. |
| P3 attachment exclusion + P2 guarded dictionary/coverage | OPEN | Actual-plane universal contracted-attachment impossibility and guarded selected finite-image `c_E>=2` exhaustion remain absent. |
| HC3 residual obstruction + U4 induction | OPEN | Original two-root/composite residual regimes remain. JD is the intended output of this lane and is not required redundantly as an antecedent. |
| X3 actual bracket-one pair + X2 decoder | OPEN | No actual polynomial bracket-one pair exists in the published record; the decoder remains conditional. |

The direct U5 original-plane route also remains **OPEN** at the exact RNS equation

`H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa`,

with `H=x^u y^v`, `u,v>0`, `u!=v`, coprime `r,s>1`, and `U,V` strictly inside their literal exponent rectangles. No mixed term is discarded and no common power is treated as a coordinate.

## Checks executed

No new mathematical checker was executed because no requested producer published new mathematics after checkpoint 7. This run independently checked current refs, the documented consolidation, ancestry from checkpoint 7 to current `main`, path-specific consolidated histories for every requested packet, and current PLAN/proof-graph scope. No full repository gate, producer regression suite, Lean/formal build, or independent re-execution of checkpoint-7 SymPy suites was performed.

The only meaningful new audited development is provenance: R16 worker refs were intentionally consolidated into `main` and deleted. The mathematical terminal state is unchanged.

OPEN