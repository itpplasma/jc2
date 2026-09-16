# R9/01 exact substitution checker result

Status: EXACT FINITE REGRESSION, not a theorem and not a repository promotion.

Base main SHA: `2eee20e8262c66033c8242ba76061f175d71436d`.
Checker committed before execution: `check_r9_01_foundations_exact_substitutions.py`, commit `f624505aee4802768dce32b038b7abd526b17cfa`.

## Frozen predictions

The checker file itself records P1--P6 before computation: exact H6 exponent-image equality and inverse on three fixtures; the two chart Jacobian multipliers; binomial translation/inverse matrices through degree 9; full translated coefficient recovery including zero strata; highest-y strict-successor purity; and both inverse compositions for the affine transport formula.

## Result

Local exact run using SymPy arithmetic:

- `PASS ALL 420 exact finite checks`;
- no failed prediction;
- elapsed wall time approximately `0.055 s` in the execution environment.

The affine-control run also independently confirmed the chosen target affine inverse in both orders before testing the transport formula.

## Evidence boundary

The run proves only these finite algebraic regressions. The universal exponent-map, binomial and affine-transport statements are proved symbolically in the accompanying notes; H9, H10 and GGV applicability are not inferred from this finite run.

## PERSISTENCE DECISION

FOLLOW THROUGH. Reason: all preregistered substitution controls matched the audited formulas, so there is no checker-triggered pivot. Next executable step: prove the two-open-arrow assembly and its all-four-identity endpoint, then publish the minimal dependency ledger and proposed review/registration record.
