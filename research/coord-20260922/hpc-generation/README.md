# HPC generation falsifier (23-24 September 2026)

These are bounded computational searches, not proof of FF(C) or of a universal
clean-chamber statement. `env.sh` points at the read-only cluster checkout and
the reviewed R1 chain code. `run_task.py` performs chamber walks; `run_ff.py`
scans finite-index complement actions. `collect.py` and `collect_ff.py` print
compact summaries from the resumable JSONL results.

Runs are at `~/jc2run/runs/hpc-generation/` on both `acluster` and `scluster`:
`ch1` on scluster and `ff1` on both. Their Slurm logs, JSONL results and flags
remain on the clusters. The code is copied to `~/jc2run/hpc-generation/`.

At the 24 September 00:15 CEST check, `ch1` had 389 complete and 58 partial
walks among 714 records. Five complete walks were flagged by the collector;
these are numerical/combinatorial candidates requiring exact replay and scope
checks. `ff1` had 464 records on acluster and 504 on scluster, with no
replay-confirmed node-rule action of defect at least one. Three GAP errors on
each cluster and unfinished jobs remain unresolved. No graph status follows
from these counts.

The `hpc-algebra` campaign is separate. Its C fullspace search was held by a
failed smoke control; the repaired gate uses an exact target-Jacobian witness
for the `xk, k=3` positive case while retaining the full-depth engine check.
