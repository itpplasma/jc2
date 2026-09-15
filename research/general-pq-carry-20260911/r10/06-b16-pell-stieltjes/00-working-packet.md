# R10-06: actual-source m0=0 B16 Pell/Stieltjes packet

Date: 2026-09-15. Status: OPEN research packet, not an accepted theorem.
Branch: `worker/r10-06-b16-pell-stieltjes-20260915`.
Base: `main@2eee20e8262c66033c8242ba76061f175d71436d`.
Source frozen for initial audit: R9-07 at `5244ddcb9c0a52162e24a7101feace2d8a17930b` (30 commits ahead of base; 29 added files).

## TERMINAL CLAIM
For every remaining d >= 5 and both retained leading roots xi, the complete corrected actual B16 source equations with m0 = q(0) = 0 have no solution. Names are fixed: b = A'(0) = xi^2 != 0 and c = [y^2]A = -3b. No converse from ODE solution to plane Keller pair is asserted or needed.

## ESTABLISHED / INPUT AUDIT
Read main AGENTS.md and PLAN.md. The explicit user contract overrides main-only write/reconciliation instructions: all GitHub activity uses the connector, writes go only to this new worker branch, and substantive progress is checkpointed immediately. No PROVED HERE promotion, proof-graph edit, or claim that repository-wide gates ran is authorized by this packet.

Read R9-07 source dictionary note 02 and Pell/square note 25 at the frozen source SHA. Their assertions are leads until reconstructed. Enumerated every changed R9-07 file. R9-06 (5 commits ahead) and R9-08 (27 commits ahead) inspected at the change-list level; individual reusable identities remain to be audited. Full source-file audit continues.

## FIRST GAP
Derive a uniform contradiction from the full marked polynomial system, not only the norm equation. Independently verify the source dictionary, corrected full equation, P1/P2/P3, derivative convention (U_y versus the derivative of U((z^2-1)/4)), degrees, leading coefficients, and all endpoint data first.

## FALSIFIER
A legal source polynomial solution; an incorrect source scalar/sign; an unretained degree or coefficient-zero stratum; a Stieltjes/residue sum that is identically implied by the existing equation and yields no obstruction; a false squarefreeness inference.

## FORBIDDEN INFERENCES
Arbitrary ODE solutions are not actual sources. A norm factorization is not the full square/differential system. Do not divide by U' before treating repeated roots. Do not discard z=0, paired roots, or either xi. Finite computations are not a universal theorem. Sibling open claims are not inputs. Record failed auxiliary claims and pivot rather than promoting them.

## CHECK / PRECOMPUTATION PREDICTIONS
1. Direct polynomial expansion should reproduce R9-07's discriminant, P1/P2/P3 and marked values; the y-to-z chain rule must appear explicitly.
2. For a root of U, C cannot vanish; the only possible collision M(z)=M(-z)=0 is z=0. Test multiplicities without division.
3. Differentiated root equations and their sums may be tautological; test this before treating any sum as an obstruction.
4. Low-degree computations are scouting only; each substantive additional run receives its own committed prediction before execution.

## PERSISTENCE DECISION
FOLLOW THROUGH: audit complete fixed-source reconstruction, then root/multiplicity identities. Pivot to gcd/divisor, exact recurrence, or a verified sibling theorem if the primary root-sum mechanism fails. Current terminal status remains OPEN.
