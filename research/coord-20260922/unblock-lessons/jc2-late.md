# How JC2 (late window) unblocked or failed to unblock — 2026-09-17 to 2026-09-22

Scope: `/home/ert/proj/jc2` git history only, read-only mining. The
stafford38/global-stafford/symplectix-stafford itpplasma repos named in the
original request are out of this subagent's assigned scope and are not
covered below. Window holds ~2324 commits; this note follows the lanes
named in the task (connection/Kaliman, A1, F, C, two-map/triad,
big-picture strategy rounds 1-5) rather than the whole graph.

## Episode 1 — Connection-finiteness / Kaliman restart (the flagship break)

- **Blocker**: prove JC2 by showing the "positive adjoint orbit" / connection
  N_+ is finite over C[u] (Kaliman-style), attacked via denominator bounds,
  local lattice certificates, retained-cycle detection, jet gates.
- **Span**: 2026-09-20 13:20 (`0cc74ee1`, `f0a8951f`, retiring two earlier
  predecessor attempts) through construction (`960c4d09`..`9cd4107c`,
  09-20 14:56-17:37), Kaliman-restart discovery (`3b73f715`, `f2a7426a`,
  `cf6a395a`, 09-20 23:47-23:53), a second construction burst
  (`547dcb7e`..`c4ddf3fa`, 09-22 17:40-18:36), to retirement `40603d4d`
  (09-22 19:22). ~2 days 6 hours, dozens of commits.
- **Failed attempts / no-gos**: denominator bounds on connection poles
  (`9b5eb29b`), local gauge certificates (`c4ddf3fa`), "retained-detection"
  reductions (four *simultaneous, identical-message* commits `6b655be7`,
  `9f3e6238`, `81b7c06a`, `8e826db0`, all at 19:14). All archived (not
  deleted) as AUTHOR-PROOF dictionaries per `40603d4d`.
- **Breaking commit / what broke it**: `40603d4d`, importing Deligne's
  global invariant cycle theorem (Hodge II 4.1.1): the resolved pencil
  surface is rational, so H^1=0, so the compact local system Lbar has no
  global invariants. Consequence: "T_c=I at every finite c" is *equivalent*
  to V=0, i.e. to the terminal contradiction itself — not an intermediate
  lemma. Every packet in the lane (denominators, lattices, jets,
  retained-cycle detection) could only ever re-derive V=0 by definition, so
  none of them had "slack" (room to be true without already proving the
  target).
- **Mechanism type**: literature import (classical Hodge theory) exposing
  that the whole attack line was logically circular.
- **Precursor signals**: (a) round-5 (landed in `40603d4d`) states the
  literature audit's claim "no submersion with irreducible genus>=1 fibres
  is known" is *false inside this repo* — the reviewed Briançon calibration
  (`e2ad3926`, genus-1, 3 punctures, all fibres smooth/irreducible) is a
  concrete counterexample, so every "mate-free no-genus-drop" sub-attempt
  was already refuted by a control the repo held before the retirement.
  (b) four identical-message commits landing in the same minute right
  before the kill, a sign several workers were independently reducing the
  same producer with no new content.

## Episode 2 — Torsion / Seifert / Stein-trace (W22 worker)

- **Blocker**: use Seifert-fibred/knot-theoretic invariants at special
  infinity (T123 criterion, then SI-stein-trace chart identity) to exclude
  candidate covers.
- **Span**: `d6f7f986`/`91322f19` (2026-09-21 01:01-02:10, T123 Seifert
  criterion) through `7cbe7697` (2026-09-21 23:53) — ~23 hours, chained
  through `29c85e81` and reviewed at `be49e978`.
- **Failed attempts / no-gos**: exact coset-enumeration Seifert tests to
  index 10 and the degree-342 B4 cover (`fc3bd314`, `91322f19`) pass the
  local Seifert criterion, so it excludes nothing by itself.
- **Breaking commit / what broke it**: `7cbe7697` — Theorem T (chart trace
  identity) shows the transverse-Bennequin bound holds on the chart side
  for every smooth one-prime Y, so MPV17 cannot fail there; Theorem S's
  contradiction is instead an *end-arithmetic vs. chart* mismatch, and no
  Seifert transfer exists at the special-infinity cable end. Route retired,
  a partial "Bridge B" result salvaged and handed off (`29c85e81`); review
  `be49e978` later found the first bridge an unlisted import needing
  repair, refining rather than reopening it.
- **Mechanism type**: internal review finding a scope mismatch (the
  contradiction lived in a different invariant than the one bounded).
- **Precursor signal**: heavy machine-checked computation (coset
  enumeration, exact Seifert covers) kept passing controls without a
  genuine exclusion — the invariant was too coarse for this class, later
  confirmed by the Theorem T vs S mismatch.

## Episode 3 — A1 source-area moments collapse to a reformulation

- **Blocker**: Theorem AM (source-area moment obstruction), built at
  `51df2393` (2026-09-22, pre-round-5), proposed as a new finiteness
  obstruction.
- **Span**: same day, resolved inside round-5 (`40603d4d`, 09-22 19:22).
- **Failed attempt avoided becoming one**: round-5 (`research/coord-20260922/big-picture/round-5.md`
  §2) derives `alpha_n - kappa^-1 P^n Q dP = dG` directly (exact, since it
  equals `d(kappa^-1 P^n Q dP)` up to sign), so AM adds nothing beyond
  what substituting P=T already gives — a one-line collapse, not a
  computation failure.
- **Mechanism type**: exact-identity check (five minutes of algebra)
  catching that an apparently new obstruction was a restatement.
- **What survived**: Theorem SC (a related nonzero-residue statement) is
  kept as a cheap "mate-free falsifier" to reject candidate P without a
  full mate search — the lane is downgraded from "new obstruction" to
  "search pruning tool," not deleted.

## Episode 4 — Fixed-direction lanes parked (triad, F, C, A1 root)

- **Blocker class**: the two-map/triad class (0,3) exclusion (`c7307765`,
  2026-09-22 15:15, "primitive triad-unit obstruction"), the F
  mixed-critical-family exclusion (same commit), and the C reflection /
  A1 oversized-root controls — genuine partial exclusions of candidate
  classes in *one fixed target direction*.
- **What actually happened**: round-5 explicitly **parks**, not retires,
  all four (`40603d4d`, ledger + PLAN diff): "No direction-selection
  mechanism carries that class into a Kaliman direction with g>=2. Reopen
  one only if [a genus-drop-site reduction] reduces to exactly that
  class." These are real, reviewed reductions (ledger entries
  `C_20260922_TRIAD_PRIMITIVE_UNIT_AND_HYPERBOLA_EXCLUSION`,
  `F_20260922_MIXED_CONSTANT_ODD_CRITICAL_FAMILY`) shelved with an
  explicit reopening condition rather than discarded or kept live.
- **Mechanism type**: strategic triage, not a proof event — admitting a
  valid result is off the critical path and stating what reopens it.

## Anti-patterns (with commit evidence)

- **Duplicate parallel convergence on a dying lane**: `6b655be7`,
  `9f3e6238`, `81b7c06a`, `8e826db0` — four identical-message commits
  within 9 seconds, superseded 8 minutes later by `40603d4d`. Multiple
  workers spent a cycle re-deriving a result the retirement mooted.
- **Circular producer surviving many packets before anyone checked
  slack**: the connection lane accumulated denominator bounds, lattice
  certificates, and jet gates (`c4ddf3fa`, `9b5eb29b`, `7498e0a3`,
  `50c46eed`, `08cf0ffc`) across ~2 days before one Deligne-import check
  (`40603d4d`) showed the family could only ever restate V=0. The check
  was cheap; the work preceding it was not.
- **Literature-audit errors propagating as false confidence**: round-5
  documents a wrong claim ("no submersion with irreducible genus>=1
  fibres is known") sitting uncorrected in
  `research/coord-20260922/literature-genus-drop/audit.md` until the
  Briançon control (`e2ad3926`) was cross-checked against it.

## Process lessons

- The decisive move in the flagship episode was a half-page classical-
  theorem import (Deligne), cheaper than the packets it retired — worth
  trying before, not after, several construction cycles.
- **Retire vs. park is a real distinction**: episodes 1-2 were retired
  (archived dead, no resume); episode 4 was parked with an explicit
  reopening trigger, preserving reusable partial results.
- **Fast strategy-review cadence caught circularity quickly**: five
  big-picture rounds landed in one calendar day (`c7307765` 15:15 through
  `40603d4d` 19:22); the retirement came in round 5, as soon as the slack
  question was asked.
- **Exact-identity checks are the cheapest falsifier** (episode 3): before
  reviewing a "new obstruction," check if it is exact/closed under the
  existing coordinate substitution.

## Transfer note for the open plane JC2 project

Reusable diagnostic: for any proposed finiteness/obstruction producer, ask
whether "the producer holds at every tested point" is already provably
equivalent to the unrestricted target (as Deligne's theorem made explicit
here) before spending cycles on it. A producer with no logical slack
passes every control test right up until someone writes that equivalence
down.
