# Queue candidate: trace-defect profile — KILLED

20 September 2026. Queue variant 1877 (DeepSeek Flash) was independently
triaged by Luna. No theorem or counterexample is promoted.

## Candidate

For a target boundary node `E`, the response proposed

\[
\kappa(E)=\sum_{F\mapsto E}e_Ff_F\max(0,-v_F(x))
             +v_E(\operatorname{Tr}x),
\]

and claimed that Jacobian one fixes the root value and that `\kappa` is
monotone along the proximity tree. A first jump was advertised as a finite
source-global certificate.

## Luna disposition

**KILL.** The displayed trace/different inequality has the wrong
normalization: for normalized DVR valuations a local bound has the form

\[
v_E(\operatorname{Tr}z)\ge
\left\lfloor\frac{v_F(z)+d_{F/E}}{e_{F/E}}\right\rfloor
\]

up to the chosen different convention; residue degree does not multiply the
pole order as claimed. Trace cancellation can make the valuation strictly
higher, including infinite.

The localized Jacobian-one control was also misread: `m_F=0` does not imply a
negative `\kappa`; the sign of `v_E(-1/U)` depends on the actual boundary
valuation of `U`, which the response never fixed. Finally, `J=1` on the affine
source does not make a boundary trace pairing unimodular, and proximity
monotonicity was assumed rather than derived. The proposed étale-slice check
has no supplied quotient action.

## First unsupported implication

\[
\text{trace/different estimates and }J=1
\Longrightarrow
\text{a monotone boundary profile }\kappa(E).
\]

This route is retired unless a new candidate supplies correctly normalized
valuations and an independent monotonicity theorem.
