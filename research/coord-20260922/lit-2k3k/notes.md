# Literature scan: linear-Jacobian charts, (2k,3k) ratio-3/2 pairs, degree floors

Scope: items (1)-(4) of the task. Checked `docs/literature-statements.yaml` and
`docs/results-registry.md` first; GGV arXiv:1605.09430, Heitmann 1990, Moh 1983
(via Heitmann's report), Abhyankar-Moh 1973 I/II, and GGHV22 (2204.14178) are
already imported there. Below are only items not already in those two files,
plus explicit non-findings.

## 8 most relevant items

1. Guccione-Guccione-Horruitiner-Valqui, arXiv:2204.14178v1 ("Increasing the
   degree ... from 100 to 108"), abstract, READ: "We list all the pairs
   (deg(P),deg(Q)) with max{deg(P),deg(Q)}<125 for any hypothetical
   counterexample ... and discard them all, except the pair (72,108) (and the
   symmetric pair (108,72))." NOT-CLOSING our cell: 72=2k, 108=3k at k=36 is
   itself a ratio-3/2 pair inside this abstract's own scan, and it SURVIVES
   the exclusion (not discarded) at max<125. This directly falsifies any
   claim that the published record already excludes all (2k,3k) shapes.
   Already in `docs/literature-statements.yaml` line 425, but the (72,108)
   survivor fact is worth flagging explicitly for the ratio-3/2 question.

2. Guccione, Guccione, Horruitiner, Valqui, "Some algorithms related to the
   Jacobian Conjecture," arXiv:1708.07936v1, READ (fetched PDF pp.1-2).
   Exact statement: "we compute the possible families corresponding to
   gcd(deg(P),deg(Q))<=35, and all the pairs (deg(P),deg(Q)) with
   max(deg(P),deg(Q))<=150 for any hypothetical counterexample." Intro (p.2):
   they give Newton-polygon "additional information" for gcd<36 and
   separately for max<=150, NOT a blanket proof of exclusion for every pair
   up to 150 — the paper documents admissible corners/families, it does not
   assert every max<=150 pair is discarded. Our cell (88,132): gcd=44>35 (out
   of the gcd-family scope) and max=132<=150 (inside the degree scope, but
   the paper only reports "additional information," not exclusion). DOES NOT
   CLOSE (88,132); does not obviously bear on the full G=44 cell either.

3. T.T. Moh, "On the Jacobian conjecture and the configurations of roots,"
   J. reine angew. Math. 340 (1983), 140-213, DOI 10.1515/crll.1983.340.140.
   NOT-READ (paywalled; only the secondhand report already in
   `docs/literature-statements.yaml` line 435-438 was checked: "For a
   counterexample, max(deg P, deg Q) > 100"). No new content found beyond
   what the repo already has; no explicit (2k,3k)-shape statement located.

4. S. Lang, "Newton polygons of Jacobian pairs," J. Pure Appl. Algebra 72
   (1991), DOI present as ScienceDirect record
   (pii S0022-4049(91)90128-O — Crossref lookup not independently confirmed
   here beyond the ScienceDirect listing found by search).
   NOT-READ beyond what is already quoted in
   `docs/literature-statements.yaml` lines 593-598 (Theorem 1.9, restating
   Abhyankar's Tata-notes equivalence: JC2 holds iff every Jacobian-pair
   Newton polygon is a triangle with vertices on the axes). No new
   ratio-3/2-specific statement found; nothing beyond what is already
   imported.

5. Guccione, Guccione, Valqui, "A system of polynomial equations related to
   the Jacobian Conjecture," arXiv:1406.0886. READ (abstract only, via
   fetch): shows JC2 is false iff a certain polynomial system has a
   solution, and that the solution variety is zero-dimensional. General
   reformulation, not shape- or ratio-specific. Does not bear on (2k,3k) or
   G=44 directly; not already in `docs/literature-statements.yaml`
   (only 1605.09430 and 2204.14178 from this author group are imported).

6. Guccione, Guccione, Horruitiner, Valqui, "The Jacobian Conjecture:
   Approximate roots and intersection numbers," arXiv:1708.09367. READ
   (abstract only): translates results of Yansong Xu into the approximate-
   roots framework, deriving intersection-number formulas; states they
   recover "nearly equivalent formulas" but with an inequality rather than
   an equality in places. Potentially relevant to item (4) (Abhyankar
   approximate-root technique) as a source of intersection-number bounds,
   but no explicit (2k,3k) or ratio-3/2 uniform statement seen in the
   abstract; full text NOT-READ, so no verified bearing on our cell.

7. Item (1) non-finding: targeted searches for "Jacobian pair with a
   NON-CONSTANT LINEAR Jacobian J(P,Q)=x or ax+b" (as opposed to the
   classical nonzero-constant-Jacobian problem) returned no dedicated paper.
   All hits ("Newton polygons of jacobian pairs," real-Jacobian-conjecture
   papers, "A note on the plane Jacobian conjecture") concern the ordinary
   constant-Jacobian setting. No citation resolved; treat this as an
   apparent literature gap rather than an excluded/settled question — a
   local-chart identity J(A,B)=cx (c constant) has not been located as a
   named object in the published record searched here.

8. Item (4) non-finding: no 2018-2026 paper was found that applies the
   Abhyankar-Moh approximate-root technique "uniformly" across the entire
   ratio-3/2 = (2k,3k) family for all k (as opposed to case-by-case/bounded-
   degree computer search as in items 1-2). The closest material is the
   already-imported Abhyankar-Moh 1973 I/II order-formula
   (`docs/literature-statements.yaml` lines 447-457) and GGHV's approximate-
   root/intersection-number paper (item 6 above, NOT fully read). No uniform
   ratio-3/2 approximate-root theorem resolved.

## Bottom line on the four sub-questions

- (1) No literature found on nonconstant-linear Jacobian J=cx pairs as a
  named topic; nothing to cite.
- (2)/(3) The only quantitative post-2018 results are GGHV22
  (max<125, only (72,108) survives — itself an unclosed (2k,3k)=(72,108),
  k=36 instance) and GGHV17/1708.07936 (gcd<=35 families and max<=150
  corner data, not a proof that every max<=150 pair is excluded). Neither
  closes the specific d=22, G=44 cell (88,132): it falls outside GGHV22's
  bound (132>=125) and outside GGHV17's gcd<=35 family scope.
- (4) No uniform Abhyankar approximate-root closure of the 3/2 ratio was
  found; open in the literature as far as searched here.

## Caveat on search noise

Web search returned several hits referencing a purported July-2026 "dimension
>=3 counterexample to the Jacobian conjecture" (e.g. arXiv:2608.00222,
Zenodo records titled "Planar Keller Maps after the Counterexample") and
Zenodo records that read as outputs of this same JC2 project lineage, not
independent third-party literature. These were NOT verified (no DOI/arXiv
abstract independently confirmed as a genuine external result) and are
excluded from the 8 items above; flagging so they are not mistaken for
external literature in later passes.
