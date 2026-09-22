# Quote-check: T3 sources (Ramanujam, Fujita) and torsion note 44 (Mueller)

Card: Ramanujam 1971 QUOTED-CHECKED from primary, hypotheses match note 11
exactly. Fujita 1982 NOT CHECKED: `literature/fujita-1982-noncomplete.pdf`
is mislabeled — it is Kaneko 1985 (PDE existence theory, J. Fac. Sci. Tokyo
IA Math. 32, 319-372), confirmed on pages 1 and 27. No genuine Fujita text
found locally or via web search (backend returned unrelated results all
session — a tooling outage, not a negative result). Mueller 1995: no PDF
anywhere under `literature/` or `~/Zotero`; note 44 already flags its own
statement as unverified. Action: refetch the real Fujita PDF and source
Mueller before either is used to promote a result.

## Ramanujam 1971, Ann. of Math. 94, pp. 69-88

Read `literature/ramanujam-1971.pdf` pages 1-2 (mode=text; OCR text, not
scanned). p.69, Statement of Results:

> THEOREM. Let X be a non-singular complex algebraic surface which is
> contractible AND simply connected at infinity. Then X is isomorphic to
> the affine two-space as an algebraic variety.

Status: QUOTED-CHECKED from primary.
Hypotheses: (complex) dimension 2, non-singular (smooth), contractible,
simply connected at infinity. No other conditions (rationality, affineness
not assumed — it is derived en route).

Match to note 11 (`research/unblock-round-20260920/torsion/11-ramanujam-equivalence.md`
section 2(b)): X_(H,R) is asserted smooth (section 1, from purity of the
branch locus) and complex-dimension 2; the theorem is invoked exactly as
"contractible and simply connected at infinity => X_(H,R) isomorphic to
A^2." Exact match on smoothness, dimension, contractibility, simple
connectivity at infinity — no gap.

Match to T3 (note 19): T3 tests `Z_can = S^3` (boundary 3-manifold of the
filled cover). This looks stronger than "pi_1(boundary)=1" but the two are
equivalent via the (proved) Poincare conjecture, so T3's literal test is
exactly Ramanujam's "simply connected at infinity" hypothesis, not a
strengthening — note 19/17 relies silently on Poincare too.

## Fujita 1982, "On the topology of non-complete algebraic surfaces"

File mismatch (see card): `literature/fujita-1982-noncomplete.pdf` is
actually Kaneko 1985 (PDE existence theory), confirmed on page 1
(title/author "Akira KANEKO") and page 27 (running head "Global analytic
solutions on unbounded domain", p.345) via `helpy_pdf read mode=image`
(scan; `mode=text` gives `status:"image_only"`).

Status: NOT CHECKED — no primary available. `web_search` returned
off-topic commercial results for three distinct queries this session
(search-backend fault, not evidence the statement is unfindable). Note 11
cites Fujita only for "smooth contractible complex surface is affine,"
used to promote X_(H,R) before invoking Ramanujam; hypothesis match
(smoothness vs. normality, any properness condition) is unverified.

## Mueller 1995 ("Primitive monodromy groups of polynomials", Contemp. Math. 186)

No PDF under `literature/` or `~/Zotero`. Note 44 section 4 already states
the exceptional list "must be taken from Mueller's paper at theorem level
before any promotion" — self-flagged CONDITIONAL/import-pending, consistent
with this audit. Status: NOT CHECKED, no primary available.

## Open items

- needs review: refetch/replace `literature/fujita-1982-noncomplete.pdf`
  (currently a different article under the wrong name).
- needs review: web_search returned unrelated results all session; retry
  once confirmed working before concluding Fujita/Mueller are unobtainable.
- needs review: source and quote-check Mueller 1995 before note 44 leaves
  CONDITIONAL.
