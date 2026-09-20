# Luna review: repaired signed-factor balance

20 September 2026. **PASS WITH SCOPE.** Fresh independent replay of the
signed-factor balance packet at `main@67029f00`; no packet files were modified.

## Replay and repaired claims

The checker replay returned `PASS_SCOPED_SIGNED_FACTOR_BALANCE`. At a generic
smooth boundary point, choosing a target coordinate \(\ell\) tangent to the
image curve with \(J(h,\ell)|_D\ne0\) gives
\[
\operatorname{ord}_E h(P,Q)=4
\]
from \(\operatorname{ord}_E(dx\wedge dy)=3\). Since \(J(P,Q)=1\), the generic
pullback of the reduced target divisor is squarefree in
\(\mathbf C[x,y]\), and its distinct factors satisfy
\[
\sum_i\nu_E(\rho_i)=4.
\]

After choosing a smooth completion, the repaired signed principal-divisor
identity is valid provided each \(\overline{V(\rho_i)}\) denotes the closure
of the effective zero divisor on \(X=Y\setminus E\), excluding
\(\overline E\); all signed \(E\)-coefficients are aggregated into the
\(4[\overline E]\) term. Both zero and pole divisors at infinity must remain
in the signed infinity term.

## Scope and first unsupported bridge

This promotes only the generic order-four calculation, squarefree pullback,
and the repaired signed divisor identity. It does not exclude the signed
partitions, establish conductor or infinity realizability, or produce a JC2
conclusion.

The first unsupported implication remains:
\[
\text{exclude every signed factor/conductor/infinity record satisfying the
repaired identity from one actual polynomial Keller source.}
\]

## Frozen replay hashes

```text
base:    67029f00
note:    6a6c9cb949f9a2a20d49d19d13643d0f4134fc08defb60c12f22b6f40c22ef6b
historical-review: 574e7109422d391793158fa7c05907eb8f0311328129b51d7f0ec17897ed33cf
checker: f038108303540414be730bf5aab90b7988dcd842037bf1736ff3f693a703d499
receipt: ff114bcdc9b1cc49114bf8e9cfc527638a85bff92fb7dea98894533ba5719ae4
```

The review hash above is the existing historical review hash; this fresh
review is the current independent verdict and is hashed separately by the
repository freeze entry.
