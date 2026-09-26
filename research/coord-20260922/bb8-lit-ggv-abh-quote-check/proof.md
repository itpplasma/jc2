# bb8-lit-ggv-abh-quote-check

- CLAIM: (i) ABH94-T36 second primary-text reading, no discrepancy. (ii) GGV17
  definitions (v_{rho,sigma}, st/en, standard (m,n)-pair) quoted verbatim;
  Corollary 7.9 re-confirmed. The (a,b)=(1/m)en_{1,0}(P) vertex/u-height
  question (task item 2) is answered AUTHOR-READING: (a,b) is a genuine
  regular-corner vertex of H(P) in GGV's own frame, but its identity with this
  repository's (u,v)/Pi corner is an open translation, not established here.
  (iii) Nagata 1988/89 / Appelgate-Onishi 1985 gcd-prime exclusions: sources
  not locally available (subscription), reported OPEN, not guessed. (iv) A
  d<=24 residual table computed from ONLY quoted-checked statements, plus an
  independent from-scratch recomputation of Theorem T's own inequality
  16r<=rG<=2+4rg. Side finding: GGHV22-125, applied directly to Theorem T's
  own pair (P,Q~) (legitimate since [P,Q~]=k in C^x, the same fact proof.md
  s.4(ii) already uses for HEIT90-T223), excludes bb7's stated d=8,g=4
  residual for s<=7 (n<=28); the smallest genuinely open sub-case needs s>=9.
- EVIDENCE STATUS: QUOTED-CHECKED (items i, ii, and the GGHV22/T223/ABH94
  hypotheses used in residual.py); EXACT-COMPUTATION-SCOPED (residual.py,
  independent recomputation, own script, not copying proof.md's numbers);
  the d=8,g=4 narrowing (item iv side-finding) is AUTHOR-READING + arithmetic,
  NOT independently reviewed — do not promote without a fresh reviewer.
- BASE: dd735ccc (clean, no edits outside this directory).
- CELL: row 8c(b), in-chart composite u-degree residual of Theorem T
  (bb7-c3-faber-prime-degree/proof.md s.4(iii)).
- MECHANISM: primary-text literature reading (helpy_pdf, local PDFs) plus a
  short from-scratch Python arithmetic cross-check of the literature-bound
  intersections that define the residual (g,r,s,G) table.
- DEPENDS-ON: HEIT90-T223, ABH94-T36, GGHV22-125, GGV17-C79/DEF43/DEF-V
  (all QUOTED-CHECKED, see quotes.md); Theorem T (bb7-c3-faber-prime-degree,
  AUTHOR-PROOF, unreviewed) for the definition of G, r, g, s, Q~, and the
  fact [P,Q~]=[P,Q]=k used to license GGHV22-125's application to (P,Q~).
- CONTROLS (why none apply — literature/arithmetic task, no new source built):
  punctured-plane C*xC pairs: not applicable, no source constructed here.
  Danielewski A^2->Y_(l+1) (review-luna/review.md): not applicable.
  Fold cusp W=(z^3+wz,w): not applicable.
  Briancon (no mate): not applicable.
  3D control docs/control-normalization.md: not applicable — no dimension
  argument is made; this task only re-reads two-variable literature bounds
  and recomputes their per-pair intersection, nothing here would also "prove
  the 3D control invertible" since no universal mechanism is proposed.
  RK maps: not applicable.
- FIRST GAP: (a) the (a,b)<->(u,v) coordinate translation for GGV17's regular
  corners vs. this repository's similar-polygon Pi (quotes.md Q5) — open,
  needed before GGV17-C79's gcd(a,b)>2 half can be used on our survivor;
  (b) Nagata 1988/89 and Appelgate-Onishi 1985 primary texts not acquired;
  (c) the d=8,g=4,s>=9 sub-case (and all other s.4(iii) entries at s not yet
  checked against GGHV22-125 the same way) remains genuinely open and
  UNREVIEWED for the s<=7 exclusion claimed here.

## 1. Task (1): ABH94-T36 second reading

See quotes.md Q1. Read `literature/abhyankar-vdput-heinzer-sathaye-1994.pdf`
pages 15-17 (Theorem 3.6 on the page printed "530"). Verbatim hypotheses and
conclusion match the existing yaml entry exactly; no discrepancy found.
Propose clearing the yaml's pending-second-reading caveat (proposed-yaml.md s1).

## 2. Task (2): GGV17 definitions and the key question

See quotes.md Q2-Q3, Q5. Definitions 1.1/1.2 (v_{rho,sigma}), Notation 1.6
(st/en), and Definition 4.3 (standard (m,n)-pair) transcribed verbatim from
`literature/ggv-2017-shape.pdf`. Corollary 7.9 re-located and re-confirmed
(pdf pp.43-46). Key question: (a,b):=(1/m)en_{1,0}(P) IS a regular-corner
vertex of H(P) in GGV's own vocabulary (their proof cites their own Remark
5.12), but GGV never uses a symbol "Pi" or "u-height"; whether their (a,b)
coincides with this repository's (u,v) corner of a similar Newton polygon,
and whether b is bounded by anything this repository would call the u-height
of Pi, is NOT stated or derivable from what was read here. Marked
AUTHOR-READING, non-claim, per task instructions.

## 3. Task (3): Nagata / Appelgate-Onishi gcd-prime exclusion, min-degree or
   ratio=2 theorems

Neither Nagata's claimed 1988/89 two-dimensional-Jacobian paper nor
Appelgate-Onishi 1985 has a local PDF (`literature/` holds only
`nagata-1959-purity.pdf`, a different, unrelated Nagata paper on purity of
branch loci; Appelgate-Onishi is marked "access: subscription (Elsevier
ScienceDirect)" in `docs/literature-manifest.yaml` and was not fetched — out
of this task's scope: no web/paid access attempted). No entry for either
exists in `docs/literature-statements.yaml`. Reported OPEN, not attempted
further; flagged for acquisition (Zotero does not hold them either — checked,
no match on title/author before this write-up).

## 4. Task (4): exact residual table and the 16r<=rG<=2+4rg cross-check

`residual.py` (own from-scratch script, not copied from proof.md's numbers)
recomputes, for every d<=24 and every g|d with r=d/g>=2, the chart bound
`Gmax=(2+4rg)//r` and the admissible G in [16, Gmax] surviving ABH94-T36
(G not in {1,prime,4}) and GGHV22-125 (deg P=rG, deg Q~=sG not both <125
unless {72,108}), for s in {1,2,3}. GGV17-C79's B!=p/2p is NOT applied as a
per-pair filter (it constrains only the global minimum B, per GGV17-DEFB's
own scope note, confirmed again here — see quotes.md Q6/proposed-yaml.md s4);
it is reported as an informational flag only. Full table: `residual.log`.

Independent from-scratch derivation of Theorem T's inequality: G>=16
(HEIT90-T223) gives rG>=16r; the chart transfer deg P<=p1+4d with p1=2,
d=rg gives rG<=2+4rg. Hence 16r<=rG<=2+4rg — reproduces proof.md s.4(iii)'s
inequality via an independent derivation path (own script, same literature
inputs, not the same code).

Side finding (flagged AUTHOR-READING + arithmetic, not reviewed): applying
GGHV22-125 directly to Theorem T's own pair (P,Q~) — legitimate since
[P,Q~]=[P,Q]=k in C^x is already used by proof.md s.4(ii) to invoke
HEIT90-T223 on (P,Q~) — excludes bb7's smallest stated residual d=8,g=4 for
every s=n/g in {1,3,5,7} (n in {4,...,28}); both G=16 and G=17 give
max(deg P,deg Q~)<125, not equal {72,108}. The true smallest open sub-case
needs s>=9 (n>=36, deg Q~>=144). This is a candidate narrowing of bb7's row
8c(b) residual, NOT a closure of the case, and is reported to the coordinator
for independent review rather than asserted as an exclusion (see
proposed-yaml.md s5). It does not retire any implication in the route
ledger; it only tightens bb7's own stated smallest instance if confirmed.

## 5. Non-claims

No proof bridge is asserted. The (a,b)<->(u,v) identification (item 2) is
AUTHOR-READING, not a theorem. The d=8,g=4 s<=7 exclusion (s.4 side finding)
is unreviewed arithmetic contingent on the (P,Q~)-as-GGHV22-input reading;
it must not be used elsewhere until reviewed. Task (3) found nothing (report
of absence, not a negative literature result). JC2 remains OPEN.
