# Independent Luna review: signed factor and infinity balance

**Frozen base:** `main@97564b3154c3301f624e4356e065a0b63b33bdd2`
**Verdict:** PASS WITH SCOPE.

At a generic smooth point of the missing divisor, write
`f=h(P,Q)=s^e u` with `u|_E` a unit and choose a target coordinate `ell`
whose restriction to `E` is generically nonconstant. Then
`ord_E(df wedge d ell(P,Q))=e-1`. Since `J(h,ell)(P,Q)` is an E-unit and
`ord_E(dx wedge dy)=3`, the exact order calculation gives `e=4`.

The squarefree pullback statement is valid: the polynomial Keller map is
etale on the source plane, and etale base change preserves reducedness of the
reduced generic target divisor. Hence
`h(P,Q)=c prod_i rho_i` with distinct irreducible factors and
`sum_i nu_E(rho_i)=4`.

The divisor balance is valid when the closures of `V(rho_i)` are taken as
effective divisors on the source plane and signed E-orders are handled
separately. The signed partitions are not excluded.

**First unsupported bridge:** ruling out all signed factor/conductor/infinity
realizations satisfying the order-four and divisor-balance identities. The
packet does not yet supply the V=0, conductor, branch-switching, or infinity
argument needed for that exclusion. No JC2 conclusion follows.

Reviewed note SHA-256:
`cf94f6b5dc42b98c2c3a56b26f43573eae26b1f17adb4df154d15186599a3eb8`.
