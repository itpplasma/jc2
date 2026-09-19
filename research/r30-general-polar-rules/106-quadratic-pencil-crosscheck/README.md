# Quadratic generic-field versus native-pencil cross-check

## Claim and scope

This lane checks the stated interface on a finite, explicit list of rational
QQ sources that are legal inputs to both backends.  The quadratic backend's
pole-bound/linear-system result must agree with the native pencil's rational
exactness result.  When a rational primitive is found, both reconstructed
source expressions must have Jacobian one; they may differ by a rational
function of the source.  The native pencil's `POLYNOMIAL_MATE` versus
`RATIONAL_ONLY` label is checked separately from the quadratic backend's
intentional `POLYNOMIAL_DESCENT_NOT_DECIDED` label.

The source files are current-main author-proof candidates pending fresh
review.  The checker is an exact regression, not a proof of either universal
claim.

## Controls

The checker includes:

- `x^2+y` and `(x+y^2)^2+y`, with polynomial mates;
- `x+x^2y`, with a rational but non-polynomial mate;
- `y^3x^2+y`, where the quadratic discriminant has an overlapping finite
  factor and even squarefree degree.  Here the exceptional infinity exponent
  changes the bound from `-1` to `0`, and both backends return the same
  rational mate;
- `x^2y^2+y`, a polynomial-submersion source whose generic x-degree drops at
  `y=0` and whose pole bound is negative.  The native dual certificate also
  returns `NO_RATIONAL_MATE`;
- `x^2y` and `x^2+y^3` as non-Keller shadows.  They are run with the native
  submersion guard disabled only to check diagnostic consistency; the native
  complete-source theorem is not claimed for them.

For `y^3x^2+y`, writing the quadratic discriminant as `S^2D` gives

```
S=y, D=4*p*y-4*y^2, U=y, (s,d,u)=(1,2,1).
```

The ordinary infinity branch would give
`u+1-s-d=-1`.  Since `d` is even, the exceptional cancellation at
`n=-d/2` gives
`u+max(1-s-d,-d/2)=0`, which is the bound used by the solver.  The positive
result therefore directly exercises the branch that must not be dropped.

On `x+x^2y`, the two reconstructed primitives differ by `1/(2P)`; the
checker compares their Jacobian difference rather than their representatives.

## Reproduction

From the repository root:

```text
python3 research/r30-general-polar-rules/106-quadratic-pencil-crosscheck/check_quadratic_pencil_crosscheck.py
```

The exact JSON output, including runtime versions, source hashes, and all
case-level metadata, is recorded in `crosscheck-receipt.json` after execution.

## Explicit non-claims

This result does not classify arbitrary-rank sources, prove a source-uniform
nonvanishing obstruction, turn a failed finite/truncated matrix into a
universal exclusion, or decide polynomial descent from the quadratic positive
status.  It also does not apply the native complete interface to a source
whose gradient has a common zero.
