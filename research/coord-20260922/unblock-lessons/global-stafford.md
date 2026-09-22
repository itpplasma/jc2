# Unblock lessons from global-stafford (itpplasma, local checkout `/home/ert/proj/global-stafford`)

36 commits total, all 2026-09-06 to 2026-09-08 (`2bdaf26`..`6688d6d`). Terminal
claim `1=dR+FdS` for every nonzero `d` in `D(X)`, `X` smooth integral affine
over a characteristic-zero field. Read-only mining; no edits made there.

## Episode 1 — the elementary-gauge lane is circular (no slack)

- Span: `2cce12a`..`8fb0d89`, 09-06, ~13 commits in one day, none banking a
  positive terminal step.
- Blocker: after closing "algebraic low-hanging" lemmas (`2cce12a`), the
  programme cycled full-gauge pole removal, fixed-cofactor routes, and a
  global etale-coordinate map, each falsified in the same session
  (`231604b` "Falsify full-gauge pole removal and two global closure
  shortcuts"; `762dbf6` "Exclude falsified full-gauge, fixed-cofactor, and
  global-coordinate routes").
- No-gos: `notes/global-closure-obstructions-2026-09-06.md` Prop 3.1 (full
  gauge pole removal false), Prop 4.1 (producing the class of 1 directly is
  too strong), Prop 5.1 (no global etale-coordinate map on a smooth affine
  surface in general).
- Breaking commit: none — the lane was **redirected**, not solved, at
  `9c546b8` ("Reset Global Stafford frontier to pointed descent").
- Mechanism: retirement. `docs/proof-graph.yaml` node
  `gs-pointed-stable-range-old`: `status: retired`, `reason: repeated
  refinement changes d; finite-length/GK descent has an explicit A2
  nontermination chain`.
- Precursor signal: many small same-day commits that never bank a theorem,
  each new route proposed from the wreckage of the last — that churn
  pattern is the circularity signature.

## Episode 2 — scalar pole-clearing closed exhaustively, not just retried

- Span: `b69399e`, `bef1232`, `dd7951c`, 09-07 morning.
- Blocker: can one scalar `h(y)` clear the pole in a fixed pointed
  certificate, for some choice or infinite family of choices?
- Method: `notes/scalar-clearing-nontermination-2026-09-07.md` proves a
  full classification: `J_h=R` iff `h` is a nonzero constant. Monomials
  fail because the obstructing resonance `z=1/N` moves with `N` rather than
  exhausting a fixed finite set; every multi-term Laurent polynomial fails
  by a root-extension + PBW tensor-factor argument.
- Breaking commit: none — `dd7951c` records the falsification and keeps
  GS-DESC open rather than closing the terminal claim.
- Mechanism: exhaustive negative classification over an infinite family
  (not incremental counterexamples) is what let the team retire scalar
  clearing permanently instead of revisiting variants later.

## Episode 3 — the decisive blocker: all-N cofactor-degree escape (`d8e506d`)

- Span: culminates 09-07 14:02 in `d8e506dd`, after G9-G14 machinery
  (`8f26448`, `ec87446`, `2083caa`) built positive source-selection tools.
- Blocker: is finite-dimensional `ad(d)`-stable control universal, and does
  bounded formal/nilpotent lifting over a central parameter `t` imply
  algebraic descent?
- Failed attempts, both in `notes/pointed-control-audit-2026-09-07.md`:
  - Thm 3.1/Cor 3.2: for `H=p^2+x^3`, the locally-finite adjoint part equals
    `k[H]`; every finite-dim `ad(d)`-stable source fails, at every finite
    control size — kills finite-adjoint-closed control as a universal
    hypothesis.
  - Thm 5.2 ("all-N cofactor-degree escape"): for nilpotent family
    `F(t)=-x(1+ty)`, a certificate exists mod `t^N` for every `N`, but its
    right cofactor has PBW `y`-degree `>= N-1` for **every** such
    certificate — correction cost is unbounded in `N`, so the formal limit
    never algebraizes.
- What did NOT break: the note keeps live two positive certificates for the
  same input (`F=x`, and `pq`) and Lemma 6.1 (bounded approximate
  certificates DO give a generic one) — the no-go is scoped to exactly
  "finite-adjoint-closed" and "unbounded" lifting.
- Mechanism: impossibility-of-failure-object (weighted PBW grading +
  induction) plus an explicit unbounded-cost counterexample. The commit
  message schedules the next move itself: "genuinely source-changing
  two-open descent next."
- Precursor signal: the obstruction is proved in the same commit that
  retires the old target and names the missing ingredient — the no-go
  doubles as the design spec for the fix.

## Episode 4 — the break: decoupling order from precision (`47f4dcb`)

- Span: `47f4dcba`, 09-07 14:36, 34 minutes after `d8e506d`.
- Exact quantitative asymmetry: Theorem 5.2's correction order grew *with*
  precision `N`. The new construction
  (`notes/source-changing-descent-2026-09-07.md`) fixes the correction's
  order bound `M` (and chart data `l`) **before** choosing `N`:
  `F_N = B + f^(N-l-M) T_N`, `ord(T_N)<=M` for fixed `M`, valid for all
  sufficiently large `N` off finitely many zeros of a scalar polynomial.
  Precision growth costs only a scalar exponent, never operator order.
- Mechanism, made rigorous: Lemma 1.1 "contractive error powers" — if
  `E=f^L P`, `ord(P)<=r`, `L>r`, then `E^j in f^(jL-(j-1)r) R_(<=jr)`, so a
  finite geometric series kills `E` mod any fixed `f^m`. Lemma 1.2 turns
  this into exact "boundary protection": a new source differing from the
  old by `f^L T` stays successful on every old chart once
  `L > M + ord(d) + ord(V_g)`, with new cofactors computed explicitly.
  Section 3's squared-annihilator (`e^2`) extraction supplies such `F`.
  This is a source-changing/strengthened-induction move: it abandons the
  old source's ad-invariance requirement rather than repairing it.
- Failed-attempt contrast: same central-parameter idea as Episode 3, but
  there `M` grew with `N`; here `M` is fixed and only a scalar exponent
  grows — a single quantifier-order change is the whole asymmetry.
- Result: 679 exact rational PBW regression assertions pass
  (`research/check_source_descent.py`); explicitly marked "paper proof
  candidate only," review pending.

## Episode 5 — review tightens, does not overturn (`9a096dc`)

- `0c9d703` → `9a096dc`, ~1 hour. Two independent-context adversarial model
  reviews against gates R1-R6 found "no invalid implication," but one real
  presentation gap (R2: evaluation at `t=N` silently commuting with
  `tau_(-2t)`) was closed by adding a right-moved conjugation variant
  (Remark 4.2) that removes the automorphism dependency from the
  load-bearing chain — a strictly simpler proof surfaced because of review
  pressure. Distinguish this from Episode 3: a presentation gap, not a
  structural impossibility.
- Formalization followed immediately in a separate repository
  (`itpplasma/global-stafford-formal`), Phases I-III (`af78c38`,
  `d5350e9`, `b5654dd`) all same day, with an independent-clone replay
  recorded by sha256 in `PLAN.md` rather than trusted from the authoring
  session.

## Anti-patterns

- Same-day churn without a banked theorem (Episode 1) is the clearest
  circularity signature; it ended only by explicit redirect (`9c546b8`)
  plus a one-line concrete `reason:` in `docs/proof-graph.yaml`, never by
  winning inside the lane.
- Conflating "no mechanism found yet" with "mechanism impossible" was
  avoided deliberately: `d8e506d`'s note has a dedicated "Not excluded"
  paragraph immediately after each theorem, stating exactly what the no-go
  does not rule out.
- Byte-for-byte archival of PLAN/decision-log before each major rewrite
  (`notes/history/PLAN-before-control-audit-2026-09-07.md`,
  `...-before-source-descent-2026-09-07.md`) made every pivot's before/after
  diff auditable later — stronger than freezing only a ledger line.

## Process lessons

- A no-go that also names the next testable target (Episode 3's commit
  message) converts a blocked lane directly into the next episode's task:
  zero idle time between `d8e506d` and `47f4dcb` (34 minutes).
- Exhaustive classification over an infinite family (Episode 2) beats
  incremental counterexamples for permanently retiring a whole strategy
  class.
- Two independent-context adversarial reviews before formalization
  (`AGENTS.md`: "parallel work is appropriate only for genuinely
  independent checks, not simultaneous edits of PLAN/graph") caught a real
  gap cheaply, before Lean cost was spent.
- The winning mechanism (Episode 4) is a pure quantifier-order fix: fix the
  invariant (order bound) before the varying parameter (precision); the
  losing mechanism let both grow together. Worth checking JC2 blockers for
  the same shape — is an "obstruction growing with precision/degree"
  actually an artifact of quantifying the bound after, rather than before,
  the growing parameter?
