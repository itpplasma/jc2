# Primary read depth and provenance

**VERIFIED — Langer primary source read locally.** Adrian Langer,
*Logarithmic orbifold Euler numbers of surfaces with applications*,
arXiv:math/0012180v1, 19 Dec 2000.
Primary URL: https://arxiv.org/pdf/math/0012180v1
Existing PDF: literature/langer-2000-math0012180v1.pdf.
Existing extraction: literature/external/bmy/langer-math0012180v1.txt.
No new copy or extract was saved. This is the preprint, not an assertion of
page-for-page checking of the 2003 journal version (Proc. LMS 86, 358–396).
Their SHA256 hashes are in freeze.json.

Read depth THIS run:
- Printed pp.1–3: introduction, Theorem 0.1, definition of global Euler
  number, Theorem 0.3 and discussion. Theorem 0.1 statement and all its
  hypotheses were read; its long underlying BMY proof was not reconstructed.
- Printed p.4: boundary and log-discrepancy conventions.
- Printed pp.11–12: end of Theorem 3.6 calculation, Corollary 3.7 and proof.
- Printed p.16: Theorem 5.1 and Corollary 5.2, including the exact 1/4 N^2
  correction. Theorem 5.1 refers to [La3] for its proof, which is unread here.
- Printed pp.20–22: Theorem 7.6 and its proof, Corollary 7.7 statement.
- Printed pp.23–25: ordinary-curve setup and Theorem 8.3, opening proof;
  pp.26–27 semistability proof NOT independently reconstructed.
- Printed pp.29–31: definitions of resolution types, Proposition 9.3.1,
  Lemma 9.4.1, Theorem 9.4.2 and proof. The cusp adapter used here is the
  weighted-ray (2,b), central square -1/(2b), arms (1,2,b) calculation
  spelled out in result.md. Theorem 9.4.2's derivation reduces to the
  three-line theorem; it is not an unread general cusp formula.
- Printed p.36: Section 11.2 explicit ordinary-cusp formula, compared with
  the adapter above. There is no claim that the whole paper was read.

**HYPOTHESIS — RECALLED / not used.** Original Miyaoka–Sakai and
Kobayashi–Nakamura–Sakai stronger positive-part BMY statements; primary
papers not read in this allocation. No positive-part inequality stronger
than Langer Corollary 5.2 is used. General orbifold equality/uniformization
and classification of all low-kappa open surfaces are also unused.

**VERIFIED — existing Jelonek import status distinguished from new reading.**
Jelonek, *The set of points at which a polynomial map is not proper*,
Ann. Polon. Math. 58 (1993), 259–266, Theorem 15, is already
QUOTED-CHECKED / primary-text in docs/literature-statements.yaml:239ff.
That registry's dominant-polynomial hypotheses, degree bounds and rational
plane-component consequence were read this run. A web search returned a
primary first-page snippet, but the full primary PDF fetch returned 403
at web result line 0. Its proof was NOT read this run. Thus rationality is
an explicitly imported repository premise, not a newly checked literature
restriction. No one-place-at-infinity assertion is inferred from rationality.
The B4/L5 polynomial-parametrization inputs come from the assigned old
packet and are used as conditional target-curve profiles.

**VERIFIED — repository prior art read in full.** The assigned adjacent-pole
BMY result and named target oracle; the complete live w4r1 source-BMY and
w4r2 interpolated-local-cost proofs. Archive byte equality was then checked
against git show c63b7036:PATH for all three w4r packets. The exact source
mixture formula and fold local positivity already appear there. Archive
graph searches and hashes are in archive-audit.json. Their hypothesis
claims are audited rather than inherited wholesale: result.md corrects
w4r2/proof.md:57 (also line 10) on cubic effectivity.

**VERIFIED — access/tooling failures.** A first attempted PDF-skill read
used /Users/ert/.codex/skills/pdf/SKILL.md, which does not exist; the exact
catalog path under skills/synced/.../pdf/SKILL.md was read afterward.
The Jelonek primary-PDF fetch's HTTP 403 is an access failure, not a
mathematical result. No literature file was modified or downloaded.
