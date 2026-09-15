# Exact replay results

Decision: FOLLOW THROUGH. Date: 2026-09-15.

Executed the standalone `check_calibrations.py` in a local Python process
using SymPy 1.14.0. All repository reads and writes used the GitHub connector;
the calculation process did not access GitHub or use git.

## Predictions recorded before this run

H5: both exact source ODE residuals vanish; the corrected two-slot source
functional is -kappa/9; the cubic-cover source form is exact. Bottom moment:
the five listed actual automorphism controls have their stated affine
moments. Selector polynomials: M-jets at both endpoints and degree 2M-1.
B16: each displayed conversion, norm and square identity has zero residual.
The affine and Rees controls must preserve the predicted false-obstruction
mechanisms, rather than being promoted to Keller counterexamples.

## Outcome

    PASS: 47 exact checks; SymPy 1.14.0
    Scope: identities and controls only; no universal H9/H10 or JC2 proof.

The process exit status was 0. The host also emitted an unrelated artifact
spreadsheet-runtime warmup timeout on stderr. The calibration process itself
completed with all assertions passing; no spreadsheet functionality was used.

| Group | Printed checks | Additional assertions | Scope |
|---|---:|---|---|
| H5 A/B | 8 | algebraic-root reduction has no root-dependent denominator | source ODE, two-slot discrepancy, cyclic primitive, genus arithmetic |
| Bottom moment | 15 | exact finite truncation determined by t-order | five actual automorphisms, their Jacobians and slopes |
| Sheet selectors | 12 | six exact degree assertions | endpoint congruences for M=1,...,6 |
| B16 | 9 | none | source/Pell/norm/square conversions and deck characters |
| Affine/Rees controls | 3 | dual kills the complete two-column image | affine source shift and displayed torus/base-change identities |

The all-M selector bound, the marked primitive exact sequence, the full
saturation criterion and the no-torsion-before-specialization assertion
are paper proofs in the accompanying notes, not claims inferred from these
finite computations. The genus calculations replay the Riemann-Hurwitz
arithmetic, not a general curve-normalization implementation.

The H5 computations do not independently prove all inherited polar-image
or normalization coverage assertions. The B16 checks do not prove its
residual system empty. No repository-wide gate, external independent review,
or Lean kernel check was run in this lane. No proof-graph node was promoted.
