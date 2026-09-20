# Luna review: cuspidal and multicomponent complement computation

Status: `EXACT-COMPUTATION-SCOPED` / calibration only.
Review base: `8817a761` (replayed after `a928d7c3`).

## Certified representative replays

For `k34c2s1`, Sage 10.9 reproduces degree 4, a squarefree implicit
equation, and affine singular-scheme length `5 = delta + c`. GAP reproduces
30 subgroup classes of index at most 7, nine C1/C2 candidates, and no C3/C4
survivors. For `k45c3s1`, the corresponding values are degree 5, length
`9 = delta + c`, nine subgroup classes, one C1/C2 candidate, and no survivor.
The regenerated presentations are equivalent to the committed presentations;
relator ordering differs in the latter case. The finite nonabelian quotient
checks also replay (an `S5` quotient for `k45c3s1`).

## Scope

These are exact finite computations for the supplied presentations and
`mu <= 7`. The seeded curves are representatives, not a classification of
their `(r,s,c)` cells. The length test needs the stated birational,
one-place, and tau/delta hypotheses to identify all singularities. The
committed `m'=2` and two-component artifacts do not include enough original
curve equations/logs for independent geometric provenance, so those rows are
presentation-level calibration only. The C1--C4 tests use abstract meridian
actions and do not construct an actual source-labelled finite-normalization
cover or a complete marked peripheral tuple.

Rows in the reviewed Nori range overlap the existing Nori exclusion; abelian
rows are usable only after their geometric hypotheses are independently
established and the abelian-complement theorem is applied.

## First unsupported implication

```text
finite presentations and all C1--C4 tests for mu <= 7
  => no actual source-labelled cover at arbitrary degree.
```

No universal C theorem is promoted. The graph node remains
`EXACT-COMPUTATION-CALIBRATION`.
