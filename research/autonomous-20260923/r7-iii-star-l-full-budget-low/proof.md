# III* (L): full support-plus-cusp-excess filter through degree twelve

Status: EXACT-COMPUTATION-SCOPED, author evidence, no new independent review. Initial base `5808ce0a0fff3be9221cfc5b51e5dbba77f22382`. No authority changes.

## Result

No transitive both-active action of the literal reviewed (L) complement presentation, of degree 2 through 12, survives the based node-disjointness conditions together with K2 and the reviewed necessary support-plus-cusp-excess budget. Enumeration completeness relies on GAP's low-index-subgroup algorithm on this presentation; every one of the 33 node survivors was independently replayed and filtered by a Python permutation oracle. There is no all-degree conclusion, certified higher-degree cutoff, or new Keller source.

| Degree | Both-active node survivors | K2 survivors | Budget survivors | (support sum, cusp excess lower bound) |
|---|---:|---:|---:|---|
| 6 | 2 | 2 | 0 | (6,2) |
| 9 | 6 | 6 | 0 | (8,3), (9,3) |
| 12 | 25 | 25 | 0 | (10,4), (11,4), (12,4) |

All other degrees 2 through 12 have no both-active node survivor. The smallest violation of the budget is three in every nonempty row: support+excess−(mu−1)>=3. This is an observation over the enumerated actions, not a universal inequality.

## Exact carrier and source contract

Curves: C:y²=x³ and D:y²=x³−3a²x/4−a³/4 with a nonzero. The input `research/coord-20260922/bb6-r7-equal-kappa-strata/L_c1.g` is the a=2 representative, with the original 21 relators, six meridians, strand labels and all seven based LOC entries. Scaling covers every nonzero a without changing the topology or markings.

C strands are [3,4,5], D strands [1,2,6] in one-based indexing. LOC entries 1 and 3 are the mutual nodes, entry 4 is D's self-node, and entry 5 is C's cusp. All words retain their original stems. K1 demands disjoint supports at all three nodes. At each nontrivial orbit O of the cusp's two local meridians, K2 requires all nontrivial cycles of a selected meridian to have the same length m_O. The reviewed local source dictionary gives excess at least |O|−m_O; sum this over the cusp orbits to obtain E_min.

Use exactly the reviewed bb6 filter's necessary inequality

    |supp(m_C)| + |supp(m_D)| + E_min <= mu−1.

Its actual-source interpretation retains the original missing-prime/residue markings and the Riemann–Hurwitz contribution used to convert the registered budget to a support bound. The tuples do not manufacture prime markings, and fixed cycles are not declared retained points. Additional source constraints and unramified missing-prime contributions can only reject further actions; none is needed once this necessary inequality fails. The source interpretation is inherited from the bb6 proof/Opus review and the fresh Luna review of the exact degree-nine support-only counteraction, not established by permutation enumeration itself.

For comparison the already reviewed degree-nine action has support 8 and cusp excess at least 3. Its local cusp orbits have sizes 6 and 3, with nontrivial meridian cycle lengths 4 and 2, so it passes K1/K2 but fails 11<=8. The new calculation retains this excess rather than repeating the refuted support-only shortcut.

## Reproduction and evidence boundaries

`export.g` enumerates subgroups of index at most twelve using the tracked simplified group, maps the coset actions back to all six ORIGINAL generators, applies only K0/K1, and exports the resulting tuples as integer arrays. Output `actions.log` contains all 33 survivors; the total counts are [721,516,33] for [all nontrivial transitive,both-active,node-disjoint]. No relator or based local word is replaced by a simplified surrogate in the independent check.

`filter.py` parses the original literal words and independently evaluates every relator, transitivity, component activity, all local supports, cusp local-group orbits, meridian cycles and E_min. It writes full per-action results and tuples to `results.json`, and the small table to `summary.json`. All 33 actions pass the 21 original relators and K2, but fail the budget. Its permutation engine uses only Python's standard library, independently of GAP's permutation arithmetic. The explicit reviewed degree-nine tuple is a behavioral positive control for K1/K2 and negative control for K3; changing its first generator to (3 8) is rejected at literal relators 3,4,5.

`gap-filter.g` independently replays the existing reviewed `filter.g` pipeline at degree twelve. Its final counts [721,516,33,33,0,0] agree with the Python filter. This second filter is not an independent low-index enumerator: census completeness remains a single-algorithm dependency. No attempt is made to infer all-degree exclusion from these finite counts. No action surviving all requested necessary conditions was found.

Commands, each under `timeout 120` and each exiting zero:

    sage -gap -q .../export.g > .../actions.log 2>&1
    python3 .../filter.py > .../filter.log 2>&1
    sage -gap -q .../gap-filter.g > .../gap-filter.log 2>&1

The first unsupported bridge beyond this packet would be extrapolating the observed support-plus-excess margin to all degrees. That implication is still open. The plane enters through the particular complement presentation and the reviewed plane Keller source budget; the three-dimensional normalization control has neither this presentation nor these source premises.

Only this owned directory was written. `freeze.json` pins inputs and exact scripts/logs; `frozen.patch` excludes itself and the manifest. No review, promotion, commit or push was performed.
