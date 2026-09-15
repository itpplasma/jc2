# R10-01 resumed source-class delivery

Branch: `worker/r10-01-h9-global-defect-20260915-resume-sourceclass`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Universal H9: **OPEN**. Auxiliary results: **AUTHOR PROOF, unreviewed**.
No project-level promotion, shared dashboard edit, or claim of JC2 closure.

## Read in order

1. `working-packet.md`: immutable terminal goal, current first gap and ownership.
2. `001-source-defect-obstruction.md`: complete source/defect row identities,
   nonresonant cokernels, degree-adapted membership and source resonance.
3. `002-fixed-defect-source-rigidity.md`: uniqueness and exclusion of every
   coupled repair of the R9-02 control preserving its COMPLETE defect.
4. `003-canonical-source-of-global-defect.md`: canonical source attached to
   each complete defect at a fixed marked terminal contact.
5. `004-finite-marked-defect-consumer.md`: proved finite stopping bound and
   exact original polynomial-image/endpoint/source criterion.
6. `005-base-change-and-nilpotent-source-audit.md`: explicit polynomial
   inverse certificate, all-ring reconstruction, and exact doubled-point
   calibration showing why nilpotents and nonlinear obstruction matter.
7. `006-execution-and-handoff.md`: commits, source pins, sibling overlap,
   checker hashes and results, scope restrictions, and exact continuation.

## Replay

From the repository root:

```sh
python3 research/general-pq-carry-20260911/r10/01-h9-global-defect/check_source_defect_obstruction.py
python3 research/general-pq-carry-20260911/r10/01-h9-global-defect/check_005_base_change.py
```

The first suite reports 346 assertions. The second replays those and adds
193 new assertions: 539 distinct assertions in all, zero failures in the
recorded run. It also checks inverse source maps, complete radial bounds,
both opposite-face cases and finite-prefix rejection. Each script writes a
JSON result record beside itself. Predictions were committed before this
run's execution. Finite regression is not a universal proof or a review.

## Exact unresolved target

Prove universally that no original polynomial defect satisfies every
condition of 004 Theorem 12 with the complete H6/U1 marks and kappa nonzero.
The conditional assembly implication is supplied; its universal emptiness
premise is not. The independent radial-boundary PASS reported by R10-08 does
not discharge this positive-contact premise. No fixed-parameter computation,
source-class definition, nonreduced calibration, or fixed-defect exclusion
is substituted for it.

The originally requested unsuffixed branch belongs to a separate run and
was not modified. This directory is a worker proof packet, not a substitute
for main's PLAN, proof graph, registration queue or integration gate.
