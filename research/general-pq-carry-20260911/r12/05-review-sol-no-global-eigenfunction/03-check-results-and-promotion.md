# Exact checks, controls and promotion boundary

R12-05, 2026-09-16. Mathematical review verdict: **PASS**.

## Executed checks

From this directory:

    python3 check_sol_obstruction.py --json

Actual result: **exit 0, 960 assertions, eight contact fixtures**. A second
execution produced identical JSON. Python 3.13.5, SymPy 1.14.0; the recorded
second run took 6.018 seconds. See `check-results.json` and
`check-execution.json`. There was no floating-point root finding and no
network dependency in the checks.

The finite exact checks cover Wronskians, coprimality and squarefreeness,
all three ramification fibres, derivative orders at infinity, normalized
versus unnormalized characters, angular generation by a common-fibre gcd,
Riemann--Hurwitz arithmetic, the same-fibre radial pole/unit pattern,
finite field-reduction tests for powers 1 through 8, reduced eigenvalue
exponents, and monomial-chart inertia/residue factors. Fraction/Horner
interpolation is independent of the symbolic differentiation used to form
the Wronskian. Exact field reduction is independent of the universal
same-fibre divisor proof.

| (m,n,E) | N | rho | I | Wronskian C0 |
|---|---:|---:|---:|---:|
| (2,3,1) | 6 | 4 | 2 | -3 |
| (2,5,1) | 10 | 6 | 4 | 15/4 |
| (2,7,1) | 14 | 8 | 6 | -35/8 |
| (2,9,1) | 18 | 10 | 8 | 315/64 |
| (3,4,1), fixture a | 12 | 6 | 6 | 24 |
| (3,4,1), fixture b | 12 | 6 | 6 | -36 |
| (2,3,2) | 12 | 9 | 3 | 9 |
| (2,3,1), scaled | 6 | 4 | 2 | -18 |

The scaled example has Lambda=9/8; all other fixtures have Lambda=1.
These are angular contact fixtures, not claimed polynomial Keller
realizations. The separate rational Keller control has a nonpolynomial Q
and must never be promoted to a plane JC counterexample.

The universal no-power statement is proved for every q>0 in Lemma 3.2
of `01-clean-theorem.md`. None of the finite computations is offered as
a substitute for that proof.

## Actual repository-gate startup failure

The pinned main `4e547206fa4cb54efb3dbe521851959da1bd8575` already has
incompatible gate and graph schemas. I materialized the two exact files
through connector reads and verified their Git blob hashes:

    scripts/gate.py:
      4ab66bc9e7f01868e0dbd5d167b3799531eb5ac5
    docs/proof-graph.yaml:
      af8b1e0f89d2bb395d554a907426a6b20a31f2bd

Executing `python3 scripts/gate.py --freeze` in that two-file snapshot
exited 1 before any other repository file was read:

    AttributeError: 'str' object has no attribute 'get'

The graph's `nodes` value is a mapping. In `load_graph_nodes`, the gate
iterates it as though it were a list of dictionaries; `is_live` calls
`.get` on the first string key. `gate-startup.log` preserves the actual
trace. This is a minimal exact-source startup reproduction, **not** a
complete repository checkout or a completed repository-wide gate run.

No unrelated global gate/parser repair was made in this mathematics
worker branch. The checker passes independently, but repository
promotion/freeze is pending. In particular, this packet does not assert
`GATE PASS`, does not write fictitious `gate-run` provenance, and does not
change H9/H10/globalization statuses.

## Evidence handoff

`evidence-manifest.json` pins the final new proof, review, checker and
execution outputs by SHA256. This is a reproducibility manifest, not a
replacement for the controller's frozen-check registry. The graph marks
`SOL_NO_GLOBAL_EIGENFUNCTION` as `independent_review_PASS_freeze_pending`.
The original Sol proof with 07a is independently reviewed PASS; the new
minimal same-fibre derivation is supplied for promotion at its exact scope.

Controller action: repair/register the current graph-to-gate interface,
register this checker and its proof/review files, then perform the normal
promotion gate. No assertion is made that this audit supplies the
separate rational-globalization theorem.
