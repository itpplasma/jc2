# Luna review: nonmonic valuation surface

20 September 2026. **INDEPENDENT-PASS WITH SCOPE.** Reviewed against
`origin/main@b201f402ccca25237921a3161d1b01fb07799f5d`; the Astra note
digest is `932711f1add588ddc1636b2a5dd2d13704cf4aef0c0b69a6018397b95dc29227`.

## Replayed and accepted

- Relations (8), the `U^2` identity (11), both localizations, chart
  expansions, `J(xK^2,H)=2yK(3K+2)`, fibre equations, and the exact `R_0`
  cancellation all replay exactly.
- The source open/gluing, reduced boundary `E=A^1_V`, smoothness including
  `V=0`, divisor `3E`, `Pic(Y)=Z[E]`, units, exact one-form, and six-term
  Jacobian-span claims are valid. The supplemental valuation checker and the
  91-check odd-pole checker pass.
- The Section 5 adapter is valid at its stated scope: for a hypothetical
  `P,Q in S` with `J=1` and nonconstant `E` image, integrality and normality
  give the finite-normalizer inclusion, and the quasi-finite birational map
  is an open immersion by Zariski Main.

## First unsupported implication

No displayed equation failed. The first open bridge is exactly:

> `dP wedge dQ = dx wedge dy` forces both restrictions `P|E` and `Q|E` to
> be constant.

The note does not exclude a Keller pair in the explicit algebra. It only
shows that linear Jacobian/volume-span and the displayed moment functional
cannot do so by themselves.

## Scope and nonclaims

The source adapter remains conditional on the full-Jacobian hypothesis and a
nonconstant boundary image. Other missing components, retained primes,
arbitrary positive jets, other volume exponents, target infinity, and the
complete normalizer are not constructed. The `P*=xK^2,Q*=H` control is
quasi-finite but explicitly non-Keller, so it is not a JC2 counterexample.

No graph promotion or JC2 conclusion follows. The finite remaining task is
optional computation of coefficients in the six-term Jacobian span; the
load-bearing next problem is the open boundary-constancy implication.
