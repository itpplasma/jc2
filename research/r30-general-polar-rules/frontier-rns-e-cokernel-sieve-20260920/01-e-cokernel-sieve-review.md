# Independent review — RNS Hamiltonian image sieve

20 September 2026. **FAIL WITH SCOPE (repairable exact core).**

Reviewed against `main@70e6951f` and the author packet
`01-e-cokernel-sieve-scoped.md`.

## Passed

- The residual identity `J(P,Q)=J(U,V)+H^(M-1)e(W)` is exact.
- The `r>s` coupled recurrence is exact; `s>r` follows by the stated
  coordinate/sign relabeling.
- The monomial coefficient formula
  `e(x^A y^B)=(uB-vA)x^(A+u-1)y^(B+v-1)` is exact.
- Therefore `1-J(U,V) in e(B)` and the low/resonant coefficient annihilators
  are valid necessary conditions.
- The automorphism replay is compatible with the corrected formulation.

## Required scope repairs

1. The kernel is `C[x^(u/d)y^(v/d)]` for `d=gcd(u,v)`, not `C[H]` unless
   `d=1`; the author packet states the corrected version.
2. The resonant constant condition must be imposed on `D=1-J(U,V)`, not on
   `J(U,V)` with zero right side. The author packet states it correctly.
3. The degree-balance and central-peeling discussion is conditional on a full
   top-degree case split and does not prove a legal peel. In particular,
   `J(Delta,Q)=0` is not forced by the factorization of the bridge.

## Nonclaims

The sieve does not prove RNS closure, generator-graph termination, a polynomial
mate, trace regularity, or JC2. Its first open bridge is exactly the legal
centralizer peel after the sieve is imposed.

## Finite checks

Replay both orderings of the recurrence; test the resonant constant on an
automorphism; apply the coefficient functionals to the translated full-support
control; and separate primitive from nonprimitive `(u,v)` in future kernel use.
