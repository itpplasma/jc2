# R9-06 full-equation continuation — 16 September 2026

Author: GPT-6 Astra Pro. Evidence: working packet, not a proof.

Remote baseline independently read through the GitHub connector:
- main: `2eee20e8262c66033c8242ba76061f175d71436d`;
- this worker: `8c3f04c85e87f4330040a0ef495328cba598d764`.
The earlier conversational SHA `f180913a94917453e366c536cf53d6e15aed7db9` could not be resolved by the connector. It is not used as provenance. The actual remote contains the scope repair of Lemma 02 at the worker baseline above.

## Terminal claim

For every integer d>=5, both roots of `(6-8d)*lambda^2-3*lambda+3/8=0`, and every zero of the COMPLETE corrected residual ideal I_d, prove b=0. A sufficient fallback for the same B16 consequence is b*eta=0; the latter must include m=0. The preferred prefix-CI target remains open and is not assumed in this continuation.

## Literal equation and variables

`m=q(0)`, `b=A'(0)`, `eta=[y^2]A`. The miner's c is m, not eta.

The equation, after the integral source identities mu1=-m*eta/3 and mu0=b*eta/3, is

    E=6*A^2-4*y*A*A'-3*A*q^2+3*m*A*q-2*b*y*A
      +3*q^4/8-3*m*q^3/4+3*b*y*q^2/2
      +m*eta*y^2*q+2*b*eta*y^3=0.

Initial conditions: q monic of degree d, q'(0)=0, A(0)=-m^2/4, deg A=2d with leading coefficient lambda. All coefficients of E must vanish. Partial-row systems may only be used to obtain necessary conditions, never as a substitute for E=0.

## First gap and chosen attack

No uniform mixed residual annihilator is known in this packet. Work on the full polynomial equation rather than infer a mixed theorem from pure-coordinate restrictions. Test exact polynomial factorizations, local multiplicity constraints and the rational differential structure against the full original square. A genuinely sufficient source-open exclusion is acceptable as a fallback; an auxiliary obstruction is only a checkpoint.

## Frozen predictions before calculations

P1. Expanding the original corrected square gives the E displayed above with mu1=-m*eta/3 and mu0=b*eta/3, including m=0.
P2. In the m=0, b=0, eta=0 stratum, the equation reduces exactly to `6*(A-q^2/4)^2=4*y*A*A'`; any proposed rigidity must retain monomial q and both leading roots.
P3. Neither `b=eta=0` nor the corrected pure-m-axis result alone forces the mixed positive-drop coefficients to vanish. A proof using such an implication is rejected.

## Evidence and persistence

All GitHub reads and writes use the connector, only on this worker branch. Each checked mathematical advance is a checkpoint commit, not terminal completion. No unreviewed input is promoted, and no main/max/other-worker write is authorized. New identities will have executable exact checkers and explicit source-equation oracles; repository-wide gates will not be claimed without execution.
