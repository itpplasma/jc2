# Luna review: odd-pole nonmonic algebra

20 September 2026. **INDEPENDENT-PASS WITH SCOPE.** Reviewed against
`origin/main@309c73e0ede975cd91299e2e1c9460498bae5dc6`; the author note is
`nonmonic-odd-pole-family-and-explicit-moment-functional.md`.

## Checked claims

- The Groebner/standard-monomial basis is valid. Odd `n` fixes the parity
  index, a fixed valuation and `K`-power recover the remaining indices, and
  distinct `K`-powers have independent `w`-initials, so leading cancellation
  does not occur.
- The two seed factorizations generate the full nonnegative valuation algebra;
  the chosen `L` makes the `l=L` remainder nonnegative.
- The lower endpoint of the period calculation is polynomial in `x`, so it
  contributes no `x^-1=z^2` coefficient. The exceptional index reduces to
  `l=0, i=r-1`, giving
  `Lambda(x^(r-1)yK^k)=(-1)^k d^(2k+2)/(k+1)`.
- The Keller multiplier argument correctly retains the factor `J(P,Q)`;
  dropping it would invalidate the non-Keller controls.
- The displayed `P_lambda,Q_lambda` replay and
  `Lambda(P_lambda^2 Q_lambda)=-257 lambda^2/2100` are exact diagnostics,
  not a universal exclusion.

## First open implication

The first unsupported bridge after the reviewed algebra is exactly:

> No two elements `P,Q` of the explicit valuation algebra have full
> `J(P,Q)=1` and a nonconstant actual missing-boundary image.

The note does not establish an actual normalizer, retained ideal, or complete
source record for this fixed chart. The chart exponent `e` remains a volume
exponent until such an identification is supplied.

## Nonclaims and finite follow-ups

This review does not certify a JC2 theorem or counterexample, and does not
claim that the localized Jacobian-one control lies in the displayed algebra.
Finite follow-ups are to apply `Lambda` after exact product reduction, test
the full Jacobian inside the explicit algebra with the nonconstant-residue
condition, and supply the independent global source-normalizer/all-boundary
adapter before using the result universally.
