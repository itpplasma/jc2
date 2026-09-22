## Card

- Object: torsion note 44 (`44-monodromy-hypotheses-mueller.md`), a
  transcription of Mueller 1995's monodromy classification, checked
  against the primary PDF, plus a survey of its downstream uses.
- Verdict: note 44's transcription FAILS at primary-source level (matches
  `audit-2.md`'s MISMATCH, independently re-verified from the PDF here).
- Scope: exceptional-group enumeration only; the qualitative finiteness
  claim (finitely many exceptions beyond `C_p,D_p,A_n,S_n`) is unaffected.
- First bad bridge: note 44 sec. 2 lists 4-5 of the theorem's 12 sporadic
  groups (omits `PGL3(2),PGL3(3),PGL4(2),PΓL3(4),PGL5(2)`, degrees
  7/13/15/21/31) and sec. 3 item 2(b) asserts an "`A_4` (deg 4)" exception
  that is absent from Mueller's theorem entirely.
- Dependencies still unreviewed: notes 39, 42, termination theorem A
  (author-scope only; none of them have been re-derived here, only the
  citation they rest on).
- Correction note: `correction-mueller-1995.md` in this directory gives
  the exact theorem and the corrected 12-entry sporadic list.

## Primary-source check

Read `literature/mueller-1995-primitive-monodromy.pdf` pp.1-6 via
`helpy_pdf` (mode text). Section "2.2 Notations and Main Result" (p.3-4)
states the theorem exactly as `audit-2.md` quotes it: `C_p`, `D_p`
(infinite series), `A_n` (n odd)/`S_n` (infinite series), and 12 sporadic
groups: `PSL2(11)` [11], `PGL3(2)` [7], `PGL3(3)` [13], `PGL4(2)` [15],
`PΓL3(4)` [21], `PGL5(2)` [31], `M11` [11], `M23` [23], `PGL2(5)` [6],
`PGL2(7)` [8], `PΓL2(8)` [9], `PΓL2(9)` [10]. No `A_4` anywhere in this
theorem (the abstract's "PGL2(5), PΓL2(8), PΓL2(9)" quartet is a
*different*, rational-coefficients-only sub-theorem in section 3, not the
degree-4 group `A_4`). `audit-2.md`'s MISMATCH verdict is confirmed
independently, at the same page/theorem level.

## Downstream survey (`grep -rl "note 44\|torsion/44\|44-monodromy" research docs`)

Two files under `research/r30-general-polar-rules/` (`45-fiber-labelled-...`,
`review-20260919-sonnet-fiber-labelled-...`) and two more in that directory
matching `note 44` are a **different, unrelated note** — R30's own local
numbering has its own "note 44" (fiber-labelled valuation lemma, nothing
to do with monodromy or Mueller). Excluded as false positives; not
reviewed further here.

Real downstream uses of torsion/44-monodromy-hypotheses-mueller.md:

1. `research/unblock-round-20260920/torsion/PROPOSED-STATUS-20260921.md`
   item 27: restates note 44's content verbatim, including "`A_4`
   quartics" as one of the named exceptional cases feeding termination
   theorem A's case split. **NEEDS-REPAIR**: replace "`A_4` quartics, and
   the finitely many `PSL(2,q)`/sporadic degrees" with the correct
   12-entry sporadic list above; the case-split *structure* (decomposable
   / (R1) / (R2) / finite exceptional-monodromy templates) is unaffected,
   only the enumerated exception list changes.
2. `research/frontier-global-20260920/C/primitive-projection-certificate-20260921.md`:
   explicitly states it "does not... use [note 44's] unverified
   exceptional-group list," and proves the prime-degree case directly from
   Burnside-Schur without importing Mueller's classification. **SURVIVES**
   unconditionally — it was written defensively around exactly this gap.
3. `research/frontier-global-20260920/C/indecomposable-conductor-dichotomy-20260921.md`:
   lists torsion/44 only as a bookkeeping "consumer" cross-reference in
   its header; no argument in the note depends on note 44's exception
   list. **SURVIVES**.
4. `research/frontier-global-20260920/C/projection-rigidity-integration-20260921.yaml`:
   lists `torsion/44--47` in an integration-scope manifest line only, no
   content dependency. **SURVIVES**.
5. `research/coord-20260922/literature-t3/audit.md`: the earlier audit
   that first flagged note 44's list as unverified (no PDF available at
   the time). Superseded by `audit-2.md`'s confirmed MISMATCH and by this
   review's independent re-check; not itself a consumer of note 44's
   content. **SUPERSEDED**, no repair needed (its own conclusion — "source
   and quote-check Mueller before note 44 leaves CONDITIONAL" — was
   correct and has now been carried out).
6. `docs/frontier-index.md` line 58: already annotates "Mueller 1995 QC:
   note 44's list is WRONG" — **SURVIVES**, already accurate; could append
   a pointer to the exact 12-entry replacement list but no repair needed.

## Notes

- No computation was decisive here (pure primary-source text check); no
  oracle script was needed beyond reading the PDF itself.
- This review does not re-derive or re-check notes 39/42/termination
  theorem A's own logic, only the citation feeding their hypotheses.
