# External intake: `grok.md` (21 September 2026)

Origin: external model note supplied by the user (file placed at the
repository root as `grok.md`; moved here unchanged, sha256
`76a5f6ef8554cb7d…`). Ingested by Fable/Claude at `main@bcf5756e` plus
the CI-04 review commit. Nothing here is promoted; JC2 remains OPEN.

## Assessment of usefulness

| Claim in the note | Status after ingestion |
|---|---|
| Section 1 summary of reviewed CI/RL/WH/descent results | Consistent with `route-A-20260921/CI-37e70a97-astra/review-ci-20260921/` (REPAIR verdict with the CI/RL algebra passing at scope); one dated remark: it calls the CI-04 Theorem E review unfinished, but `review-fable-theorem-E-20260921.md` (PASS) landed at `bcf5756e`. |
| Theorem 34 (constant-leading `(3,4)` chart forces `u` integral over `C[A,B]`) | **Repaired and replayed**: the proof now checks the retained `gamma(u)` coefficient and the inverse chart-automorphism transfer; the author checker and independent exact oracle pass. Fresh review remains required before any promotion. |
| Cubic cascade `N = 5..8` (`R_N(f,g) = delta` curve; WH on the top face; "next theorem": every constant-leading depressed cubic has `u` integral) | Plausible, not proved in the note; developed by worker `torsion/workers-20260921/CUBIC-cascade/` (exact integration for each `N`, resultant leading coefficient, exotic-point search). |
| Nonconstant leading coefficient `h` | Explicitly not handled by the note; remains packet 03's residual. |
| Sections 5–8 (ranking; `mu=7` counterpassport remarks; "one word" for the nongraph branch) | Strategy commentary consistent with PLAN Q3/Q5/CC; no new mathematics; not ingested as claims. |

## Files

* `grok.md` — the note, unchanged.
* `check_theorem34.py`, `check_theorem34.receipt.txt` — exact sympy replay of
  the `Z^5` normalization row, the Jacobian coefficient identities, the
  corrected `Z^1` derivative identity, the nonconstant-`f` family, and the
  resultant's constant leading coefficient `2/729`.
* `01-theorem34-constant-leading-34-chart.md` — full author proof with
  normalization, case analysis, integrality, consequence, controls,
  non-claims.
* `implementation-note-20260921.md` — exact repair summary and validation
  record.
