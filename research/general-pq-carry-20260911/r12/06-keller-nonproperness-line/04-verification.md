# R12-06 verification and integration record

2026-09-16. Assigned branch:
`worker/r12-06-keller-nonproperness-line-20260916`.
Base and rechecked controller main:
`4e547206fa4cb54efb3dbe521851959da1bd8575`.
Written results and regression checker were pushed in research commit
`b6af2e5d330267e5dbf59606f695c1d704941a1a`, following the working-packet
commit `65a15654a6d85b42b1a91f37d4d8fcbe93e9f4a1`.
The following integration commit adds the scoped dashboard/graph edits and
this verification record. No worker changes were pushed to `main`.

## Mathematical evidence

Notes 01-03 contain the arguments. Their status is **AUTHOR PROOF**, pending
independent mathematical review. The external inputs are quoted explicitly,
not silently promoted to proofs in this packet. The retained-sheet and
pencil-certificate EXISTENCE statements remain OPEN. No unrestricted JC2
proof, Keller counterexample, H9 closure or H10 closure is claimed.

The exact checker was executed successfully:

    python3 research/general-pq-carry-20260911/r12/06-keller-nonproperness-line/check_r12_nonproperness_line.py

It reports **PASS, 230683 assertions**. `check-results.json` records the
individual groups and expressly lists what is NOT proved. Independent
formulations include implicit elimination versus parametric intersection,
homogeneous tangent cones versus parameter orders, explicit finite sets
versus bit masks, generated monodromy orbits versus fixed points, and
covering Euler characteristic versus Riemann-Hurwitz.

The finite-set counts are regression calibrations, not a substitute for the
written universal union-bound proof. Numerical monodromy and pencil data
are not asserted to be realizable by a Keller map. All four inverse
identities were checked on four explicit polynomial automorphism fixtures.

## Content identity and scoped graph validation

Local files were materialized from connector reads and the new written work;
GitHub network operations used the connector. Before editing, the baseline
PLAN and graph were verified byte-for-byte by Git blob hashes:

    PLAN.md                391f35d2deda4be961767740aa1f3bdb8056fd32
    docs/proof-graph.yaml   af8b1e0f89d2bb395d554a907426a6b20a31f2bd

For each newly uploaded proof/checker blob, the returned GitHub SHA matched
the local content SHA. `verification-manifest.json` records SHA-256 and Git
blob hashes for the integration files; it does not include itself or the
previously committed working packet. Recheck with:

    python3 research/general-pq-carry-20260911/r12/06-keller-nonproperness-line/check_r12_integration.py

The compact graph was parsed and references validated. Every original node
except the deliberately clarified NONPROPERNESS_LINE node was compared
against the baseline and preserved; every original critical path was
preserved. Six new nodes and two alternative edges were added. Both new
universal producers remain OPEN, all new proof nodes remain review candidates,
and the terminal inverse/Lean nodes remain BLOCKED.

## Repository-wide gate: attempted, baseline failure reproduced

The unchanged `scripts/gate.py` was also materialized from the connector and
verified to have its original Git blob hash:

    4ab66bc9e7f01868e0dbd5d167b3799531eb5ac5

The command `python3 scripts/gate.py` was executed with the byte-identical
UNMODIFIED baseline graph, and again with the updated worker graph. Both
exit with code 1 BEFORE checker discovery:

    load_graph_nodes -> is_live
    AttributeError: 'str' object has no attribute 'get'

The reason is reproducible: the R11 compact graph has `nodes` as a mapping,
while the legacy loader iterates it as a list of node dictionaries. The logs
are `gate-baseline.log` and `gate-worker.log`. This reproduction uses a local
materialization of the relevant files, not a claim that an entire repository
checkout and all its historical checkers were executed. The failure occurs
before the gate consults those other files.

After a loader migration, its legacy uppercase status filter and file-field
discovery will also need to be reconciled with the compact graph schema.
This lane does not silently rewrite global gate semantics or claim a global
gate PASS. No proof-map build or registered frozen-check promotion occurred.
Direct regression execution and scoped integration validation are separate
from that blocked controller gate.

## Integration guidance

Read 01 for the invalid avoidance mechanism and corrected infinity test;
02 for the proper-component/retained-sheet theorem and exact losses;
03 for central-pencil irreducibility, overlap-corrected Euler accounting,
additional conditional consumers and the exact remaining producer.

Preserve these scope labels when integrating the branch. In particular,
`S!=empty => every line meets every component` is not an unconditional
counterexample to the universal LINE assertion, and a passed finite checker
is not a construction of a retained sheet.
