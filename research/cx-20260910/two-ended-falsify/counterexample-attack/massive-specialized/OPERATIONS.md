# Frozen campaign and escalation operations

The immutable domain and proof of its exact aggregation are in DESIGN.md.
Controller integration owns source promotion, git operations, cluster job
IDs, and approval of any additional theorem predicate. Worker-generated
proof files remain author proofs until that review is recorded.

Build with `c++ -O3 -std=c++17 kernel.cpp -o kernel`. Run
`python3 oracle.py ./kernel` on each architecture before submission. Binary
hashes can differ between compilers/architectures; source and binary hashes
are recorded separately. The independent oracle uses binomial products and
column-space elimination, while production uses a coefficient recurrence
and row elimination.

The full 256-shard partition uses 16 shards per sector/sign. On the first
cluster use `TASK_OFFSET=0`, on the second `TASK_OFFSET=128`; each local
array is 0..127. A pilot may set RUN_ARGS to `--limit 100000` and a distinct
RUN_ROOT. A full campaign leaves RUN_ARGS empty. Do not reuse the same run
root with a changed interval or source hash. RUN_ROOT defaults to `runs`.
The kernel is native CPU code; neither GPU nor Python symbolic expansion is
used for the billions of early cells.

`run.py` closes each immutable interval in chunks. Every tested cell gets a
two-byte certificate: zero means survivor; otherwise the set bits choose an
8-row nonzero minor. All masks are structurally checked and one nonzero minor
per chunk is reconstructed independently. The masks are compressed and
hashed; rational refinements retain exact row functionals. Exhaustive
independent replay of every modular certificate has NOT been performed merely
because the sampled runtime checks pass. Report computed exclusion coverage
and independent replay coverage separately.

Chunk records include exact [start,end) bounds, weighted tuple counts, source
and executable hashes, artifacts, and a completed status. Interrupted chunks
without a record may be rerun; completed chunks must match every recorded
hash before reuse. The exclusive main-run lock prevents duplicate workers;
a stale lock after Slurm termination requires inspection of its recorded
host/PID before removal. Unresolved cells and timeouts remain uncovered.
This is a restart protocol, not an assertion that a scheduler termination is
an exclusion. New source changes require a new immutable run root.

The following command processes all currently available unresolved chunks of
one shard:

    python3 followup.py runs/SHARD --output followup --seconds-per-tuple 60

It expands a specialization cell back to exactly its original coefficient
tuples, with canonical tuple IDs and exact convolution weights. All Laurent
tail coefficients and all original Q-descent coefficients are equations in
the twelve effective Magnus constants and eta. An exact affine rational solve
retains eta and rejects it if forced zero. A selected solution is substituted
into EVERY equation, then Q is reconstructed in C[x,y] and the original
Jacobian is directly differentiated. Symbolic deadlines remain unresolved.
No floating arithmetic is used at any stage.

A full-equation plane candidate creates `followup/HIT.json` atomically and
returns immediately. Other follow-up workers poll this shared path before
each tuple. The controller should then stop the distributed campaign and
obtain independent exact verification of the candidate and a polynomial
inverse/noninvertibility certificate. The native early sieve cannot itself
produce a plane candidate. Its survivor messages are not hits.

The full compiler's behavioral controls are in check_followup.py. They retain
the exact Laurent control W=t^2-v^-2, A=W^2+vt, including nu8=-3/8, and
verify its nonzero scalar tail and original pole. They also distinguish a
consistent power family with eta=0 from a Keller candidate, verify exact row
certificates, reject corruption, compare all full-tail columns through an
independent binomial compiler, and check cell weights and tuple expansion.

The coefficient-order identity N=L-1+2d+e is an escalation observable only
once a full exact branch satisfies its hypotheses. No random early failure
is assigned an order defect. A candidate output explicitly records that
order/Smith and noninvertibility diagnostics remain pending; omitting a
meaningless pre-branch computation is not a weakened exclusion gate.

No paper, external repository, or this campaign is claimed to cover all
polynomials over C. The external ledger's accepted no-retry sectors are
avoided by the declared post-125 degree choices. All complex Magnus constants
are covered by a successful cell certificate, but the companion degree is
the declared q=9 sector; this does not exclude arbitrarily higher companions.

The controller approved the linear-remainder lemma as a provisional locally
proved skip predicate, with independent mathematical review still pending.
`followup.py` skips high-zero cells accordingly. Preserve the original run
records and generate a separate theorem overlay with

    python3 apply_predicate.py runs --output predicate-overlay.json

This records exact resolved cell IDs/weights and any remaining cells, without
turning theorem applications into extra enumerated or independently reviewed
cases. Re-run the overlay after new chunks arrive; the output is a derived
snapshot of immutable input records.
