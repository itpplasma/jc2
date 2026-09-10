# Fewer cluster allocations with bounded task batches

`batch.py MANIFEST.json --state STATE --workers16 --shard0 --shards2`
executes explicit argv tasks in a process pool. Use separate STATE directories
per allocation/shard. Manifest order modulo the shard count partitions tasks;
duplicate task IDs and duplicate commands are rejected before dispatch.

Each task declares id, argv, timeout_seconds, optional cwd/env, and completion:

    {"json":"/absolute/receipt.json", "statuses":["DONE"],
     "equals":{"index":123},
     "hashes":[{"path":"/absolute/result", "field":"output_sha256"}],
     "provenance":[{"json":"/absolute/spec.json", "equals":{"config":0}}]}

Hash entries may set gzip=true to verify the uncompressed plane bitmap.
Allowed completion status, declared task identity, artifact hashes, and
provenance are checked before any skip. A claimed completion with corrupt
artifacts is held for review without replay. A nonzero process exit is always
an error even if a success receipt exists. Incomplete or failed tasks retain
all worker-owned checkpoints and logs. No output directory is deleted.

Timeout sends TERM and then KILL to the entire subprocess group, including
children that survive the leader. Tasks use one native thread by default;
set worker count to the allocation's CPU/memory budget. Shards are logical
partitions, not new mathematical search domains.

Existing plane workers refuse a pre-existing partial output directory.
Consequently a restarted partial plane task can remain unresolved rather
than resume automatically. This batch wrapper does not alter that immutable
worker contract; interval continuation needs an explicit new command/output
manifest. Exact-line workers retain their existing checkpoint continuation.

Eight independent behavior controls passed: actual side effects and skip,
corruption hold, nonzero exit despite success receipt, preservation on
timeout, TERM-ignoring descendant termination, gzip verification, a real
two-worker process pool, and duplicate-ID rejection. See evidence.json.
The controller's manifests of116+44+176 canceled-pending tasks passed schema
and duplicate checks. This worker submitted or canceled no jobs.
