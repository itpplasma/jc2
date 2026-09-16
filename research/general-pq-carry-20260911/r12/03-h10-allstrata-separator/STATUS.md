# R12-03 H10 all-strata separator: delivery status

Date: 2026-09-16. Worker: GPT-6 Astra Pro.
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.
Frozen main/base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Initial branch packet: `3090834ce39ca36e81c41d02aa93de9e03cf1ac3`.
Pre-execution predictions: `158ff88c371694f8a073ad2d956f618814d54a4e`.

## Terminal status

**H10_ALL_STRATA: OPEN. UNIVERSAL H10 WAS NOT PROVED IN THIS RUN.**

No actual arbitrary-H9 identity certifying nonmembership on the remaining
resultant-unit small system was obtained. The files below do not certify
unrestricted JC2, H9, the B16 system, or an unconditional Lean endgame.
The explicit user branch-only instruction overrides the legacy main-status
protocol in AGENTS.md. No main, max, or other worker branch is written.

## Delivered mathematical results

| Result | Precise scope | Evidence |
|---|---|---|
| R12-SYM | Complete literal raw T and affine b; homogeneous marked source algebra and finite matrices; all-strata H10 equivalence to actual source nilpotence | Author proof, review pending |
| R12-LIFT | Explicit nilpotent, closed/open, unit-pivot and norm-certificate transport; no rank-stratum factorization of nilpotent points | Author proof, review pending |
| R12-POS | A genuine scalar adjoint for every F=x*p(x*y)+higher strictly positive x-y weights, deg p>=1 with unit leading coefficient, all G degrees and all C-algebras | Author proof, review pending; NOT a proved H9 family |
| R12-TORSION | For P=x*p(x*y), the nonzero literal source class has exact annihilator (P) over C[P], although it vanishes over C(P) | Author proof, review pending |
| Sharp controls | Arbitrarily large necessary symmetric degree even for a 2-by-1 matrix over C[a]; nilpotent source index e; an actual automorphism falsifies dropping the opposite-weight term | General proofs and exact regressions |

The existing raw-map construction, affine unit-ideal criterion, cofactor
atlas, and first-source norm exclusion are explicitly attributed to R9/R10.
They are not counted as new universal closure.

## Files

- `01-literal-map-and-terminal-equivalence.md`: exact support, all target rows,
  inverse source marks, affine b, nonlinear-H9 typing, and R12-SYM.
- `02-allstrata-lifting-and-sharp-controls.md`: constructive specialization-
  safe lifting and the higher-degree certificate controls.
- `03-positive-weight-global-adjoint.md`: the new full-column adjoint, its
  integral torsion application, and its sharp H9 applicability obstruction.
- `04-evidence-and-handoff.md`: dependency scopes, negative outcomes, exact
  remaining obligation and integration cautions.
- `00-check-predictions.md`: predictions committed before the first run.
- `check_allstrata_separator.py`, `check-results.json`: reproducible exact
  polynomial/matrix controls. The report identifies its checker SHA-256.

## Validation

`python3 check_allstrata_separator.py`: **1323 PASS, 0 FAIL**, SymPy 1.14.0.
Breakdown: 912 raw coefficient/dictionary checks, 330 adjoint/base-change
checks, and 81 algebra/hostile-control checks. These counts include individual
coefficient checks, not 1323 independent theorems or H9 cases.

The first checker run encountered one syntactic comparison of an expanded
Jacobian with an unexpanded polynomial; it was corrected to compare the
expanded difference with zero. No mathematical prediction was changed.
The subsequent full runs pass. The checker does not claim to solve a universal
H9 ideal, and its positive-weight fixtures are not claimed to be H9 fibres.
No repository-wide gate, Lean check, or independent referee run was performed.
No proof-graph node or main dashboard is promoted.

## Exact remaining mathematical implication

On EVERY actual H9 presentation, after the known unit-strip and first-source
eliminations, prove a literal homogeneous identity

    Delta^a*kappa^b*h0^D in J_h,    D>=1,

with all actual H9 equations, both endpoints, every mark and all residual
rows retained. Equivalently, prove h0 nilpotent on the surviving small-system
forcing algebra after the NAMED Delta,kappa localizations.

The norm-gluing formula in note 02 then gives

    kappa^(d*a+b)*h0^(D+d*a) in J_h,   d=mV-1,

on the COMPLETE raw system, automatically including its excluded Delta=0
locus and all nilpotent thickenings. This transport implication is proved;
the H9-specific input identity is not.

No uniform bound on the required D is supplied by matrix size or generic
rank: note 02 proves counterexamples to that inference. Nor is there an
H9-to-positive-weight adapter: the actual H6 source has both weight signs,
and the exact automorphism control shows why deleting one sign is invalid.
