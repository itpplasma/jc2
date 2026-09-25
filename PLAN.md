---
execution:
  mode: marginal-gain
  bank: docs/lane-queue.yaml
  objective: maximize_jc2_marginal_gain
  model: Luna
  leads: 7
  children_per_lead: 7
---
# JC2 execution

Allocation is derived at every handoff from the current proof graph, queue state,
reviewed outcomes and observed occupancy. Lanes are namespaces, not priorities.
There is no primary lane and no manual lane order.

Use `python3 scripts/proof_context.py status`, `dispatch`, or `job JOB_ID`.
`dispatch` greedily assigns each next free slot to the highest current marginal
gain and recomputes diminishing returns after every assignment. Running frozen
work is preserved until handoff. Proof status and AND/OR logic remain solely in
`docs/proof-graph.yaml`.
