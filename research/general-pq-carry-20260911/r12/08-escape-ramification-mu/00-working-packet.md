# R12-08 escape / ramification / geometric degree working packet

Base: `4e547206fa4cb54efb3dbe521851959da1bd8575` (current main fetched 2026-09-16).
Branch: `worker/r12-08-escape-ramification-mu-20260916`.
Status: DISCOVER / scope audit in progress. No theorem promotion.

## Terminal claim
Derive an all-degree escape/contact ramification theorem sufficient to exclude every terminal Keller nonautomorphism. A geometric-degree bound mu <= 2 is only a candidate sufficient condition, not an assumption or a claimed result.

## Established inputs to audit at exact scope
- Main PLAN, AGENTS, proof graph and R11 integration audit.
- Fable R11 notes 03, 05, 08, 11--17: dicritical degrees, escape divisor different, sheet loss, generic-fibre Riemann--Hurwitz and source rectangle.
- Sol R11 notes 06--11: terminal passport, deck cover and the single-place inequality D*m*n*E <= H*delta_geo.
- All author proofs remain review-gated; finite regressions are not universal proofs.

## First gap
A global upper bound or realizability obstruction coupling escape ramification to the terminal contact passport. Separate scalar budgets are known insufficient.

## Falsifiers and forbidden inferences
Do not identify a contact divisor with an escape divisor; do not omit the H-fold source cover; do not conflate residue degree, radial ramification and geometric degree. Do not assume Galoisness, rational globalization, genus zero, or an avoiding line. Do not replace the complete marked source system by unmarked passports. A compatible family of curve covers refutes only an inference from those curve data, not JC2.

## Checks planned
Give complete symbolic all-degree arguments, audit different/valuation normalization, and provide exact regression controls with their limited scope stated. Commit substantive results and update this branch's PLAN/proof graph without touching main or sibling branches.
