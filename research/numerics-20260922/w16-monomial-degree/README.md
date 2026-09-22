# W16 monomial-J degree probe

Bounded discovery packet at `main@2fe2dca8281a`.  It tests the literal chart
condition `Jac(A,B)=lambda*u^r`, not merely `Jac(A,B) in C[u]`, on the first
composite-gcd degree classes requested by the coordinator.

Files:

- `linear_monomial_scan.sage`: exact strict-weight scans for constant-leading
  `(4,6)`, `(4,10)`, and `(6,8)` boxes;
- `nonconstant46_scan.sage`: exact sparse-`A`, full-`B` coefficient scans for
  leading factor `h=u` and the translated-root mutation `h=u+1`;
- `verify_controls.sage`: exact symbolic identities, monic integrality
  equations, and coefficient/root mutations;
- `01-theorem-control-handoff.md`: theorem extraction, scope, and the missing
  invariant;
- `receipt.txt`: commands, finite specifications, outcomes, and hashes.

The scans are falsifiers and controls only.  The durable mathematical output
is the exact separated-content lemma and the displayed explicit integrality
controls in the handoff.  A successful scan count means one representative
per retained `(A,r)`, not a parametrization of all affine `B` solutions.
