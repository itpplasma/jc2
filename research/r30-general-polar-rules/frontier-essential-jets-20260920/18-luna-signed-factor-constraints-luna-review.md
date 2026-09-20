# Luna review: signed-factor constraint falsifier

20 September 2026. **PASS WITH SCOPE.** Audited against the source algebra
at `aa0529064c56218e1aee046d6de49cb106cb0a781` and the current residual-
conductor additions on `main@bd26bf02`.

## Passed exact claims

- The normal basis
  `x^i y^j H^ell K^a`, with `j` in `{0,1}` and `i*ell=0`, has valuation
  `-2i-3j+2ell+a`; the coprime leading monomials give no hidden cancellation.
- The fixed nonnegative valuation algebra is exactly the six-generator
  section algebra `S`, so for source polynomials in this fixed chart,
  `nu_E(rho)>=0` is equivalent to membership in `S`.
- The displayed irreducible families have the stated values: `K+cH` has
  value `1`, `H` has value `2`, `xK+H` has value `-1`, `x^2H-1` has value
  `-2`, and the linear families realize every negative integer. The quadratic
  discriminant checks certify the non-linear examples are irreducible.
- The exact quotient is
  `S/(H,K)=C[V,W]/(W^2,VW)` with `L=V^2` and `U=V^3`. A section of
  valuation at least `4` has zero quotient class and lies in `(H,K)S`; its
  restriction to the `K=0` residual curve has order at least `2` at the
  collision point. The `H=0,K=-1` component is disjoint from `E`.
- For every `n>=1`, the squarefree product with valuation partition
  `(-n,1,...,1)` (with `n+4` entries equal to `1`) is an exact polynomial
  in `S` satisfying the finite `E/C/C_H` constraints.

## Scope and nonclaims

These products are algebraic signed-factor controls only. They are not shown
to equal `h(P,Q)` for a Keller pair, and they do not provide a counterexample
to JC2. The calculation disproves any attempt to exclude signed partitions
using only the fixed valuation semigroup, the six-generator quotient, the
residual conductor, and finite infinity bookkeeping.

The completion identity must retain signed coefficients along `E` and both
zero and pole divisors at infinity. It does not imply non-realizability.

## First unsupported implication

The first open step is exactly:

> Exclude the infinite signed factor records above from arising as one
> actual factorization `h(P,Q)` for a single polynomial Keller source with
> its retained-prime, target, and global infinity data.

No boundary constancy, trace regularity, source filling contradiction, or JC2
conclusion follows from this review.
