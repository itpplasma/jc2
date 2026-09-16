# HC1 reduction log

## Checkpoint 0 — frozen interface

The reduction interface is X1's `MateSystem` and `response.py`, imported by
commit hashes recorded in the branch history. `MateSystem.eliminate()` uses
only the fixed derivative pivots `j`; it does not invert `lambda`, `mu`, a
minor, or a leading coefficient. The residual dictionary includes every row,
including zero rows. `dual_independent.py` reconstructs each certificate over
`Fraction` arithmetic and checks every native `Q` column.

The R12-10 cap-preserving Toeplitz block is not applied to X1-FP72: no
complete H6/contact generator list has been supplied, so applying it would
invent a terminal system. It remains a consumer interface only.

## Checkpoint 1 — fixed-P graph reduction (imported X1 result)

The full `J(P,Q)-1` coefficient map is linear in `Q`. Increasing native
`x`-degree and positive `y`-degree gives a triangular integer pivot `j` for
each `q_{i,j}` with `j>=1`; all `q_{i,0}` survive. The exact graph has 2,100
pivots and 25 constants. The duals certify that two residual combinations
equal `-(384/19)*lambda^2` and `-(34816/2501)*mu^4`, with no parameter
inversion.

## Checkpoint 2 — HC1 replay plan

The remote jobs will replay the generator and both verifiers in fresh Python
processes, then run the X2 controls and a separate modular-rank script. A
timeout or successful scheduler exit without a manifest is inconclusive.
