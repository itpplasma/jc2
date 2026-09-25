# Research execution rules

## Scheduling

Execution is always 7 Luna leads x 7 workers. The only manual scheduling datum
is `leverage_prior[CONSUMER]` in `docs/lane-queue.yaml`, an integer 0-5.
Review it when strategy is reassessed or the queue is replenished. It represents
current expected leverage on JC2, not a probability or theorem status.

Everything else is automatic:

1. remove blocked/done/retired/gated capsules;
2. group runnable capsules by proof consumer;
3. form a seven-worker bundle, taking one anchor package first;
4. value jobs by the consumer prior, a small bonus for a pending decisive
   review/narrowed continuation, and a penalty for retired sibling mechanisms;
5. choose the best bundle for the next lead;
6. reduce the value of assigning another lead to that same consumer and repeat
   until seven coherent leads are filled.

One observed lead may contain only one consumer. Runtime records mixing consumers
under one lead are invalid. If seven full coherent bundles cannot be formed,
report underfill and replenish rather than mixing unrelated jobs.

No other manual priority/rank/score/success-probability field is allowed.

## Replenishment

Replenishment occurs on explicit request or when observed capacity cannot form
seven full bundles. Consume current results, retire exhausted mechanisms, add
new source-specific tests, and reassess the consumer leverage priors once.
Do not create per-lane quotas or 49 jobs per lane.

## Evidence

A runnable capsule names a concrete claim, consumer and falsifier. `narrowed`
means execute the new discriminator. A checker, finite search, model agreement,
or clean CI never promotes a theorem. A fresh reviewer reconstructs decisive
mathematics or returns the first bad bridge. Only the controller changes
authoritative status. Formulation sharpness L0-L5 is descriptive only and never
feeds scheduling.
