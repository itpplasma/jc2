# Literature quote-check: 5 items owed by w9r1/w9r2/w8r1/w8r2/w8r3

- CLAIM: quote-check five literature inputs used across R5/R7 Stein-trace cells (w8r1
  Lemma C, w8r2 Theorem G, w8r3, w9r1, w9r2), against the exact sentence the repo uses.
- STATUS (per item): (1) QC MATCH. (2) QC MATCH, both controls verified by hand.
  (3) QC MATCH. (4) already QUOTED-CHECKED at `docs/literature-statements.yaml`
  MPV17-STEIN-TRACE-TAU; re-verified MATCH against w8r1's reading. (5) NOT FOUND
  (primary paywalled/blocked; repo's SECONDARY-QUOTED receipt stands, unchanged).
- BASE: ec756504. No computation run (pure literature check); grep-only oracle for
  registry non-duplication.
- DEPENDS ON: nothing upstream; this is a leaf QC task feeding w9r1 (Theorem T2),
  w8r2 (Theorem G), w8r3 s.4, w8r1 Lemma C, w9r2-r7-sole-active, w9r1-r7-reducible.
- CONTROLS: item (2)'s formula tested by hand on (a) trivial S^1xS^2 self-cover,
  fibre degree o, e=0 both sides: PASSES trivially (0 = (1/o)*0), degenerate, no
  new information. (b) Hopf fibration S^3->S^2 (e=-1) pulled back by an o-fold
  fibre cover giving L(o,1)->S^2: rule gives e(L(o,1)) = (1/o)*e(S^3) = -1/o,
  matching the standard Seifert-invariant computation of L(o,1) as an unbranched
  circle bundle of Euler number -1/o. PASSES, non-trivially (o != 1 case).
- FIRST GAP: item (5), Gordon-Luecke 1989 primary text. AMS/JSTOR paywalled (403);
  Zotero has no copy; `literature/` has no copy; scispace/semantic-scholar/academia
  mirrors returned empty or 403 under fetch. The repo's SECONDARY-QUOTED receipt
  (Kegel arXiv:1604.05196 p.1) remains the best available and is UNCHANGED by
  this task; primary QC is still open.

## Verdict table

| # | Item (repo use) | Primary source found | Exact theorem/page | Verbatim (<=3 lines) | Verdict |
|---|---|---|---|---|---|
| 1 | tau(K)=g(K) for SQP knots, used `research/coord-20260922/w9r1-r5-hm1-cable-stein-trace/proof.md:24` ("Input (i), QUOTED-UNCHECKED: for positive braid closures (strongly quasipositive knots), tau = g_4 = g.") | Hedden, *Notions of positivity and the Ozsvath-Szabo concordance invariant*, arXiv:math/0509499v1 (JKTR 19 (2010), 617-629), p.3 | Theorem 1.1, p.3, attributed to Livingston [15] | "Theorem 1.1. (Livingston) Suppose K is strongly quasipositive. Then tau(K) = g_4(K) = g(K)." | MATCH. Caveat (not a mismatch, a scope note): Hedden p.3 flags that Livingston's *own* 2004 statement is narrower (K embedded in a fiber surface of a torus knot, null-homologous there); the general-K form quoted here is Hedden's restatement, generalized via Rudolph's collected-works "Theorem 90" [36]. The repo's line 24 is the general SQP form, which is exactly Hedden Thm 1.1 as stated, not Livingston's original narrower hypothesis. |
| 2 | Seifert Euler-number pullback under a fibre-preserving cover, used `research/coord-20260922/w9r1-r5-hm1-cable-stein-trace/proof.md:38` ("dW_Y -> S^3_R is an orientation-preserving, fibre-preserving branched cover of base degree mu and fibre degree delta=1. So, by (ii), e(dW_Y) = -mu/(rs_t) = -x/c") and l.86 ("QC (i) and (ii)... Jankins-Neumann... Euler number under fibre-preserving maps") | Jankins-Neumann, *Lectures on Seifert Manifolds*, Brandeis Lecture Notes 2 (1983), pp.22-23 (Columbia mirror PDF) | Theorem 3.3, p.23 | "Theorem 3.3. Let M1 -pi1-> F1 and M2 -pi2-> F2 be two Seifert fibrations. Assume there exists g~:M1->M2 with degree(g)=b (on base F1->F2), degree(g~ | fiber)=f. Then e(M1->F1) = (b/f) e(M2->F2)." | MATCH. Repo's `e(cover)=e(base)*(base degree)/(fibre degree)` is exactly `e(M1)=(b/f)e(M2)` with M1 the cover, b=mu=base degree, f=delta=fibre degree; repo's use at l.38 sets f=1, matching case delta=1. |
| 3 | Hom's cabling formula for tau, used `research/coord-20260922/w8r3-r5-cyclic-quotient-seifert-classification/proof.md:66` ("Assume Hom's formula for eps(K)=1, tau(K_{p,q}) = p tau(K) + (p-1)(q-1)/2") and `w9r1-r5-hm1-cable-stein-trace/proof.md:23` ("Equation (1.1) agrees with Hom's eps=1 cabling formula as quoted in w8r3 s.4") | Hom, *Bordered Heegaard Floer homology and the tau-invariant of cable knots*, arXiv:1202.1463v2 (J. Topol. 7 (2014), 287-326), p.1 | Theorem 1, case (1), p.1 | "Theorem 1. Let K subset S^3. Then tau(K_{p,q}) is completely determined by p,q,tau(K), and eps(K)... (1) If eps(K)=1, then tau(K_{p,q}) = p tau(K) + (p-1)(q-1)/2." | MATCH, verbatim (repo's l.66 formula is a literal transcription of case (1)). |
| 4 | MPV Thm 3.1 "nonzero map" form, identified from `research/coord-20260922/w8r1-r5-singular-branch-reduction/proof.md:45-46` (Lemma C: "Let W be a compact Stein domain (smooth) containing X_n(K) in its interior, with n != 0... Then n + \|<c1(J),Sigma>\| <= 2 tau(K)."), also used by `w9r2-r7-sole-active-stein-trace` and `w9r1-r7-reducible-stein-trace` | ALREADY QUOTED-CHECKED at `docs/literature-statements.yaml:141-150` id `MPV17-STEIN-TRACE-TAU`: Mark-Piccirillo-Vafaee, *On the Stein framing number of a knot*, arXiv:1710.08346v1, Section 3, Theorem 3.1 | Theorem 3.1, Section 3 | yaml: "\|<c1(s),[Sigma]>\| + n <= 2 tau(K)." Hypotheses (yaml): "the canonical Spin-c structure of a Stein cobordism with incoming standard S3" has nonzero cobordism map. | MATCH (re-verified, not redone: yaml inequality is algebraically identical to w8r1 l.46, same hypothesis of a nonzero Spin^c cobordism map from a smooth Stein W). This item was NOT re-quote-checked from the primary PDF this round per the task's no-duplication rule; it is cited as already QC. Not in `docs/results-registry.md` (only in `docs/literature-statements.yaml`) — a registry cross-listing gap, reported not fixed. |
| 5 | Gordon-Luecke 1989, used `research/coord-20260922/w8r2-r5-singular-stein-trace/proof.md:31` ("By Alexander's torus theorem, V_0 is a solid torus with some meridian alpha. Then S^3 = P_M(alpha) is a Dehn filling of the exterior of the nontrivial knot K_# in S^3. By GL, alpha = m_M.") and l.57 | NOT FOUND (primary blocked): AMS `pubs.ams.org/.../S0894-0347-1989-0965210-7` returns HTTP 403; not in Zotero (`~/Zotero/zotero.sqlite` query for Gordon/Luecke/"determined by their complements" returns zero rows); not in `literature/`; scispace/semantic-scholar/academia.edu mirrors returned empty content or HTTP 403 under fetch this round | N/A | N/A | NOT FOUND. Repo's own status line 57 already records this honestly as "SECONDARY-QUOTED; primary QC is still needed before promotion. Not in Zotero." This QC round could not improve on that; do not silently promote to QC. |

## Dependent claims: status change

- **CONDITIONAL -> QC-supported for inputs (i) and (ii) only** in `w9r1-r5-hm1-cable-stein-trace/proof.md` Theorem T2 (line 2 STATUS): inputs (i) tau=g for SQP (item 1) and (ii) the Seifert pull-back rule (item 2) are now QC-supported MATCH. Input (iii), Lemma C's MPV reading, was already QC (item 4, pre-existing). **Theorem T2 remains CONDITIONAL overall** only on the *MPV reading* nuance already flagged in w8r1 (Lemma C's "nonzero map" form is itself unchallenged, but Lemma C's own status line in w8r1 says CONDITIONAL for "the use of MPV Thm 3.1 in the nonzero map form read by S1" — that is a reading/application caveat, not a mismatch in the QC'd inequality itself). No MISMATCH found, so no claim breaks.
- `w8r3-r5-cyclic-quotient-seifert-classification/proof.md` s.4 (STATUS line 4, FIRST GAP line 15): Hom's cabling formula (item 3) is now QC MATCH; the file's "Hom's cabling formula not QC'd" caveat is resolved. The file's Lemma C test remains CONDITIONAL on the still-unchecked g>=2 sign-convention item, unaffected here.
- `w8r2-r5-singular-stein-trace/proof.md` Theorem G: unaffected. Item 5 stays NOT FOUND, so Theorem G stays "AUTHOR-PROOF, modulo Gordon-Luecke" exactly as it already reads; no promotion, no demotion.
- `w9r2-r7-sole-active-stein-trace` and `w9r1-r7-reducible-stein-trace`: their MPV citations (item 4) are unaffected re-verifications; no status change beyond confirming no mismatch.

## Notes on scope / non-claims

Item 1's "caveat" (Livingston's original hypothesis is narrower than the SQP form the
repo quotes) is reported as a caveat, not a MISMATCH, because the repo's own sentence
(w9r1 l.24) already states the general SQP form matching Hedden's Theorem 1.1, not
Livingston's original restricted one — i.e., the repo is citing Hedden's generalization
correctly, just crediting it loosely to "Livingston 2004; Hedden 2010" without
distinguishing which paper proves the general form. No repo claim depends on the
narrower original hypothesis, so nothing breaks.

No new theorem is claimed. No hostile counterexample is claimed. Registry check:
`docs/results-registry.md` was grepped for QC/Gordon/Seifert/MPV before starting;
none of these five items appeared there, so none were duplicated (item 4's yaml entry
was pre-existing and is only re-cited, not redone).
