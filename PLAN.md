---
execution:
  bank: docs/lane-queue.yaml
  model: Sol
  leads: 7
  workers_per_lead: 7
---
# JC2 execution

Execution is fixed: seven Sol leads with seven worker obligations each. The scheduler
chooses coherent consumer bundles automatically; lanes are namespaces only.

The only manual scheduling input is `leverage_prior` in
`docs/lane-queue.yaml`: one integer 0-5 per proof consumer, reassessed during
strategy review or queue replenishment. It is leverage, not a success
probability. No other priority, rank, score, lane order or quota is allowed.

Use `python3 scripts/proof_context.py status`, `dispatch`, or `job JOB_ID`.
One lead manages one consumer. Its seven workers come from one anchor package
when possible and otherwise only from other packages with that same consumer.

Proof strategy: `docs/research-programme.md`. Capacity is a ceiling, not a
requirement to invent work. Dispatch launches nothing; observe runtime ownership
before assigning any proposed capsule.
