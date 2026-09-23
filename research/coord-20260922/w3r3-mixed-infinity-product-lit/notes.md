# Mixed-type union, shared point at infinity: literature verdict + finished w3r2 oracle

## Card (15 lines)

- Claim tested: does a published generalisation of Oka-Sakamoto (1978) give
  pi_1(C^2\(G1uG2)) = pi_1(C^2\G1) x pi_1(C^2\G2), inclusion-induced, for two
  coprime-type components G1,G2 (different Puiseux type at infinity) that SHARE
  a point at infinity, with all finite mutual points ordinary transverse nodes?
- Evidence status: item (1) literature search: **none found** (honest negative;
  see sec.1). Item (3) computation: **EXACT-COMPUTATION-SCOPED, PRODUCT** for
  both untested w3r2 pairs (1,2)u(2,5) and (2,3)u(3,4), 2 seeds each, gap exit=0.
- Base: fbd3f786. No git writes; only this directory (`w3r3-mixed-infinity-product-lit/`)
  written; no subagents; every sage/gap call ran under `timeout 60` or `120`.
- Depends on: r3-r6-union-reduction-k/proof.md (Claim R_k / URT card); the
  w3r2-mixed-type-union-oracle/proof.md card (its 2-of-4 oracle, extended here
  to 4-of-4); review-opus/review.md's corrected Oka-Sakamoto scope.
- Controls: tacnode y=0uy=x^2 -- NONABELIAN, low-index counts differ (G:
  [1,3,6,16,20] vs prod [1,3,4,7,6], 25/45 noncommuting), gap exit=0. Parallel
  parabolas -- NONABELIAN free product, counts differ ([1,3,7,26,97] vs
  [1,3,4,7,6], 113/133 noncommuting), gap exit=0. Both PASS (correctly NOT a
  product). C3 control: no plane-curve complement here, N/A. Briancon: no mate,
  N/A. RK/Henon: not the object of this task, not run.
- First gap: no theorem found that names "shared point at infinity" explicitly;
  the 4-instance x 2-seed oracle is not a proof (finite sample, no general
  cone-limit argument for r!=r' cones -- same first gap as r3-r6 sec.6/w3r2).

## 1. Literature search (item 1)

Sources searched: local Zotero (`~/Zotero/zotero.sqlite`, full-text/title scan
for "fundamental group", "plane curve", "Keller", "Zariski pair", "Jacobian
conjecture", and by-author scan for Nemethi/Oka/Shimada/Artal Bartolo/Cogolludo/
Libgober/Sakamoto) -- **8884 items total, zero hits on any query**: this Zotero
library holds no algebraic-geometry/singularity-theory literature at all (it is
a plasma-physics library; author-name hits were homonym false positives, e.g.
"Oka" as a common Japanese surname on fusion papers). Web search (WebSearch
tool; `sloppy_helper web_search` was tried first and returned unrelated
Japanese/French business-directory noise for both queries, so it was abandoned
in favour of the top-level WebSearch tool) for: (a) "Oka Sakamoto 1978 ...
generalization ... common point at infinity"; (b) "Nemethi fundamental groups
certain singular plane curves Cambridge"; (c) "Artal-Bartolo Cogolludo
Libgober point at infinity product fundamental group"; (d) direct fetch of
arXiv math/0212385 and arXiv 1208.2898.

Findings, all UNREAD beyond the fragments quoted (abstracts/metadata only,
never opened as a PDF, no page numbers available -- explicitly marking these
UNREAD per instructions):

- **Nemethi 1987** exists: "On the fundamental group of the complement of
  certain singular plane curves," Math. Proc. Cambridge Philos. Soc. 102
  (1987), 453-457 -- confirmed only as a bibliographic citation via web search
  (title/journal/volume/pages recurring identically across independent
  citing sources). UNREAD: no abstract or theorem statement was retrieved; I
  cannot say whether it treats a shared point at infinity or mixed Puiseux
  types. This is a candidate for a follow-up round with `helpy_pdf`, not a
  hit.
- **arXiv math/0212385** ("On the connection between affine and projective
  fundamental groups of line arrangements and curves"): abstract states it
  proves "a decomposition related to the affine ... and ... projective
  fundamental group of a line arrangement and a reducible curve with a line
  component" -- restricted to LINE arrangements plus one curve with a line
  component. This is not a mixed-Puiseux-type-at-a-shared-point-at-infinity
  statement; a line has only one point at infinity and type (1,1), so this is
  the wrong shape of generalisation. UNREAD beyond the abstract.
- **arXiv 1208.2898** ("A converse to a theorem of Oka and Sakamoto for
  complex line arrangements"): also restricted to line arrangements (all
  components type (1,1) trivially, so "mixed type" is vacuous for it) and is
  a CONVERSE (when does the product force d1d2 distinct points), not an
  extension permitting fewer/different affine points. Not applicable. UNREAD
  beyond the abstract.
- The WebFetch tool independently reproduced, from a page purporting to quote
  "Theorem 3.1 (Oka-Sakamoto)", the same hypothesis already on file in this
  repo: "the intersection C1 n C2 consists of distinct d1*d2 points" -- this
  is consistent with (not contradicting) review-opus/review.md's corrected
  reading ("no common point at infinity AND d1*d2 transverse smooth points");
  a shared point at infinity necessarily uses up some of the d1*d2 Bezout
  intersection budget at infinity, so it cannot also deliver d1*d2 AFFINE
  points. This is arithmetic (Bezout), not a new citation, and is recorded
  only as a consistency check, not as literature evidence.
- Searches for Oka's later surveys, Shimada, and Artal-Bartolo/Cogolludo/
  Libgober jointly turned up only tangential papers (torus curves, Zariski
  pairs, characters of fundamental groups, generic fiber-type curves) whose
  abstracts, as returned by search, do not mention a shared point at infinity
  or mixed coprime Puiseux types; none was opened.

**Verdict on item (1): none found.** No theorem was located, read, or quoted
that explicitly extends Oka-Sakamoto to two components sharing a point at
infinity with different coprime Puiseux types. This is an honest negative
under the 15-minute checkpoint and the remaining time budget, not a closed
question -- Nemethi 1987 in particular remains a genuine unREAD candidate for
a future round with full-text access (`helpy_pdf`, never `pdftotext`).

Side note (not resolved here, flagged for the coordinator): a separate,
already-written note `l1-lit-oka-domrina/notes.md` (untracked, first 20 lines
read only per instructions) also reads Oka-Sakamoto and states the theorem
needs "no separate infinity-distinctness clause" beyond the Bezout count.
That is arithmetically the same content as review-opus's "no common point at
infinity AND d1d2 transverse" (a shared point at infinity is exactly what
would reduce the affine count below d1d2), so the two notes are consistent,
not conflicting, on inspection here -- but I did not read either past its
card, so this reconciliation itself is UNREAD-supported reasoning, not a
re-review.

## 2. Controls: which clause excludes each known non-product case (item 2)

Since no new theorem was found, this restates which clause of the review-opus
corrected Oka-Sakamoto scope ("no common point at infinity AND d1*d2 transverse
smooth affine points") excludes each control, for the record:

- y=0 u y=x^k, k>=2: excluded by the **transverse** clause, not the
  infinity clause -- the two curves meet the line at infinity at DIFFERENT
  points ([1:0:0] and [0:1:0]), but their single affine intersection point
  (the origin) has multiplicity k>1, so it is not transverse and the affine
  count (1) is far short of d1*d2 (=k).
- Tacnode y=0 u y=x^2 (the w3r2 control, same map as above at k=2): same
  clause, transversality fails at the origin (tangency, multiplicity 2).
- Parallel parabolas y=x^2, y=x^2+1: excluded by the **d1*d2 affine points**
  clause -- they meet only at infinity (0 affine points), so both the count
  and the transversality premise are vacuous/false; d1*d2=4 affine points
  are required and 0 are found.

## 3. Finished w3r2 oracle (item 3)

Reused `w3r2-mixed-type-union-oracle/{curves,bm,zvk,check3}.sage/.g` verbatim
(copied into this directory; `curves.sage` extended with one new PAIRS entry,
`p23_34: [(2,3),(3,4)]`, already-present-but-unrun `p12_25` kept as is).
`zvk.sage` was patched only to not crash on a degree-1-strand component
(single-valued graph curve, e.g. type (1,2) after eliminating a linear
parameter -- 0 braids, 0 relations, G=Z; a pure IndexError guard, no logic
change to the relation-generation algorithm).

Pipeline per instance: `sage bm.sage KIND[_cJ]` -> `sage zvk.sage KIND[_cJ]`
-> `gap -q -c 'KIND:="..."; FS:=[...]; N:=5;' check3.g`. All calls timeout
<=120s (actual wall time 0.2-2.8s per sage call; GAP calls <1s).

| pair | seed | G simplified | H1(G) | low-index 1..5 (G / prod) | equal | noncommuting pairs | verdict | gap exit |
|---|---|---|---|---|---|---|---|---|
| (1,2)u(2,5) | 1 | 2 gens, `f2 f1 f2^-1 f1^-1` | [0,0] | [1,3,4,7,6] / [1,3,4,7,6] | true | 0/20 | **PRODUCT** (Z x Z) | 0 |
| (1,2)u(2,5) | 2 | 2 gens, `f1 f2 f1^-1 f2^-1` | [0,0] | [1,3,4,7,6] / [1,3,4,7,6] | true | 0/20 | **PRODUCT** (Z x Z) | 0 |
| (2,3)u(3,4) | 1 | 2 gens, `f2 f1 f2^-1 f1^-1` | [0,0] | [1,3,4,7,6] / [1,3,4,7,6] | true | 0/20 | **PRODUCT** (Z x Z) | 0 |
| (2,3)u(3,4) | 2 | 2 gens, `f2 f1 f2^-1 f1^-1` | [0,0] | [1,3,4,7,6] / [1,3,4,7,6] | true | 0/20 | **PRODUCT** (Z x Z) | 0 |

In all 4 instances each component's own group G_i simplified to the trivial
1-relator-free presentation (H1(G_i)=[0], i.e. G_i=Z: each component curve
has y single-valued over generic x after the same weighted-cone elimination
used in w3r2/r3-r6, so the "interesting" part of URT's case (c) is not tested
by these two extra pairs at the level of nonabelian factors -- this is a
weaker instance than the (2,3)-cusp-vs-nodal-cubic case in r3-r6, which is why
this table cannot be read as closing case (c) in general, only as adding 2
more PRODUCT data points to the existing 2). The commutator relator `[f1,f2]=1`
appears verbatim in every G, and 0/20 transitive actions of degree<=5 show a
noncommuting meridian pair, matching the low-index-count equality.

Positive controls, rerun in this directory from the same `control_tac.sage` /
`control_para.sage` scripts (plus new per-component `control_tac_c.sage`,
`control_para_c.sage` to get single-component group data), gap exit=0 both:

- Tacnode: G simplified `(f2 f1)^2 (f2^-1 f1^-1)^2 = 1` (i.e. abab=baba),
  low-index [1,3,6,16,20] vs prod [1,3,4,7,6], equal=false, 25/45 noncommuting
  -- NONABELIAN, correctly NOT a product.
- Parallel parabolas: G simplified free on 2 generators (no relations),
  low-index [1,3,7,26,97] vs prod [1,3,4,7,6], equal=false, 113/133
  noncommuting -- NONABELIAN free product, correctly NOT a product.

Positive-control misfire: none.

## 4. Verdict / flag

Item (1): none found (honest negative, Nemethi 1987 UNREAD and flagged for a
follow-up literature round). Item (3): EXACT-COMPUTATION-SCOPED PRODUCT for
both remaining w3r2 pairs (4 of 4 assigned pairs now done, all PRODUCT), plus
both positive controls re-passing. This closes the w3r2 oracle's numerical
sample but proves nothing new: no cone-limit argument for r!=r' exists (same
first gap as r3-r6-union-reduction-k sec.6 / w3r2), and no literature closes
case (c) for a SHARED point at infinity (all 4 computed pairs, like w3r2's
original 2, have components meeting at the SAME point at infinity by
construction -- this is exactly case (c), and all 6 instances now on record
are PRODUCT, still just a numerical pattern).

No claim of a new theorem is made. Flag: `claimed-exclusion` is not
appropriate (no exclusion theorem was found or proved here); this round is
best read as `no-progress` on the proof question with a completed,
consistent numerical oracle and an honest literature negative.
