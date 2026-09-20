# Luna review: nodal-complement computation

Status: `INDEPENDENT-PASS-WITH-SCOPE` as exact computation/calibration only.
Review base: `749237ae`.

## What is established

The Sage/SIROCCO batch in `04-nodal-nonproper-sets-have-abelian-complement.md`
replays fourteen explicit affine curves. The reported groups simplify to
`Z` for the two explicit examples and twelve sampled curves in the listed
degree types. The nodal cubic and cuspidal cubic controls distinguish the
cyclic and nonabelian outputs. The scripts and logs are reproducible evidence
for those inputs.

The numerical braid pipeline is only a calibration: floating-point roots,
greedy matching, discretized paths and bounded-index subgroup checks do not
certify a universal braid factorization or a universal group statement.

## Scope repairs

The singular-scheme length test is not by itself a proof that every affine
singularity is an ordinary node. That inference additionally uses the global
`tau >= delta` inequality and its equality characterization, together with
the birational one-place parametrization hypotheses. Those hypotheses must be
stated whenever the computation is interpreted as a nodal test.

The reviewed Nori application in
`C/02-luna-review-nori-nodal-exclusion.md` already proves the all-degree
irreducible, birational, one-place, coprime-degree, ordinary-nodal exclusion
at its stated scope. This batch is therefore supporting calibration, not a
second universal theorem.

## First unsupported implication

The computation does not justify

```text
fourteen computed curves (or node-only samples)
    => every coprime nodal parametrization has cyclic complement.
```

It also does not cover cuspidal or worse singularities, non-primitive points
at infinity, multiple components, or arbitrary marked peripheral data.
The universal source-labelled C gluing incompatibility remains open.

## Promotion decision

Keep the computation and scripts as `EXACT-COMPUTATION-CALIBRATION`; do not
use the table as a proof input. Consume the reviewed Nori theorem for the
scoped nodal exclusion, and reserve future C work for non-nodal, multi-
component, or genuinely nonabelian marked factorizations.
