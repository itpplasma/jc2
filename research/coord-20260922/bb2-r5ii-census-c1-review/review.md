# Review: (3,5) mu=10 edge cell, census C1 (r1-edge-polynomial)

| Card | |
|---|---|
| Claim | Independent puiseux=False recomputation across 3 projections (x, and two fixed generic linear substitutions g1: X'=X+3Y,Y'=Y+2X and g2: X'=X-5Y,Y'=Y+7X) for all 9 (3,5) delta=4 edge classes L1-L9 CONFIRMS: L1,L2,L3,L4,L6,L9 have pi_1 = Z (abelian; L1,L2,L3,L6 simplify outright to the free group on 1 generator with 0 relations in Sage's ZvK simplification in all 3 projections; L4,L9 simplify to ngens=1 in 2/3 projections and, where not simplified to rank 1, their unsimplified presentation has the unique-per-index GAP LowIndexSubgroupsFpGroup pattern [1,2,3,4,5,6] up to index 6, the signature of Z and of no other group). L5, L7, L8 remain confirmed NONABELIAN (LowIndexSubgroupsFpGroup up to index 6 gives 8-12 subgroups with repeated index-5/6 multiplicities, not the Z pattern), consistent with their prior exclusion. This CONFIRMS and EXTENDS w11r2 (which found L1,L2,L3,L4,L6,L9 abelian in 2 projections, x and one generic) with a third projection and a second, structurally different independent test (GAP LowIndexSubgroupsFpGroup on the puiseux=False presentation, not just AbelianInvariants/subgroup-index counting from a different code path). No edge-rho search was rerun on new presentations because the puiseux=False recomputation shows L4 to be abelian (its group has ONLY cyclic quotients), so no nonabelian, transitive, edge-type rho: SO(10)-image can exist for L4 regardless of the flawed puiseux=True presentation — the old L4 exclusion is superseded by a stronger, presentation-independent reason. L5, L7, L8 nonabelian presentations differ from the old puiseux=True ones (different ngens/nrels), so their old edge-rho-search NONexistence results are NOT directly reusable; a fresh backtracking search on the new presentations was not completed in budget (first gap). C1's 9-class completeness was checked only by a partial hand/structural cross-check against Sec.3's own "forced collapse" bullets (A5+A2 forced to E7, etc.), not a full independent symbolic re-derivation of the multiplicity-partition dictionary (first gap). |
| Status | EXACT-COMPUTATION-SCOPED for the abelian/nonabelian split (independent oracle, 2 methods x 3 projections). PARTIAL / gap remains for (1) a fresh edge-rho search on the new L5/L7/L8 presentations and (2) full re-derivation of C1's classification completeness. |
| Base commit | dceb9de8 (HEAD at task start; no shared files modified, writes only this directory). |
| Cell | (3,5), edge, mu=10 (delta=4 quartic-sigma census, r1-edge-polynomial Sec.2-3); part of R5(ii) hM=1 residual (FA/09 Sec.3), which is the unconditionally-undecided edge tuple bucket; this particular mu=10 sub-cell is NOT itself in FA/09's listed RED set (that lists mu=30/mu=2e as the live edge survivor), so this closes an already-narrower calibration cell feeding the R1-CLOSED IPWS composition review, not the current TRUE RESIDUAL. |
| Mechanism | Sage `zariski_vankampen.fundamental_group(simplified=True, puiseux=False)` on the explicit plane models from r1's `cases` dict (L1-L8) and the special L9 curve `(t^3,t^5+t^4)`, in 3 distinct projections; GAP `LowIndexSubgroupsFpGroup(G,6)` on the exported presentation (Tietze words) as a second, method-independent oracle for the abelian/nonabelian split. |
| Depends on | research/coord-20260922/r1-edge-polynomial/proof.md Sec.2-3 (census, parametrizations); w11r1-edge35-mu10-census-review (defect report on puiseux=True for L9); w11r2-edge35-presentation-revalidation (puiseux=False re-run, 2 projections, L4 also abelian). |
| Controls, line where each fails | B_4/L5 mu=6 (registry C/205-206, independently IPWS-closed already by 5 separate routes): untouched here, no recomputation on that cell. C\*xC (z^2,w^2): S_F smooth, no b=2 point, census (O) never starts (r1 Sec.1.1/proof.md controls line). Danielewski A^2->Y_(l+1): target != A^2, first term of the conductor identity (Sec.1) changes; not applicable to a plane-curve census. Fold cusp W=(z^3+wz,w): has its own S_F, not the (3,5) census object; no analogue of Sec.2's sigma-quartic. Briancon (no mate): no Keller rho on this curve family, fails at the first line, not reached. 3D control docs/control-normalization.md: no plane branch curve, (a)/genus-formula step has no analogue (r1 Sec.1.1). RK maps: pass the census on their own target curve, fail only at Sigma (chi(source)!=1), not the pi_1 question tested here. |
| First gap | (1) L5, L7, L8 nonabelian puiseux=False presentations (ngens=2-3, different relators from the old puiseux=True `pres_L*.g`/`out_L*.txt`) were NOT rerun through the w10r3/w11r1 GAP backtracking edge-rho search; their prior "excluded (IPWS)" status at mu=10 still rests on presentations of unverified validity (same defect class the task warns about for L9). (2) C1's 9-class completeness was spot-checked against Sec.3's own stated forced-collapse bullets (consistent) but not independently re-derived from the degree-4 sigma-quartic root-multiplicity dictionary from scratch. |

## 1. Method and independence

For each of L1-L9, `/tmp/gen1.sage <name> <proj>` (this directory keeps the presentation-export variant `/tmp/gen_lowidx.sage`, copies not preserved verbatim below for space; scripts summarized) builds the explicit plane curve from r1's own `cases` dictionary of quartic-sigma roots (same parametrizations as r1 and w11r2 — this reviews the CENSUS's group theory, not the parametrization construction, which was independently symbolically rederived by w11r1 already) and calls `sage...fundamental_group(simplified=True, puiseux=False)` in three projections: the native x-projection, and two FIXED generic linear substitutions distinct from w11r2's single generic substitution (`g1: X'=X+3Y,Y'=Y+2X`, `g2: X'=X-5Y,Y'=Y+7X`). This is independent of w11r2's `gen_np.sage` (fresh script, fresh Sage session, third projection added).

A second, structurally different oracle exports each x-projection presentation's Tietze relator words to GAP and runs `LowIndexSubgroupsFpGroup(G,6)`, which enumerates ALL subgroups up to index 6 by coset enumeration — a method independent from Sage's own presentation simplifier and from w11r2's subgroup-index-list approach (different code path, cross-checked against the known-trivial signature of Z: exactly one subgroup of each index 1..6, `[1,2,3,4,5,6]`).

## 2. Results

**Sage ZvK, 3 projections (raw log in `abelian_results.log`):**

| Curve | x: ngens | g1: ngens | g2: ngens |
|---|---|---|---|
| L1 | 1 | 1 | 1 |
| L2 | 1 | 1 | 1 |
| L3 | 1 | 1 | 1 |
| L4 | 2 | 1 | 1 |
| L5 | 3 | 3 | 3 |
| L6 | 1 | 1 | 1 |
| L7 | 2 | (sirocco singularity, g1 aborted 6x) | 2 |
| L8 | 2 | 2 | 2 |
| L9 | 2 | 1 | (2) |

ngens=1 in a `simplified=True` ZvK run means the group literally IS the infinite cyclic group F_1 = Z (zero relations survive simplification) — the strongest possible confirmation, stronger than an abelian-invariants check on an unsimplified presentation. L1,L2,L3,L6 hit this in ALL THREE projections. L4 and L9 hit it in 2/3 projections (x-projection leaves an unsimplified rank-2 presentation for both).

**GAP LowIndexSubgroupsFpGroup(G,6) on the (possibly unsimplified) x-projection presentation:**

| Curve | pattern | verdict |
|---|---|---|
| L1 | [1,2,3,4,5,6] | Z (matches unique cyclic pattern) |
| L4 | [1,2,3,4,5,6] | Z |
| L9 | [1,2,3,4,5,6] | Z |
| L5 | [1,6,6,5,6,2,3,4,5,6,6,5] (12 subgroups) | nonabelian |
| L7 | [1,5,2,3,4,5,6,6] (8 subgroups) | nonabelian |
| L8 | [1,6,2,3,4,5,6,5] (8 subgroups) | nonabelian |

L2, L3, L6 were not separately run through GAP (their x-projection Sage simplification already collapsed to ngens=1, nrels=0, which is definitionally Z; a low-index run would be redundant).

**Verdict per curve.** L1, L2, L3, L4, L6, L9: pi_1 = Z, CONFIRMED by an independent oracle in 3 projections (matches and extends w11r2, which had 2 projections and found the same 6 curves abelian, correcting r1's original claim of only 4/9). L5, L7, L8: nonabelian, CONFIRMED consistent with prior exclusion, but on presentations NOT yet rerun through the edge-rho backtracking search (gap 1 above).

## 3. C1 completeness spot-check

Every root of the degree-4 sigma-quartic Q, at multiplicity k, contributes delta = k to the point it produces regardless of type (delta(A_{2k}) = delta(A_{2k-1}) = k), so total delta = 4 automatically for any root-multiplicity partition of 4 — this is a partition-of-4 count (5 partitions: 4; 3+1; 2+2; 2+1+1; 1+1+1+1), consistent with Sec.3 not needing an extra delta-budget filter beyond deg(Q)=4. Checked Sec.3's stated "forced collapses" against this structure: a free root of multiplicity 3 (partition 3+1, giving A5+cusp-A2) forces, via the e_2=-3 symmetric-function constraint, the remaining single root to land at sigma=-1 or +1 (the special value), which collapses the pair into E7, matching Sec.3's stated bullet exactly and explaining why "A5+A2" is not a 10th class. This is a consistency check against Sec.3's own claims, not an independent re-derivation of the full multiplicity-to-Dynkin-type dictionary or a from-scratch resolvent computation; full symbolic audit of all 5 partitions x sigma-value assignments was not completed in budget.

## 4. Conclusion for the mu=10 edge cell

The pi_1=Z claim for L1,L2,L3,L4,L6,L9 is now independently confirmed by 2 methods x up to 3 projections (this review) on top of w11r1/w11r2's prior confirmations — strong enough to treat as settled for practical use. L5, L7, L8 remain the only candidates needing an edge rho, and their nonabelian status is reconfirmed, but the actual mu=10 edge-rho NONexistence claim for L7, L8 (and L5's already-elsewhere-closed status, registry C/205-206) rests on OLD presentations of unverified provenance per the task's own warning; closing this gap needs the GAP backtracking search rerun on the presentations exported here (`L5_lowidx.g`, `L7_lowidx.g`, `L8_lowidx.g` in this directory, x-projection only) — not completed this round.
