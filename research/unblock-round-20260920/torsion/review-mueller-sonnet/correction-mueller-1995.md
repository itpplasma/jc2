# Correction: Mueller 1995's exact monodromy classification (for torsion note 44)

22 September 2026. Sonnet, independent reviewer. Source: primary PDF
`literature/mueller-1995-primitive-monodromy.pdf`, read via `helpy_pdf`
(mode text, pages 1-6), section 2.2 "Notations and Main Result", p.3-4.
Confirms `research/coord-20260922/literature-t3/audit-2.md`'s MISMATCH
finding verbatim against the primary source (not just re-trusting the
audit).

## Correct theorem (exact, p.3-4)

Let G be the monodromy group of a polynomial f in C[X]. G is one of:

- (i) `C_p` (type `(p:p)`, p prime); `D_p` (type `(2,2:p)`, p odd prime).
- (ii) six higher-rank projective/semilinear sporadic groups, each at a
  fixed degree: `PSL2(11)` deg 11, `PGL3(2)` deg 7, `PGL3(3)` deg 13,
  `PGL4(2)` deg 15, `PΓL3(4)` deg 21, `PGL5(2)` deg 31.
- (iii) `A_n` (n odd) and `S_n` (all n, many types); plus six more
  sporadic groups: `M11` deg 11, `M23` deg 23, `PGL2(5)` deg 6,
  `PGL2(7)` deg 8, `PΓL2(8)` deg 9, `PΓL2(9)` deg 10.

Total: 2 infinite series + 12 sporadic groups (matches the paper's own
abstract count: "four infinite series" there refers to `C_p, D_p, A_n, S_n`
jointly, "twelve more cases" to the sporadic list above). `A_4` does not
occur anywhere in this theorem, at any degree.

## What note 44 got wrong

Torsion note 44 section 2 lists only 4 of the 12 sporadic groups
(`PSL(2,11)`, `M_11`, `M_23`, `PGammaL(2,8)`, plus "a few `PGL(2,q)`
/`PSL(2,q)` cases"), omitting `PGL3(2)`, `PGL3(3)`, `PGL4(2)`, `PΓL3(4)`,
`PGL5(2)` entirely — the whole higher-rank projective-linear sub-family.
Section 3 item 2(b) additionally invents an "`A_4` (deg 4)" exceptional
type that does not appear in Mueller's theorem at all; it is likely a
conflation with Ritt/Fried folklore about quartic monodromy, not sourced
to this paper.

## Effect on the qualitative claim note 44 draws

The corrected list is still finite (14 items total, 2 series + 12
sporadic), so the *qualitative* conclusion notes 39/42/termination-theorem-A
lean on — "finitely many exceptional monodromy types beyond `S_n`, `A_n`,
`C_p`, `D_p`" — survives verbatim; Mueller's theorem gives a strictly
larger but still finite sporadic list (12, not ~4), and it contains no
`A_4` case. Any argument that specifically inspects "the `A_4` quartics"
as a template (note 44 section 3 item 3) needs that hypothesis dropped or
re-sourced; any argument that treats the sporadic exceptions as a fixed
enumerable list to check by hand (note 44 section 3 items 3-4) needs 8 more
group/degree pairs added to its case list before the enumeration is
complete.
