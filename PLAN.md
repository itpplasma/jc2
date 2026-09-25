---
execution:
  mode: lane-depth
  bank: docs/lane-queue.yaml
  primary: W16
  lane_order:
  - W16
  - ROW8C_GEOMETRY
  - UFC
  - SOURCE_AUTOMORPHISM
  - COVERING_GLOBAL
  - ROW8C_TOPOLOGY
  - B0
  - G14
  - OPEN_SURFACE
  - VALUATIVE_DYNAMICS
  - NEWTON_LINK
  - POISSON
  - KALIMAN
  model: Luna
  leads: 7
  children_per_lead: 7
checkpoint: '2026-09-27'
---
# Lane-first execution

User-requested reprioritization at the 25 September refill: W16 is primary;
Row8c remains a viable first reserve, not an exhausted or disproved lane.
The evidence and exact refill decisions are recorded once in the bank.

Preserve all in-flight frozen packets. Reassign only vacancies at safe
handoff; fill primary work before borrowing from the ordered reserves.
Run `proof_context.py --dispatch --runtime PATH` with observed occupancy,
and `--job ID` for the exact capsule. An unobserved dry plan is not a claim
that agents are running. Keep the useful 7-by-7 Luna target.

Proof status and candidate AND/OR logic remain solely in the proof graph.
The new W16 equality argument is a review candidate, not an accepted input.
