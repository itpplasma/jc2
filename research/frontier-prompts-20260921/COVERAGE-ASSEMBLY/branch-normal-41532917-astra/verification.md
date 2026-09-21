# Publication and verification receipt

21 September 2026. Author receipt only; no independent review of this packet.

## Commits actually published to main

- Initial isolated checkpoint: 7b056900a3eecd9deaf0aca4a42f0e0aed390bc7.
- Paper proofs (proof.md, assembly.md, controls.md):
  4caed2e1cd21ecc8a422bd60aaee04cf80194825.
- Exact checker, receipt, integration, review request and frozen checkpoint:
  22358f2f5b98beaef4ac4ade649c9f7626fc6fd7.

The latter two were committed with the Git-data API and published by
update_ref(force=false). Each was immediately returned by a subsequent
refs/heads/main read. Before publication, trees were rebuilt on newer main
parents rather than replacing concurrent work. One attempted update to
1b4d96faa6f45d5ddc1489f55f6b72958129cad1 was REJECTED as non-fast-forward;
that rejection is not a successful publication. The final rebuilt commit
22358f2f was accepted. Shared PLAN.md and proof-graph.yaml were not edited.

At commit 22358f2f the lane directory is tree
81185ecb4b3501e9e0491f3f3796341b62109d98. Its complete Git-tree listing
(truncated=false) was fetched. All ten files' Git blob hashes and byte
lengths match the locally executed/frozen files, including freeze.json.
The nine entries inside freeze.json were also recomputed locally and match
both their SHA-256 and Git-blob hashes. This receipt is additional to that
freeze, avoiding a self-referential manifest.

Latest dependency comparison before preparing this receipt:
22358f2f5b98beaef4ac4ade649c9f7626fc6fd7 ->
30a55eb862daf242c7563f95eafc42bac3e0c2b8, ahead by four commits, behind zero.
Only other-lane review files and Fable's conditional assembly changed;
none of this packet's frozen proof dependencies or owned files changed.

## Final execution replay

The final stored check_coverage.py was run again in scratch:

    python check_coverage.py > /mnt/data/coverage-replay.json
    cmp checks.json /mnt/data/coverage-replay.json
    python -m py_compile check_coverage.py
    python check_coverage.py --mutate full-local
    python check_coverage.py --mutate resultant

The positive run, byte-for-byte receipt comparison and py_compile succeeded.
Both named mutation executions returned 1, at their intended assertions.
Python 3.13.5, SymPy 1.14.0. No repository-wide gate or Lean run occurred.
No local repository clone or local git push is claimed: publication used
the connected GitHub APIs, while computation used /mnt/data/jc2-coverage.

## Incoming work inspected without promotion

At 22358f2f the full new Fable cross-model review of C284--285 was read:
research/final-assembly-20260921/
cross-model-review-same-tube-chain-fable-20260921.md,
blob a22ee853f0ae1999a42459d451c37571696802d6.
It preserves the existing node-plus-unibranch scope and confirms the
pathwise retained-set transport used here. It is NOT a review of this new
multibranch packet.

The corrected R1-TUBE/session-astra-two-critical/two-critical-repair.md
was read in full, blob e539a39ba7be91ee15546a19a5b1147a9e4c8cab. Its general
real-frontier transport step was withdrawn; only the stated realification
and narrower replacement programme survive. This packet never used the
withdrawn generation claim.

The following incoming integration interfaces were read, not their full
new proof bodies, so none is imported as an independently verified theorem:

- UNION-CORE/orbit-index-e02e8a88-astra/integration.md,
  blob 7f716db67fefb1387591a1d524aa83bac32b5570: orbit-index consumer and
  a restricted finite-fibre producer, universal union frontier still open.
- INFINITY-DEFORM/normal-order-a0701b79-astra/integration.md,
  blob 8630031dbbfb603c6d6b9a5af6782ade4115f020: enlarged protected family,
  with its shear-only residual explicitly open.
- INFINITY-CORE/integration.md,
  blob 9be01f8b4aea97a497ae83a901260119549889f7: an explicit six-sheet
  target-family source exclusion, not arbitrary-level coverage.

These preserve, rather than discharge, the universal producer still missing
from assembly.md. They were not composed on an imaginary common source.

## Status and first remaining implication

The new direct single-center multibranch exclusion and branch-normal
common-sheet consumer are AUTHOR-PROOF, independently unreviewed. The
normalization adapter and legal irreducible degree descent have the same
status. The four inverse identities are established in the paper only
AFTER an independent original-degree-one conclusion.

For residual sources, prove actual transitivity of the selected branch-normal
subgroups in their exact own-component tube frames on the original sheets,
or provide another complete-source obstruction. Normal generation,
componentwise application to a union, or an arbitrary-degree infinity
classification is not supplied by this receipt. Unrestricted JC2 remains
OPEN in this packet.

A subsequent refresh to b169331cba7509303a27aa05f5676eddf179d76f added
`g1-multibranch-scope-closure.md` in this lane. That incoming note was read
and preserved, not overwritten or counted as a commit authored in this
session. It reconciles C265--266's already-reviewed multibranch conductor
scope, which is separate from C284--285's restricted full-local consumer.
It does not independently review this packet's new theorems.
