# Independent Luna review: III* (L) full support-plus-excess census

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for the exact census through degree 12 and the stated actual-source budget application. |
| Frozen input | Base `5808ce0a0fff3be9221cfc5b51e5dbba77f22382`; author `proof.md` SHA256 `4e8c1f4778256e122bdfad5e412219b2c761e903f89e618ab07b21fd643f7990`; patch SHA256 `164f5b17ccdb3a97d989c352b76dc63fa5b0cdfb73f952bda6b7260053900584`. Manifest hashes for the packet files and cited presentation inputs match. |
| Claim reviewed | For the literal reviewed (L) complement presentation, no transitive both-active action of degree 2 through 12 satisfies the based node conditions, cusp K2 condition and necessary source support-plus-excess budget. |
| First bad bridge | None in the scoped chain. Extending the observed budget margin beyond degree 12, or concluding all-degree exclusion of (L), is unsupported and explicitly disclaimed. |
| Enumeration boundary | Completeness through index 12 rests on GAP `LowIndexSubgroupsFpGroup` over the exactly isomorphic simplified presentation. The independent replay verifies each exported action against the original presentation, but is not a second census algorithm. |
| Independent oracle | `oracle.py` SHA256 `dcbae7b611c81d096a8f27df165da631ba59cfeab60c7e46b28f1388e16af6a9`; it parses the original relators and LOC words and independently evaluates all exported permutations. |
| Controls | The hostile degree-nine support-only action remains valid under relators, node disjointness, K2 and activity, with support sum 8; adding its cusp excess 3 gives 11>8, so it is correctly rejected by this packet's budget filter. |

## Literal presentation and replay

The packet is pinned to the reviewed `L_c1.g` presentation: six generators, 21 unsimplified relators, and seven based local entries. The C and D strand labels used by the export agree with the presentation (`[3,4,5]` and `[1,2,6]` in one-based indexing); the selected component meridians are `x2` and `x0`. LOC entries 1 and 3 are the mutual nodes, entry 4 is D's self-node, and entry 5 is C's cusp. The packet retains each original based word. The nonzero-parameter family is represented by the reviewed scaling orbit, so the exact presentation scope is the whole (L) stratum at this topological contract.

My oracle reparsed the literal words and independently evaluated each of the 33 tuples using tuple permutations. All six images in each tuple are valid permutations. All 21 relators evaluate to identity, every action is transitive and both selected meridians are nontrivial. At every exponent-2 LOC entry the two supports are disjoint. At the cusp, every nontrivial orbit has one nontrivial selected-meridian cycle length, as required by K2. These checks reproduced the census totals: degree 6 has 2 actions with `(support sum, excess)=(6,2)`; degree 9 has 6 actions with pairs `(8,3)` or `(9,3)`; degree 12 has 25 actions with pairs `(10,4)`, `(11,4)`, or `(12,4)`. The minimum value of `support sum + excess - (mu-1)` is 3 in every represented degree.

The extra GAP pass is a replay of the same 33 exported actions, not a separate completeness algorithm. The enumerator uses `IsomorphismSimplifiedFpGroup` to preserve the original group and `LowIndexSubgroupsFpGroup(Hs,12)` to enumerate subgroup classes through index 12, then maps coset actions back to all six original generators. The GAP logs report 721 nontrivial transitive classes, 516 both-active classes, and 33 node-filter survivors; its filter reports `[721,516,33,33,0,0]` across all, active, K1, K2, budget, and final filter counts. Since transitive actions up to relabeling correspond to conjugacy classes of point stabilizers, this is the right finite census mechanism. The Python oracle independently checks all exported survivors but cannot independently certify that GAP omitted no low-index subgroup. This dependency is properly stated in the claim.

## Source budget and hostile control

The filter's K3 is the reviewed necessary source inequality `|supp(m_C)|+|supp(m_D)|+E_min <= mu-1`. Its scope depends on the bb6 local source dictionary and the Riemann–Hurwitz conversion from the registered missing-prime/residue budget; permutation enumeration alone does not prove it. Those exact inputs are the reviewed bb6 proof/Opus review, together with the fresh Luna review of the degree-nine support-only counteraction. Under that contract, the cusp term is a lower bound obtained orbitwise as `|O|-m_O`, with K2 providing the common nontrivial cycle length `m_O`. Fixed sheets are not treated as additional ramified support. I found no mismatch between that contract and the packet's implementation.

The hostile control is correctly handled: its literal action has support 8, passes all K1 node checks and K2, and has cusp excess at least 3. It is therefore not a source action because `8+3>9-1`. The packet does not repeat the retired claim that node disjointness alone forces support at least the degree, and it makes no all-degree inference from its finite margin.

## Disposition

Accept the packet as **EXACT-COMPUTATION-SCOPED** for degrees 2 through 12 on the literal (L) presentation, conditional on the recorded GAP low-index census and the inherited reviewed source-budget contract. There is no actual Keller counterexample and no all-degree exclusion. The broader III* (L), `mu>=13` problem remains open. The run-status file records zero exit codes for export and both filters; my independent replay completed successfully.
