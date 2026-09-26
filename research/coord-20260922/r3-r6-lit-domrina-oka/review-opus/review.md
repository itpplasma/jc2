# Review: Domrina-Orevkov four-sheeted maps; Oka-Sakamoto product theorem (review-opus)

- Verdict: FAIL at the first bad bridge (item 2 applicability). Both quoted statements pass independent re-reading; the item-1 novelty claim is rejected. Nothing is promoted.
- Reviewer: fresh Opus reviewer, not the author. 2026-09-23, base HEAD 56129efc. Input: notes.md in the parent directory (27 lines, unchanged during the review).
- Item 1 bibliography: CONFIRMED on mathnet.ru (mzm1464, im273) and Crossref (10.1007/bf02675082 is Math. Notes 65:3 (1999) 386-389, Domrina, "The general case"; I did not read its content).
- Item 1 novelty: FALSE. Part II is already `AUDIT-DOM00-T1` (QUOTED-CHECKED, theorem page, docs/literature-statements.yaml, commit b216028c). strategy-review-20260920 line 121 already reads "Orevkov and Domrina exclude geometric degrees 2,3,4". The gap was only the table row in docs/literature.md.
- Item 1 applicability: PASS. Domrina 2000 needs only a polynomial self-map of C^2 with Jacobian a nonzero constant and 4 sheets. For a Keller pair, sheets = mu = deg(X -> A^2), so no adapter is needed.
- Item 1 Part I scope: the notes' gloss is loose. "Exactly one added curve not contracted and not at infinity" means one dicritical (DO98-T1). That implies irreducible S_F; the converse does not hold. The point is moot because Part II covers every mu = 4.
- Item 2 statement: PASS. I re-read p.599 myself from the J-Stage PDF, and the wording matches notes.md.
- Item 2 bridge: FAILS. The claim is that different asymptotic directions force d1*d2 distinct affine points. Bezout only gives d1*d2 affine points counted WITH multiplicity. Counterexample: y=0 and y=x^k (k=2,3). The group is <a,b|(ab)^k=(ba)^k>, which is nonabelian and surjects onto S_3; the product group would be Z^2.
- Corrected scope for item 2: the splitting holds for two S_F components with no common point at infinity AND #(G1∩G2) = deg G1 * deg G2, which forces every intersection to be transverse at smooth points. Tangent or singular common points are excluded.
- Consumer effect: the X1 corollary (irreducible E=1 forces mu=4, AP, unreviewed) is closed by the existing import AUDIT-DOM00-T1 (QC theorem page, 33-page proof not audited). That was already available before this task.

## 1. Item 1 reconstruction

Part I (Mat. Zametki 64:6 (1998) 847-862 = Math. Notes 64:6, 732-744), title "... I. The case of an irreducible ramification curve". Abstract on mathnet.ru, re-fetched: no four-sheeted polynomial map with nonzero constant Jacobian has, after resolving the indeterminacy at infinity, exactly one added curve whose image is neither a point nor at infinity. That added curve is a dicritical. Its image is the nonproper set S_F, so one dicritical gives an irreducible S_F. Several dicriticals can still map onto one irreducible S_F. So the class "irreducible ramification curve" in the title is the authors' own name for it; it is not the same as irreducible S_F in the repo's sense. The repo's DO98-T1 wording ("exactly ONE dicritical component") is the accurate one.

Part II (Izv. Math. 64:1 (2000) 1-33, DOI 10.1070/im2000v064n01abeh000273, sole author Domrina). Abstract re-fetched: there are no four-sheeted polynomial maps of C^2 into itself with Jacobian a nonzero constant. The abstract has no subclass restriction, and it agrees with the repo's AUDIT-DOM00-T1 row (primary theorem page read earlier; proof not audited). I did not read the full text either. Status stays QUOTED-CHECKED (theorem page) and is not upgraded.

Applied to an actual plane Keller pair F = (P,Q): the finite normalizer X = C^2 ∪ Z -> A^2 has degree mu = geometric degree of F = number of sheets. So "mu = 4" is exactly the hypothesis of Part II and no carrier adapter is needed. Dependency closure: the conclusion "no Keller pair with mu = 4" rests on one QC literature import whose proof we have not audited. That is acceptable for an import, but it is not IPWS.

Controls. The theorem assumes a constant Jacobian on the source C^2. The fold cusp (z^3+wz, w) has Jacobian 3z^2+w, which is not constant, and it has 3 sheets. It lies outside the theorem because the Keller hypothesis on the plane fails, not only because of the sheet count, which is the only reason the notes give. The 3D control lies outside the dimension-2 statement. No mismatch.

## 2. Item 2 reconstruction

The statement (p.599, re-read): C1, C2 in C^2 of degrees d1, d2 with C1∩C2 = d1*d2 distinct points. Then pi_1(C^2 - C1∪C2) ≅ pi_1(C^2-C1) x pi_1(C^2-C2). The proof degenerates the curves to d1 vertical and d2 horizontal lines, and the degeneration is valid because the intersection stays d1*d2 distinct points.

Bridge in notes.md: "if none is at infinity, all d1*d2 are affine and automatically simple/transverse". The first half is Bezout. The second half is false: with no common point at infinity, the affine intersection multiplicities sum to d1*d2, but one point can carry all of it.

Oracle (check_oka_hypothesis.sage, sha256 420789349175d19c..., log check_oka_hypothesis.log, exit 0, under 2 minutes):
- Route 1: Sage/SIROCCO Zariski-van Kampen on each union, with GAP GQuotients onto S_3.
- Route 2 (independent): a presentation derived by hand. Over x, the fibre is C minus {0, x^k}. The loop around x=0 gives the braid (Delta^2)^k, so the relation is (ab)^k = (ba)^k, the T(2,2k) link group, with linking number k. A pure-Python brute force then counts nonabelian solutions in S_3.

| union | d1d2 | distinct affine pts | O-S hyp | pi_1 (Sage) | onto S_3 |
|---|---|---|---|---|---|
| y, y-x^3 | 3 | 1 | no | (x1x0)^3 = (x0x1)^3 | yes (route 2: 6 pairs) |
| y, y-x^2 | 2 | 1 | no | (x1x0)^2 = (x0x1)^2 | yes (route 2: 12 pairs) |
| y, y-x^2+1 | 2 | 2 | yes | Z^2 | no |
| y, y-x | 1 | 1 | yes | Z^2 | no |

Both routes give the same presentation. Each factor complement is Z (a graph curve), so the product would be Z^2. The two tangent unions have different asymptotic directions ([1:0:0] versus [0:1:0]), and their groups are nonabelian. The applicability claim therefore fails exactly where transversality fails. The two positive rows are the controls that satisfy the hypothesis.

Consumer (frontier-index: "Oka-Sakamoto-type splitting of union complements (distinct leading data)"): distinct leading data is NOT enough. Every use has to check separately that the S_F components meet transversely at smooth points, i.e. that #(G1∩G2) = d1*d2. Tangential contacts between components, and components passing through each other's cusps or nodes, are outside the theorem. Even where it applies, the factors pi_1(C^2 - G_i) can be nonabelian (cuspidal G_i), so centrality has to be proved per factor. The notes are right that the paper states nothing beyond two curves and nothing for curves sharing a direction at infinity. The sec. 3 projective remark, a central Z-extension citing Oka 1976, is as quoted.

## 3. Required corrections before integration

1. Remove the "previously unlogged / MAJOR find" wording. Instead, add the missing docs/literature.md row for Domrina 2000 (and the 1999 note, bibliographic), cross-referenced to AUDIT-DOM00-T1.
2. Replace "applies to two polynomial curves with different asymptotic directions" with the corrected scope in the card above.
3. Replace "irreducible-branch subcase" for Part I with "exactly one dicritical component".
