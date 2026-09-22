# Unblock lessons from symplectic-stafford (itpplasma)

Repo: `/home/ert/proj/symplectic-stafford`, all 135 commits `35e6b6d`..`e75e04c`,
2026-09-06 to 2026-09-09, single author, ~135 commits/4 days. Verification
flags in `docs/proof-graph-*.yaml`: `self_audit / independent_mathematical_review
/ human_review / formalization`. **At HEAD the terminal theorem is still
`self_audit: true`, the other three `false`** — AUTHOR-PROOF only, never
promoted in this repo's history.

## Episode 1 — early scope gate (physics applicability)
- Span `af52bfb`..`e9182b4`, 2026-09-06/07. `af52bfb` "Close filtered
  foundations and separate Stafford hard producers" splits off hard general
  producers instead of attacking them. `26c66bd`/`e9182b4` add a "physics
  applicability gate" so algebraic work needn't wait on physical relevance.
- Mechanism: quarantine of a non-decisive side question before any
  refutation forced it.

## Episode 2 — literature import, same-day self-correction
- `645db3d` (2026-09-07 15:12) imports, by **pinned commit**
  (`itpplasma/global-stafford@0c9d7039f1be8...`), a sibling repo's
  self-audited smooth-affine descent mechanism ("source-changing descent by
  central-parameter conjugation", `F_N=B+f^L T_N`), explicitly labelled "a
  paper-candidate calibration, not an established input."
- `687bebe`, minutes later same day, **corrects** the derived S1→S2
  implication; `a06311e`/`e212bee`/`b8f77f2` rewire the research order
  around the imported mechanism.
- Lesson: reuse an external result as a pinned, flagged-conditional
  *mechanism*, and re-derive its local consequence under scrutiny rather
  than trusting the first derivation.

## Episode 3 — genuine blocker: differential-Ore/quantum algebraization
- `03a0f5c` "Audit slice algebraization and prove exact limits of the
  differential transfer route" proves the imported mechanism's *limits* — a
  real scoped negative result, not a workaround.
- `99513ab` (2026-09-07 15:47) records the open blocker; `4cac60c`
  "Refocus agents on sole higher-dimensional S1 blocker" retargets the
  whole programme rather than patch the route. Resolved later only via
  Episode 5's induction, never by fixing this route.
- Mechanism: named route retirement, kept the next ~55 commits pointed at
  one target.

## Episode 4 — grinding special cases, no general closure
- `b6f8935`..`3dfeaab`, 2026-09-07/08, ~55 commits: surface S1 (`b0eede8`),
  antipodal whole-ring (`1c3b11c`), square-gap E8 products (`c6a3dd2`),
  cusp `(2,5)` products (`1bf6f0c`, 18409 checks), Sidon-window crossings
  (`b313730`). Each closes one geometric family with thousands of exact
  assertions; none generalizes; residual frontier keeps getting "narrowed,"
  never reaching empty by enumeration.
- Anti-pattern: case volume without a shrinking qualitative residual, until
  the mechanism itself changed (Episode 5).

## Episode 5 — refuted detectors, then strengthened induction (the break)
- 2026-09-08, 08:51–20:34, one day, 9 commits, each a real checked
  refutation of a candidate "protected descent invariant":
  `3e63be6`/`75f475b` 08:51 (Euler/V specialization nonfaithful);
  `be46ea9` 11:02 (Ext-rigid transport needs unbounded operator order);
  `2ac0421` 12:15 (sharp arithmetic-threshold/compression obstruction);
  `a3e229a` 12:49 (height-one reduction reaches only finite, not zero,
  defects); `a4bc1d7` 13:39 (no endomorphism image lowers a finite defect —
  explicit A2 antipodal counterexample); `b31bba1` 16:45 **"activated-defect
  regeneration obstruction"**: an explicit antipodal A2 calibration at
  `d=x^2` shows identical old feedback regenerates defects of arbitrary
  prescribed length — verbatim "eliminating every old simple factor is not
  by itself a protected descent invariant." This is the direct refutation
  the task asked to trace. `f4afd62` 18:12 closes a restricted 4-fold case
  90 min before the break.
- Breaking commit **`502b65a`** 20:34, "Complete all-dimensional
  same-divisor paper candidate by controlled auxiliary-divisor induction."
  Per `PLAN.md` §2: prove `P_h` (all divisors, all affine source spaces, all
  FINITE local test lists) by induction, with the successor making **two**
  calls to `P_h` at strictly smaller index (`d`, then `d1=dL0`), bounded by
  an explicit common right colon ideal `K={s:Gds in dU}`, `J=dU+FdK`; one
  central scalar clears every minimal component.
- Mechanism: **strengthened induction — a single monotone invariant
  replaced by a two-parameter recursion plus an explicit ideal-theoretic
  bound.** Every single-invariant candidate had a concrete counterexample;
  the fix carried all finite local tests at once and descended via two
  independent lower-index calls controlled by one colon ideal.
- Precursor signal: a tight cluster (~8h) of genuine, checked no-go proofs
  (not stalls or bugs) immediately followed by a restricted full closure,
  then the general breakthrough 90 min later — the refutations mapped
  exactly which single-invariant structures could not carry the induction.
- Status: `502b65a`/`e3c7077` remain self-audited only per
  `docs/proof-graph-all-dimensional-2026-09-08.yaml`; `PLAN.md` states this
  in bold and lists Phase I/II formalization as pending.

## Episode 6 — post-freeze extensions, self-reverted
- 2026-09-09, `6d11b2e`..`e75e04c`, 3 add/revert pairs minutes apart:
  `6d11b2e`→`79e788a`, `ddd1796`→`7fc4bf1` (Lean calibration, 84 assertions,
  own results JSON says `"status":"passed"`), `e010306`→`e75e04c`.
- Note: reverted despite passing — not failed checks. `PLAN.md` (still
  dated 8 September at HEAD) never mentions them.
- Mechanism: self-discipline — retract passing-but-non-decisive artifacts
  rather than let them look like progress against the still-open
  independent-review/formalization gate.

## Anti-patterns (evidence)
- Case volume without closure: ~55 commits (Episode 4) before the
  qualitative blocker moved.
- Unverified push claim propagated: `502b65a`'s message corrects itself —
  "The previous response incorrectly reported acb1a3d as pushed. Live main
  was 13665484; that failed publication is not an ancestor or premise here."
- Passing-but-retracted side experiments (Episode 6) that could have
  inflated apparent progress.

## Process lessons for jc2
1. Reuse a cross-lane/cross-repo mechanism the way `global-stafford` was
   used: pin the exact source commit, flag it conditional, and re-derive
   its local consequence under fresh scrutiny immediately, not just once.
2. A short-window cluster of independently checked detector refutations is
   a signal to strengthen the *induction structure* (more recursive calls,
   an explicit ideal bound), not to propose another single invariant.
3. Keep AUTHOR-PROOF vs INDEPENDENT-PASS machine-checkable per theorem
   (jc2 already does this); this repo's `review:` block is the same idea
   and never got upgraded past self-audit for its terminal claim.
4. A passing checker is not evidence for the review gate — this program's
   own final act was retracting three passing calibrations rather than
   banking them; worth deliberately emulating after a jc2 freeze.
5. Name route retirement explicitly (Episode 3) to keep dozens of
   subsequent commits pointed at one target instead of re-litigating a
   dead route.
