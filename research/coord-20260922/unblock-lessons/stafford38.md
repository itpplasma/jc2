# Unblock lessons from stafford38 (itpplasma group, /home/ert/proj/stafford38)

Read-only mining of git history (no repo writes). 1742 commits,
2026-08-13..2026-09-05. Breakthrough: `810c59fc` "prove universal Stafford
3.8 by coisotropic exclusion" (2026-08-30). Cross-checked against
`stafford38-formal` (16 commits) for the aftermath.

## Episode 1 — Roadmap too broad; reformulate to one falsifiable claim

- Blocker: an open-ended "decide Stafford's cyclicity conjecture" roadmap
  (`6fec9096`, 2026-08-13, `ROADMAP.md`).
- Span: `6fec9096` (08-13) → `19e5933e` (08-14), ~1 day. No prior attempts —
  pre-attempt scoping.
- Breaking commit: `19e5933e` "Reformulate Conjecture 3.8 via commutators;
  frame the x1*x2 refutation target" — replaces the roadmap with one named
  conjecture plus an explicit, checkable refutation target.
- Mechanism: source/coordinate change (scope narrowing to a falsifiable
  statement). Precursor: none; this is the opening move.

## Episode 2 — Both "universal routes" refuted the same day

- Blocker: two published candidate universal routes to 3.8 (Route 1, Route
  2), both believed live. Span: same day, 2026-08-20.
- Failed attempts (Route 1, `857c02e5`): obligation 1 false for `x1^k`,
  `k=3,4` by out-of-window cancellation; alternating budget lossy by factor
  ~D (GK-dim 3 vs 2). Rejected patch: adjoining missing kernel directions
  inflates `Second_D` and worsens the budget — explicitly recorded as a
  no-go, not retried.
- Failed attempts (Route 2, `fec4b1d4`): "exchange negativity" is circular —
  the companion is drawn from the same affine family as the minimality
  target, so the leaf has no descent value. Rejected option, named
  explicitly: continuing to prove exchange negativity as stated "is not
  false, but proving it would be proving the conjecture."
- Breaking commits: `857c02e5`, `fec4b1d4` (both 08-20) — a clean double
  retirement with a named repair direction, not a fix.
- Mechanism: counterexample-driven refutation (Route 1) + circularity
  diagnosis (Route 2).
- Precursor signal: "three independent sweeps" for Route 1; both repairs
  independently point at multiplicity-level counting (Bernstein dimension 2
  for Route 1's ambient, characteristic-cycle multiplicity for Route 2). A
  shared repair direction from two unrelated refutations is the strongest
  precursor here, and is what the eventual proof used (Episode 4).

## Episode 3 — Casework ladder stalls; dimension-free pivot

- Blocker: a "class-theorem ladder" (finite length, monomial degree ≤k,
  `A_n` generic stratum, …) building case by case, adopted `461e662d`
  (08-22). By 08-28 the frontier ledger held thousands of "promote/certify
  X packet" leaves (21,840 lines at `810c59fc`'s ancestor state) with no
  closure in sight.
- Span: `461e662d` (08-22) → `695401fd`/`c57e0a0e` (08-28), ~6 days,
  hundreds of commits.
- Failed attempts: the casework programme itself — closing packet after
  packet without a compression step; the failure mode was open-ended
  enumeration, not one named no-go.
- Breaking commit: `c57e0a0e` "Pivot Stafford to a dimension-free monic-Ore
  target." Symplectic monicization: every nonzero `d` in `A_n` is monic of
  degree `N` in one momentum variable, with `A_n = C[p; d/dx]`,
  `C = A_{n-1}(k)[x]`, so dimension `n` survives only as an opaque
  coefficient algebra. Lever: `x` central in `C`, `[x,q]=-1` gives
  `ad_x = -d/dq`, hence an explicit `(N+1)`-term cofactor identity whose
  compression to two terms *is* Stafford 3.8. Preceded same-day by
  `695401fd` "Condense Stafford control plan" (4573-line PLAN.md rewrite,
  empty commit body — a pure consolidation checkpoint, not the pivot idea
  itself).
- Mechanism: carrier/coordinate change — collapses an infinite case ladder
  into one dimension-free statement (MOC).
- Precursor: a huge, empty-body plan-condensation commit right before a
  real pivot recurs here (see also `5547f422`, `49249e87`) — read a
  >500-line PLAN.md rewrite as state clearing, not as content.

## Episode 4 — PACK campaign to proof in ~14 hours (2026-08-30)

- Span: `a059c45c` "Focus Stafford plan on universal PACK campaign" (00:54)
  → `810c59fc` (15:10), 22 commits, same day.
- Failed/interim: `a4af808e` "Close four Stafford route shortcuts",
  bounded-CFSS Plural experiments (`f4997384`, `700094c1`) scoped honestly
  rather than oversold.
- Precursor signals (all same day, stacked in the hours before closure, per
  `notes/history/decision-log.md` at `810c59fc`): `f53ff583` "Record local
  Wolfram and NCAlgebra activation" (external CAS tooling brought online
  right before the sprint); then, within hours, three independent small
  repairs converge — a repaired A2 noncharacteristic proof (canonical
  quotient's localized growth is holonomic, `Q=Qx` kills the
  noncharacteristic inverse image), a split truncated-Weyl jet separation
  (weak orbit-growth theorem plus a `p>=2L` binomial jet bound), and a
  retired triangular-relation sub-lane (`K=V` forced by the Euler
  constant-term projector, closed rather than searched further).
- Breaking commit: `810c59fc`. Mechanism recorded verbatim: noncharacteristic
  pullback to the canonical quotient; Euler residue gives `Q=Qx`; constant
  order symbol makes `x=0` noncharacteristic; Gabber coisotropy plus the
  repaired asymptotic-conormal theorem forces the characteristic variety
  (hence `Q`) to vanish.
- Mechanism: literature import (Gabber coisotropy) composed with the
  Episode 3 dimension-free reduction — an imported theorem closing a
  self-derived reduction.

## Episode 5 — Formalization axiom discipline (2026-09-02..09-05)

- Blocker: the informal proof was done, but "Gate 1" allowed stopping once a
  step was reduced to a *literature axiom*, judged insufficiently rigorous
  after the fact.
- Span: `dfe802ee` (09-03) → `6eace26b` (09-04) → `b16d1958` (09-04) →
  `49249e87` (09-05, 816-line cutover).
- Failed pattern, named in `6eace26b`: "A literature axiom is not a
  terminal state... manufacturing a citation for a statement no published
  source proves is a Phase I failure." Old Gate-1 wording ("no *project*
  postulate") let a literature-shaped axiom count as done.
- Breaking commit: `6eace26b` "Split the formalization into Phase I and
  Phase II and rewrite PLAN.md" — Phase I reduces each axiom to a citable,
  field-generic statement with a verified source; Phase II removes every
  axiom down to `propext`/`Classical.choice`/`Quot.sound`, classifying each
  as M (Mathlib), F (standard, upstream) or R (research). `b16d1958` same
  day tightens this to "no third case."
- Mechanism: retirement/process reform, not new mathematics — a
  verification-standard tightening that prevented a false "done." Evidence
  in `stafford38-formal` (context only): `79188b4` pins Lean/Mathlib,
  `219668e` adds a Challenge dossier, `e77e176` records accepted external
  Comparator runs — a comparator/challenge mechanism, not self-check alone.

## Anti-patterns

- Open-ended casework without a compression step is a large time sink: 894
  commits `19e5933e..461e662d` plus hundreds more to 08-28 accumulated a
  21,840-line ledger of narrow "promote/certify packet" leaves before
  `c57e0a0e` made most of it moot.
- Reproving-the-target-in-disguise: Route 2's "exchange negativity" was
  flagged as circular (`fec4b1d4`) — the tell: "proving this would be
  proving the conjecture."
- Citation-as-stopping-point: pre-`6eace26b` Gate 1 let a literature axiom
  read as "closed"; had to be retroactively reopened.

## Process lessons

- Independent multi-pass review, not single-pass self-check, is what
  actually retired a route: "three independent sweeps" (`857c02e5`), "four
  independent reviews" (`c0f48f86`).
- Decision-log entries always name the rejected alternative and why
  (`857c02e5`, `fec4b1d4`, the 08-30 entries) — later work skips
  re-deriving already-refuted repairs.
- A large, often empty-body PLAN.md condensation commit (`695401fd` 4573
  lines, `5547f422` 764 lines, `49249e87` 816 lines) marks a "clear
  accumulated state" checkpoint around the real pivot; the pivot idea itself
  lives in the next commit's body.
- Commit cadence even at peak velocity (22 commits/~14h on 08-30) stayed
  serial single-thread, small atomic commits — not a parallel fan-out.
- Verification used an external independent oracle (Comparator/Challenge in
  `stafford38-formal`) rather than only in-repo type-checking — matches
  JC2's own rule that exact computation needs an independent behavioral
  oracle, not a second script sharing the same characterization.
