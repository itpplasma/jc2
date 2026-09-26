# Edge-scan beyond B_4: regression confirmed, extension blocked on meridian labeling

| Card | |
|---|---|
| Claim | Regression: B_4 edge covers 1-3 (mu=4,8,12) reproduced exactly, sum Delta = d (not d-1) on each, chi(X\Z)-1 = 0. Extension to the (3,5) cusp+A_4+node curve (note 37 section 4.1): 13 transitive actions of index <= 8 found; local point-to-generator correspondence not recoverable from the exported presentation, so no Delta_z / chi(X\Z) table was computed for it. |
| Status | Regression: EXACT-COMPUTATION-SCOPED (reproduces gluing-two-branch/sigma_check.py). Extension: OPEN (blocked, not scanned for Keller-admissibility). |
| Base | bbe041be. Writes only this directory. |
| Depends | gluing-two-branch/proof.md (Sigma, EDGE), pi1-lattice/covers.txt + gen_covers.g, torsion note 37 section 4.1 (G_rigid_3_5_11_12_full.g). |
| Curves | B_4: (t^3-3t, t^4-2t^2), node + 2 cusps (regression). (3,5) cusp+A_4+node: presentation only, no explicit polynomial parametrization read (note 37 gives critical points 0,1 of p = xi^3/3-xi^2/2 but not the resulting q(xi) coefficients). |
| Index bounds | B_4: index <= 13 (118 covers, pre-existing covers.txt). (3,5) group: index <= 8 (GAP LowIndexSubgroupsFpGroup, ~5s). |
| Cross-check | Regression numbers cross-checked against pi1-lattice's independent chi formula (already reported equal in gluing-two-branch/proof.md); not re-derived here, only re-executed. The (3,5) scan has no second method run against it (blocked before the Delta_z stage). |
| Survivors | None. No chi(X\Z)=1 admissible action found; the (3,5) curve was not scanned to that stage. |
| First gap | Which of F.1,F.2,F.3 in G_rigid_3_5_11_12_full.g is the node meridian pair, the cusp meridian, and the A_4 local subgroup generator(s) — needed to compute n_z, b_z, Delta_z per point. All three generators are globally conjugate (identical cycle type in every one of the 13 low-index actions, as expected for ZvK meridians of an irreducible curve), so cycle type alone cannot distinguish them; the braid-monodromy construction script that produced the presentation (not present under a readable name in torsion/sage within this task's read budget) is needed to name which conjugates bound the node's two-meridian relation vs. the A_4 local relation. |

## 1. Regression (B_4, edge covers 1-3)

Re-ran `research/coord-20260922/gluing-two-branch/sigma_check.py` unmodified against the
existing `research/coord-20260922/pi1-lattice/covers.txt` (119 covers total, index <= 13).
Output:

```
covers 119
Sigma-holds count 1
edge covers: [(1, 4, 2, 2, 0), (2, 8, 4, 4, 0), (3, 12, 6, 6, 0)]
```

Tuple = (cover id, mu, d, sum Delta, chi(X)-1). This matches gluing-two-branch/proof.md
Section 5 exactly: covers 1-3 (mu=4,8,12) have sum Delta = d (not d-1), i.e.
chi(X\Z) - 1 = 0, so the edge fails (B) by exactly one on all three. Only one cover overall
(not an edge cover) satisfies Sigma with equality sum Delta = d-1. Punctured-plane sanity
line (chi(source)=0 form, sum Delta = d - chi(V)): already recorded as a control in
gluing-two-branch/proof.md Section 6 (u = z^m+w^2+w^3, v=w on C*xC); not re-derived here,
no new computation needed since it does not depend on the curve scanned.

## 2. Counts of admissible actions by index (B_4)

From `covers.txt` (pre-existing, not regenerated): 118 LowIndexSubgroupsFpGroup(B_4,13)
transitive actions + 1 Burau-GF(7) action (index 342, not re-scanned here). Of the 118,
exactly 3 are edge actions (supp s1, supp s3 disjoint, 2M=mu): indices 4, 8, 12. No index-6
edge action exists (matches proof.md's remark that the mu=6, A=2 datum of note 09 is absent
on the B_4 curve).

## 3. Attempted extension: (3,5) cusp + A_4 + node

`scan_35.g` loads the exact presentation of
`research/unblock-round-20260920/torsion/sage/G_rigid_3_5_11_12_full.g` (3 free generators
F.1,F.2,F.3, the 3 relators of note 37 section 4.1) and runs
`LowIndexSubgroupsFpGroup(G,8)`, keeping transitive images. Result (`scan_35_out.txt`,
13 lines): 13 transitive actions, index 2 through 8. In every one, the three generator
images have IDENTICAL cycle type (e.g. action 7, mu=4: all three are transpositions with
2 fixed points; action 11, mu=8: all three are 7-cycles fixing one point). This is the
expected consequence of all Zariski-van Kampen meridians of an irreducible curve being
globally conjugate, but it means the coset action alone cannot tell which generator (or
which pair of generators, for the node) is the local meridian data at the cusp, the A_4
point, or the node — the assignment needed to compute n_z, b_z, Delta_z at each of the 3
singular points and hence chi(X\Z), as done for B_4 in Section 1 above (there the
assignment {node: <s1,s3>, cusp: <s1,s2>, cusp: <s2,s3>} came from `curve.sage`'s explicit
braid-monodromy construction, not from the abstract presentation).

Consequence: the (3,5) extension is NOT SCANNED for Keller-admissibility or chi(X\Z); it
stops one step before Section 3 of the TASK. No survivor is claimed or excluded on this
curve.

## 4. What would unblock this (not attempted, over budget)

(a) Locate or rebuild the braid-monodromy source for G_rigid_3_5_11_12_full.g (the sage
script behind `rigid_members_r3s11.log` in torsion/sage/ was read only for its written
description, not executed here) to get the explicit meridian-to-point map, the way
`curve.sage` gives it for B_4. (b) Alternatively, derive an explicit polynomial
parametrization of the (3,5) cusp+A_4+node curve from note 37 Section 4.1's construction
(`p = xi^3/3 - xi^2/2`, critical points 0 and 1, `q' = b p'` with a quadratic `b`) and run
Sage `zariski_vankampen` directly on it (as `pi1-covering`/`unions-realize` do), which would
produce meridians already labeled by singular point and allow a second, independent
cross-check against the GAP presentation used here. Neither was done inside this task's
2-minute-per-run / 25-minute budget; both are one clean next step for whoever picks this up.

## 5. Controls

Node-separation / edge-signature controls are unchanged from gluing-two-branch (Section 6
there); they are curve-independent and were not re-derived. No new control was exercised
here since the extension did not reach the point of needing one.

## Files

- `scan_35.g` — GAP script, LowIndexSubgroupsFpGroup(G,8) on the (3,5) presentation.
- `scan_35_out.txt` — its raw output (13 transitive actions, cycle types).
