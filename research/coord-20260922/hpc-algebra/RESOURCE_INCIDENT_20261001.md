# JC2 cluster memory incident

October 1, 2026. Chris requested investigation and repair of aCluster/sCluster
jobs exhausting node memory. Scheduler queries identify the active offenders
as the JC2 algebra campaign, not RMP proposal calculations.

| aCluster array task | Requested CPUs / memory | Recorded peak RSS (KiB) | Disposition |
|---|---|---|---|
| 21792304_0 / batch 21792309 | 1 / 8 GiB | 390591584 | cancelled; cell88_nosq STOP retained |
| 21794772_6 / batch 21794780 | 1 / 8 GiB | 389813492 | cancelled; cell88 STOP retained |
| 21794772_13 | 1 / 8 GiB | not separately captured before cancellation | cancelled with its array |
| 21758230_2 / batch 21759099 | 2 / 16 GiB | 566577984 | cancelled; existing state.json.gz retained |

Dependent merges 21792305 and 21794773 were also cancelled so they cannot
continue the unsafe chains. The post-cancellation queues on both clusters are
empty for ert. `scontrol show config` on both reports `CR_CORE`, unlimited
memory defaults, and linux accounting. Job TRES include CPU/node/billing but
omit memory. Explicit --mem therefore was not adequate protection here.

The repaired algebra entry points enforce explicit requests, a conservative
CPU-to-memory ratio, per-process hard virtual-memory limits, and a process-tree
RSS watchdog. Five behavioral tests cover refused unbudgeted launches,
understated CPU reservations, ordinary exit status, oversized allocations,
and several individually admissible children exceeding the aggregate budget.
Only resource handling changed. No mathematical status, checkpoint, or
scientific result was promoted, deleted, or rerun by this repair.

Deployment and live verification: repaired scripts deployed to both clusters,
with stopped runs kept stopped. Jobs 21804864 (aCluster) and 3000096
(sCluster), each 1 CPU / 512 MiB / 3 minutes, completed with exit 0 and
all five checks passed. The first aCluster test used three 28 MiB allocations,
which did not reliably exceed its 90 MiB test budget; the allocation oracle
was corrected to three 35 MiB allocations. Each fits the per-process cap,
and the allocations alone now exceed the aggregate cap on both platforms.
The site scheduler configuration itself has not been changed.
