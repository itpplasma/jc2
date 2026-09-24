---
execution:
  mode: lane-depth
  bank: docs/lane-queue.yaml
  primary: ROW8C_GEOMETRY
  lane_order:
  - ROW8C_GEOMETRY
  - W16
  - SOURCE_AUTOMORPHISM
  - UFC
  - ROW8C_TOPOLOGY
  - COVERING_GLOBAL
  - G14
  - B0
  - VALUATIVE_DYNAMICS
  - NEWTON_LINK
  - OPEN_SURFACE
  - POISSON
  - KALIMAN
  model: Luna
  leads: 7
  children_per_lead: 7
checkpoint: '2026-09-27'
---
# Lane-first execution

Fill the primary lane before borrowing idle slots from the ordered reserves.
Keep running frozen packets, including legacy assignments, until safe handoff.
The controller applies `docs/agent/queue-lifecycle.md`; query `--dispatch` with
observed runtime to fill useful capacity, and `--job ID` for one capsule.

Mathematical status and candidate AND/OR logic remain in the proof graph.
The execution bank owns concrete jobs; this file owns only order and capacity.
Row8c geometry targets the distinct-image sector, not unrestricted JC2.
