# Literature atlas — slice: docs/literature*, state-of-art, research/literature, external-intake

22 September 2026. Cataloguer pass, base `b2b8e751`. Method: grep by author
name across `docs/literature.md` (537 ln), `docs/literature-statements.yaml`
(1123 ln, ~90 statement entries), `docs/state-of-art-and-novelty.md`,
`docs/literature-manifest.yaml`, `docs/literature-provenance-crosswalk-
20260915.yaml`, `research/literature/*`, `research/external-intake/*`; no
whole-file reads. `docs/literature.md` and `-statements.yaml` are already the
project's own cross-referenced index (each statement row carries `uses:`
proof-graph node IDs) — this file only checks *coverage against the live
frontier's named authors* and flags gaps, it does not duplicate that index.

## MISSING-LITERATURE (my own knowledge, unverified leads — not in repo)

- **Rational cuspidal plane curve classification** (Coolidge–Nagata theory;
  Flenner–Zaidenberg; Orevkov's cuspidal-curve papers; Koras–Palka
  log-Sarkisov/C1P results; Tono's low-genus classification; Fenske). Zero
  hits for "cuspidal" anywhere in `docs/literature.md` or `-statements.yaml`.
  Directly relevant to the residual "reducible unions / graph duals" work
  (torsion note 47) and to "S_F not irreducible" (CUSP case, W16 dictionary,
  `docs/frontier-index.md` line "CUSP: S_F not irreducible ≅ C"). This is
  exactly the shape of "algebraic input on polynomial curves" that PLAN.md's
  own next task ("Algebraic input for coverings") is asking for. **HIGH
  relevance, currently absent.**
- **Vitushkin's actual theorem text** (Vitushkin 1971/1975) is bibliographic
  only in `docs/literature.md:332` ("Theorem text not read; Orevkov and
  Domrina are the worked cases"). PLAN.md line 58 names exactly this need
  ("A restriction on the topology of unions of polynomial curves that
  Vitushkin-type configurations violate") as the *next* unstarted literature
  task — already tracked, not newly missing, but still open and worth
  reconfirming here so it is not silently dropped.
- **Kulikov's original paper** (V.S. Kulikov, generalized Jacobian /
  finite-index meridian-subgroup construction) is known only at second hand
  through Nollet–Xavier "On Kulikov's problem" (`docs/literature.md:322`,
  marked NOT read). The primary source for the pi_1(C^n \ D) meridian
  construction that seeds torsion note 19/47 has not itself been located.
- **Neumann–Zagier / Orevkov–Zaidenberg joint work on rigid rational
  cuspidal curves**, and **Palka's embeddings of C\* / logarithmic-Kodaira-
  dimension papers** beyond the single Dubouloz–Palka 2018 pseudo-plane
  entry (`docs/literature.md:481`, already the F-hedge source) — Palka has a
  separate body of work on rational cuspidal curve rigidity and log-general-
  type surfaces that is not cross-checked here.

## Coverage of the named author/topic list (all confirmed PRESENT, contra a
naive grep miss — recorded so no one re-searches and reports a false gap)

| Author/topic | Where | Read depth | Relevance to live frontier |
|---|---|---|---|
| Chau 1999/2004/2008/2012 (Vitushkin's problem, simple/same-genus poly) | `literature.md` (15 rows), `-statements.yaml` (9 entries: chau-1999(-vitushkin), chau-2004(-jung), chau-arxiv-0710, chau-2008-simple-polynomials, chau-2012-same-genus) | mixed primary/secondary | HIGH — feeds (C) pole-data-constant import and mu=3 Cor.3 step in frontier-index |
| Orevkov 1986/1987/1988/1990 | `literature.md:319-321`, `-statements.yaml` orevkov-1987 (x2) | 1987 QUOTED-CHECKED; 1986/1988/1990 PDFs held, NOT read at theorem level | HIGH — ancestor of covering route D→pi_1→H→Euler (note 19); 1990 Lemma 4.2 = budget item (B) |
| Domrina, Orevkov 1998; Domrina 2000 | `literature.md:83`, `-statements.yaml` domrina-orevkov-1998 (primary, Math-Net.Ru), domrina-2000 | primary text read | HIGH — closes exactly the mu=4 case per `research/literature/dicritical-divisors-keller-dossier.md` |
| Jelonek 1993/1999/2022 | `literature.md:75,245,417,483` | 1993 imported statement; 1999 secondary (zbMATH review); 2022 primary but v6 withdrawal noted — do not import latest abstract | MEDIUM — nonproper value set structure |
| Kulikov (via Nollet–Xavier) | `literature.md:322` | NOT read (bibliographic) | MEDIUM — ancestor of the meridian-subgroup mechanism; primary source still missing, see above |
| Nollet–Xavier / Nollet–Taylor–Xavier | `literature.md:322-323,412,414,484` | mixed; 2004 Holomorphic-injectivity entry primary-read (Thm 1.1) | LOW-MEDIUM — background properness mechanisms |
| Lin–Zaidenberg (recorded as "Zaidenberg, Lin 1983") | `literature.md:331` | statement-level via project note | MEDIUM — cusp-equivalence u^a=v^b, feeds the mu=3 alt route "Chau Cor.3 or Lin-Zaidenberg" named in frontier-index line 29 |
| Zaidenberg–Orevkov (joint) | not found as a distinct joint entry | — | not separately verified; see MISSING above re rigid cuspidal curves |
| Palka (Dubouloz–Palka 2018) | `literature.md:481,488` | primary (Thms A-C, Lemma 2.16) | HIGH but narrow — is the exact F-hedge carrier (k=r=2), not a general cuspidal-curve input |
| Razar | `literature.md` + `-statements.yaml` (via Friedland caveats) | secondary (credited by Friedland) | HIGH — genus-0 exclusion cited directly in frontier-index line 17 |
| Heitmann 1990 + 1993 corrigendum | `literature.md`, `literature-manifest.yaml` (priority 1 fetch), 41 combined hits | manifest lists as fetch target; check read status in full audit before reuse | HIGH — gcd(deg P,deg Q)>=16 bound |
| Lê–Weber 1994 | `literature.md:65,446`; `-statements.yaml:579` LEWEBER94-HYP | primary (standing hypothesis + Main Thm pp.378-9) | HIGH — "no critical point" hypothesis; also frames the still-open "case 1 a iv" per dicritical dossier |
| Neumann–Norbury 1998 | `literature.md:279,306`; `-statements.yaml:955` | imported (critical-review response) | HIGH — irreducible rational-fibre theorem, directly named in frontier-index area |
| Friedland 1999 | `state-of-art-and-novelty.md:20-`, `literature-statements.yaml:379` | primary (Cor. 5.2) | HIGH — genus-1 exclusion, Némethi–Sigray cross-check in PLAN.md line 140 |
| Ramanujam | `docs/history/frontier-index-20260924-snapshot.md:39` (torsion note 19), `literature.md`/`-statements.yaml` (Orevkov 1990 uses Ramanujam's theorem, `literature.md:321`) | statement-level, used via Orevkov's application | HIGH — terminal-step theorem (simply-connected complement ⇒ C^2) underlies test T3 |

## Infrastructure / index files (all present, not separately flagged)

| File | Lines | Role | In frontier-index / PLAN? |
|---|---|---|---|
| `docs/literature.md` | 537 | canonical DOI-verified bibliography, normative for citations | not named in frontier-index (it's a support doc, correctly so); PLAN.md line 60 names the atlas task itself |
| `docs/literature-statements.yaml` | 1123, ~90 entries | machine-readable imported statements, each with `uses:` proof-graph node IDs | same |
| `docs/literature-manifest.yaml` | 253 | fetch list for `scripts/fetch_literature.py`, priority-ranked | same |
| `docs/literature-provenance-crosswalk-20260915.yaml` | 113 | technique→closest-prior-source crosswalk, novelty flags per technique | same; references `research/general-pq-carry-20260911/LITERATURE-FULL-AUDIT-20260915.md` (human-authored full audit, not independently re-checked in this pass) |
| `docs/state-of-art-and-novelty.md` | 234 | novelty/priority ledger, separate from proof status | not in frontier-index; is itself the authority PLAN.md/frontier-index defer to for novelty wording |
| `research/literature/*` (README + 4 dated dossiers + 2 proposal yaml + checkers) | — | derived dossiers translating imported statements into project notation; `dicritical-divisors-keller-dossier.md` (mu=4/general-mu case) and `bgv-2026-endomorphisms-dossier.md` (Borisov–Gabber–Vasiu 2026, char-p control, no contradiction found) are NOT named in frontier-index.md — both are terminal/parked (OPEN with no contradiction), consistent with the current mu=3-pinned frontier, so their absence from the live tree looks correct, not a miss |
| `research/external-intake/grok-20260921/`, `grok-ideas-20260921/` | — | external AI-sourced ideas triaged per `docs/agent/research-workflow.md` §5 (KILL/LOCAL/TESTABLE/PROMISING); NOT literature citations, this is triage scratch, not a citation gap |

## Bottom line

No named author/topic from the task brief is entirely absent from the repo's
literature apparatus. The one real, currently-untracked gap is **rational
cuspidal plane curve classification** (Coolidge–Nagata/Flenner–Zaidenberg/
Koras–Palka/Tono/Orevkov), which bears directly on the CUSP case in the W16
dictionary and on the reducible-unions residual in torsion note 47, and on
PLAN.md's own stated next task ("Algebraic input for coverings"). Recommend
this as the literature target for that next task rather than a fresh search
from zero.
