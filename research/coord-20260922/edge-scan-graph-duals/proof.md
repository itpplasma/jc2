# Edge-scan beyond B_4: card (see README.md for the full checkpoint)

| Card | |
|---|---|
| Claim | No survivor found. B_4 edge covers 1-3 regression reproduced exactly (sum Delta=d, chi(X\Z)-1=0). (3,5) cusp+A_4+node extension: 13 transitive low-index (<=8) actions of the group found, but not scanned for Keller-admissibility (meridian-to-point labeling missing). |
| Status | OPEN (regression: EXACT-COMPUTATION-SCOPED; extension: not reached). |
| Base commit | bbe041be |
| Depends-on | gluing-two-branch/proof.md (Sigma, EDGE, Section 5 scan); pi1-lattice/covers.txt, gen_covers.g; torsion note 37 section 4.1, G_rigid_3_5_11_12_full.g |
| Controls | Briancon (no mate): not exercised, not applicable to this scan. Punctured-plane C* x C: sum Delta = d - chi(V) form recorded as a control in gluing-two-branch Section 6, fails Sigma at chi(source)=1 exactly where EDGE never starts (no multibranch point) — reused, not rederived. C3 control (docs/control-normalization.md): not exercised here (this scan stays at fixed dimension 2, no dimension-free step was attempted). Henon maps: not applicable (no Henon map entered this scan). RK control factory (research/coord-20260922/unconventional/ideas.md section 3): not exercised, out of scope for a graph-dual edge scan. |
| Where controls fail | Punctured-plane control fails the Keller (edge) form at exactly chi(source)=1 (the -1 in Sigma), which is the documented, expected failure point, not a defect found here. |
| First gap | The (3,5) group's three meridian generators are globally conjugate (identical cycle type in all 13 low-index transitive actions found), so the abstract presentation alone cannot assign which generator/pair is the node, the cusp, or the A_4 point's local data; this blocks computing Delta_z and chi(X\Z) for this curve. Needs the braid-monodromy source (not located within this task's read budget) or a direct Sage zariski_vankampen run on an explicit (3,5) polynomial parametrization. |
| Survivors | None found or claimed. |

Full write-up, regression output, and the attempted-extension record are in
`README.md` in this same directory; `scan_35.g` / `scan_35_out.txt` are the raw
computation and its output.
