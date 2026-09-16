# R9-08 failed route: the beta-divisor equality is exactly the full residual

Status: AUTHOR DERIVATION / FAILED INFERENCE. This does not use or promote the unregistered infinity-rigidity theorem; it reconstructs only the algebraic identity needed to test Prediction P4 from the evidence ledger.

Let

`T=N/P`, `D=P-2yN`, `R=D/P`,
`J_T=2yT'+T+2yT^2=QJ/P^2`,
`W=q^2-2mq`,
`Astar=W/(4R)=WP/(4D)`,
`L_T=d/dy-6yT^2`,
`Psi=L_T(Astar)+(3/2)m q T`.

Define `Xi` by the direct cleared-denominator identity

`Psi=Xi/(4 D^2 P)`.

The elementary identity

`L_T(y/R) - (1+3yT) = y J_T/R^2`

is obtained by differentiating `R=1-2yT` and collecting terms; no source equation is used. Hence for

`A=Astar+b y/R`

the COMPLETE residual is

`F_T = L_T(A)-b(1+3yT)+(3/2)m q T`
`    = Psi + b y J_T/R^2`
`    = [Xi+4 b y P QJ]/(4D^2P)`.                         (R9.2.1)

Therefore, wherever the proposed invariant

`beta_T=-Xi/(4yP QJ)`

is defined, the assertion `beta_T=b` is equivalent to `F_T=0`. In particular the placewise equality

`div Xi = div(y P QJ)`

for a nonzero constant beta is not a new constraint: on a full lift it is simply (R9.2.1) rewritten multiplicatively. Computing its contact/noncontact valuations cannot by itself strengthen the reviewed R6 residual equations.

This also explains why a bare divisor count of `d(beta_T)` risks circularity: `d(beta_T)=0` is a useful exact recognition test after q,m have been reconstructed from infinity, but once q,m are already those of a full candidate, constancy is the full residual rather than an independent consequence.

## Falsifier outcome

Prediction P4 from `01-evidence-ledger...` is **falsified in its naive divisor form**. The forced marked valuations of `Xi` match those of `yP QJ` because the full equation says the two polynomials are proportional. No strict degree inequality is created merely by taking their divisors.

This does NOT refute the infinity reconstruction itself. A non-tautological use of it would need to derive a property of `q_T` or `Xi(T)` from the formal infinity construction *before* imposing `F_T=0`.

## Persistence decision

**PIVOT TO A FALLBACK / NEW GLOBAL PATH.** Reason: the beta-divisor route is algebraically identical to the target residual. Next executable step: audit the fixed-point/critical-orbit global invariant and test whether the holomorphic fixed-point index formula, including the marked origin and infinity, supplies an exact contact-residue relation not already equal to Riemann-Hurwitz or R6. If that too collapses to an existing residue identity, pivot immediately to canonical infinity termination / one-contact Laguerre recurrence.
