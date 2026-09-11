# Block-indexed p,q proof miner

This search follows the new exact identity

    F_p = -(L/p) F_1,

and the block rule (k=(p-1)i+pj-r). It samples the complete normalized
tail system for many (p,q,beta,s) families, retaining every effective
Magnus column and recording first nonzero column orders, ranks, and any
modularly consistent coefficient vector.

The first campaign covers the (p=2d,q=3d) chain and a broad (p<q<2p)
grid. Each case is run in dense, sparse, zero-(E), and one-monomial-(E)
modes. The records are intended for interpolation and conjecture mining:
patterns may suggest a universal block-indexed syzygy, but modular
inconsistency is not a characteristic-zero proof and a consistent record is
not a scalar survivor until it is replayed over exact characteristic zero and
then checked against source descent.

## Active campaign

The manifest contains 1,392 tasks, each with 24 random samples and a
reproducible seed. It was split across scluster job `2617809` and acluster job
`21750371`, with 16 workers per 32-CPU allocation. The exact submission and
source hashes are in [launch.json](launch.json) and [manifest.json](manifest.json).

Before submission, the universal block checker passed 3,171 exact assertions
over (2\le p\le17), (p<q<2p), and the (3/2)-placement formulas. This
checker validates the algebraic identity; the cluster search is only for
discovering further identities and exceptional rank patterns. The completed
campaign produced 33,408 verified samples, zero modularly consistent tails,
and full rank in every sample. See [pattern-report.md](pattern-report.md) for
the extracted order skeleton and its exact replay checker.

Workers now emit a receipt beside each output. `repair_receipts.py` records the
same receipt for an older output set, and `aggregate.py` refuses artifacts
whose receipt hash does not match.

The follow-up [massive campaign](massive-README.md) raises the sample count to
4,089,600 and keeps every order vector in compressed artifacts.
