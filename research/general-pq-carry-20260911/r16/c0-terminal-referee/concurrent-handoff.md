# Concurrent controller checkpoint preserved

2026-09-16. During preparation of checkpoint 4, the controller ref advanced from d2122c66192b08a7f7d88f2eaaa927e2f36f0a11 to cae0df5dcf6fa3c2ddf7ae638458a20ff54702af through four additive commits. The exact compare showed only four new files under independent-03/; no file being updated by this run was changed there.

The new proof-dag.md was read in full. It also concludes OPEN. The four files are preserved byte-for-byte in checkpoint 4, which uses cae0df5dcf6fa3c2ddf7ae638458a20ff54702af as its parent. No concurrent work is deleted, rewritten, or silently promoted.

Preserved blobs:

| File | SHA |
|---|---|
| independent-03/check_cross_lane.py | c14eeca0a1bec5e11089abf9f5920c66a812d77d |
| independent-03/cross-lane-results.json | 69ac84780e88e125a444a8224c34803c1a9088d1 |
| independent-03/finite-end-consumer.md | bd7da2252462eec75886fe9b44ed9e7c2cf0d051 |
| independent-03/proof-dag.md | c7c31d80d1bd66eac7a49e174c7a8e373993e942 |

## Later producer heads reported by the other review

These are quoted provenance from that inspected report, not a new direct ref snapshot or a claim that this execution has audited every added producer file:

| Role | Reported SHA |
|---|---|
| G1 | 908d3567363fadc37e9be13c14e543e670de2ed4 |
| D1 | 5b7b9fd751bc5ed1e337c76055edc844dc4a9b17 |
| P3 | f3e71f95fe54acf27819e0e3b28585dfc9275492 |
| U3 | e7eb4cdb0dbf55b4b3d97c112f8ac70c8888a803 |
| U4 | 1ebfd33a349ff72424da97fc1e1c649aa0a4978b |
| X3 | afd41f02a629375e468125df7761e73b6d20ce49 |
| HC3 snapshot | 03de20aa45f0318fdb711f45db23f8377d23c103 |
| HC3 handoff | 53d9a4fee3f39b298fac675f56ae61234c56ea70 |

Accordingly, the descriptions in branch-sha-table.md and the main worker DAG are explicitly about our S4 audited snapshot. In particular, 'HC3 has provenance only' is NOT a statement about its later reported head.

## Limited reconciliation of mathematical claims

C01, label DUPLICATE: the reported negative-coprime, prime-depth, local different and conditional finite-end conclusions agree with the independently reconstructed R17-R21 and R09-R15 in this packet. They are not counted again as new terminal inputs.

C02, label INDEPENDENT-PASS: the entire actual bottom-(4,5) stratum is excluded as the immediate case gcd(4,5)=1 of the independently proved R18. This scope does not require replaying a bounded HC3 box. It does not exclude bottom-(4,6) or prove positive JD.

C03, label AUTHOR-PROOF: the reported smallest-root necessary form h=c*T*(2w-1)^4 at bottom-(4,6) retains the other review's provenance. Its complete X3 endpoint/root-degree derivation was not independently reconstructed by this execution. The reported statement explicitly leaves the nonlinear rows and higher-root-degree cases open.

C04, label EXACT-COMPUTATION: the concurrent report records its own 285 exact assertions and an imported bounded HC3 coefficient certificate. Those executions are preserved as separate evidence, not claimed as this execution's reruns or added to our 3,231-assertion count. Their finite scopes do not prove an unbounded theorem.

No reported new claim supplies an actual bracket-one pair, universal finite-end unramifiedness, a full finite stable lattice, universal JD, arbitrary-plane coverage, or universal attachment exclusion. The six terminal compositions therefore remain open in both records. The subsequent scheduled review should consume BOTH this checkpoint and independent-03 before reviewing newer producer heads.

OPEN
