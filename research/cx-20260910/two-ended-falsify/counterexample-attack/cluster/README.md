# Distributed exact search: canceled after mathematical exclusion

Both arrays were canceled after the independently reviewed
[family proof](../strategy/axis-residual.md) excluded every case from
counterexample search. Completed and partial outputs remain at the remote
paths below. `stopped-snapshot.json` records execution checkpoints; its
counts are NOT imported independent certificate coverage. Do not restart
this closed counterexample domain merely to complete its enumeration.

The remaining text records the submitted job specification.

Explicitly requested by the user on 10 September 2026. These jobs extend
the locally completed and independently verified bounded search; they do
not inherit its verdict for uncomputed cases.

Family: P=x+x^32 y^40+c x^r y^s+d x^u y^v, with two distinct lower
exponents in [0,31]x[0,39] excluding (0,0),(1,0), and c,d independently
in {-1,1}. There are 1278 allowed exponents and 3,264,012 cases. Q ranges
over ALL complex polynomials in [0,48]x[0,60], via exact rational linear
elimination of [P,Q]=1. The interior window retains the pure extreme rows.

| Cluster | Slurm array | Global shards | Concurrency cap |
| --- | --- | --- | --- |
| scluster | 2599442 | 0–127 | 16 |
| acluster | 21749731 | 128–255 | 16 |

Each array has 128 tasks. Each task requests one CPU, 2 GiB, and 20 minutes.
Cases are partitioned by case_id modulo 256. The internal shard deadline
is 1100 seconds; an individual solve is limited to 10 seconds. A timeout
is explicitly unresolved, never an exclusion. A Slurm-killed task without
a final status is incomplete. The shard may exhaust enumeration while
still having unresolved individual cases; both fields must be checked.

Remote root on each cluster:

    ~/jc2/research/cx-20260910/two-ended-falsify/counterexample-attack/cluster-20260910/

Each task writes runs/SHARD/certificates.jsonl.gz, progress.json, and a
final status.json if it reaches its bounded exit. Slurm logs are in
logs/ARRAY_TASK.log. The exact search implementation is ../sparse/search.py;
the other submitted files are shard.py and run.sbatch in this directory.
Both hosts use python-flint 0.9.0. On each host, the positive oracle P=x
recovered the exact mate Q=y before submission.

No exclusion count from these jobs is promoted until the actual returned
certificates pass independent local verification. A candidate also needs
direct differentiation in the ORIGINAL plane followed by a rigorous
noninvertibility certificate. A candidate flag is not a JC2 counterexample.

These are bounded CPU searches; no GPU acceleration or universal
coefficient coverage is claimed. Novelty has not been established.
