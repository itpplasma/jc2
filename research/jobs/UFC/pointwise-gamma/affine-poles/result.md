# Finite-Q poles and affine extension failures

**Disposition: NARROWED.** Polynomial extension rules out finite-Q poles on the original affine source. In the complete compactified ledger, finite-target vertical terms cannot contribute negatively; target infinity and horizontal pole terms remain possible negative channels with no source-valid pointwise control here.

## Affine source versus compactification

For an actual polynomial Keller pair, `Q` is finite at every point of `A2`; a finite-Q pole or an affine indeterminacy of `P,Q` is therefore an extension failure and cannot be imported into an actual-source boundary ledger. Such loci in a rational full-J control test whether a calculation used polynomiality, but do not realize a Keller source.

## Coefficient signs in the complete ledger

For a vertical divisor `V` over a finite target point `(p,q)`, the reviewed local coefficient formula is

`c_V=m+n-1+epsilon_fin`, with `m,n>=1` and `epsilon_fin>=0`.

Thus `c_V>=1`, and its term `+c_V I_z(V,A)` is nonnegative. This signs the coefficient term only; it does not sign the whole residual at that point because other horizontal and fibre-component terms remain.

Over target infinity the formula is

`c_V=m-n-1+epsilon_infinity`, with `epsilon_infinity>=0`.

It has no fixed sign. The complete expression also retains the negative horizontal-pole contribution `-(q_E+1)I_z(E,A)` and negative other-component correction `-m_C I_z(C,A)`. No argument here controls their incidence with a marked `D0` branch on an actual source. The reviewed blowup control further shows that raw infinity excess/residual can change with an allowed boundary-only blowup while the affine source and marked G10b data stay fixed; therefore a resolution-independent raw bound is unavailable.

## Scope and missing input

This identifies where negative terms may enter and eliminates finite-target vertical coefficients as a negative source. It does not realize a negative infinity coefficient on an actual Keller source, rule out horizontal-pole intersections, or bound `Gamma_A`. A valid pointwise result needs a source theorem on a specified invariant model or a branch-labelled transfer retaining all polar and vertical terms.

## Provenance

Finite and infinite vertical coefficient formulas: `UFC_VERTICAL_TARGET_POINT_COEFFICIENTS` in `docs/proof-graph.yaml`, with reviewed result `research/coord-20260924/queue/ufc/vertical-divisor-incidence/`.

Resolution dependence at target infinity: `research/jobs/UFC/shear-invariant-budget/pole-gap/`, independently reviewed PASS WITH SCOPE. No affine pole or non-source rational example is treated as an actual Keller source.
