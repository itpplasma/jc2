# JC2 early history (2026-09-08 to 2026-09-16): how blockers actually broke

Mined from `git log`. Window: `Initial commit` 615b2b05 (2026-09-08) through
2026-09-16. Commits/day: 4, 90, 115, 269, 235, 105, 311, 893, 540 — a >200x
ramp day 1 to day 8. `docs/route-ledger.md` postdates this window (0 hits);
`docs/proof-graph.yaml` had 311 touches, `PLAN.md` 466 in the window.
Retirement records so far live as commit messages and standalone docs.

## Episode 1 — Generic-fiber Mordell-Weil wave (3a7446fa..7b10daa0, 2026-09-09)

**Blocker**: bound the Mordell-Weil rank `N` of the generic fiber `Xbar_eta`
of `P` over `C(r)` without an `N`-free input, to force `mu=1`.

**Failed attempts**, all refuted in the same integration commit: (a) "generic
direction -> transverse boundary -> per-line Suzuki forces `b=0`" — false, a
branch of multiplicity `m` meets every line through its point with
multiplicity >= `m`; (b) "adjunction at infinity forces `e_j=1`" — false, a
tree with `e_j=2` also satisfies adjunction, nefness, `M^2=mu`, connectedness;
(c) "MW rank bounded by the Q-cover's branch data" — killed by computing
`y^2=x^3+r^m`, `6|m`: same branch data, rank 0 at `m=3`, rank 68 at `m=360`;
(d) "a fiber avoiding the ramified boundary exists by general position" —
false, equivalent to the target statement itself.

**Breaking commit**: 7b10daa0, same day — did not close the blocker, promoted
the two survivable inputs (Xiao's cap `rank<=8`/`rank<=4g+4`, a pointwise
correction bound) and recorded all four shortcuts dead.

**Mechanism**: computation-driven counterexample killing a general-position
heuristic; literature import (Xiao) for the surviving bound. **Precursor**:
each shortcut was a locally plausible one-liner; what broke it was computing
an instance, not further argument.

## Episode 2 — External SSRN proof audited and retired (c866770b, 9fd32c41; 09-10)

**Blocker**: externally supplied preprint (SSRN 7229458, Matysiak) claimed
machinery relevant to JC2 in dimension 2.

**No-gos from full-text audit** (`research/external-inputs-20260910/ssrn-7229458-audit.md`):
Definition 2.1 fails on the identity automorphism itself (`f=xy`, `phi=id`);
Appendix A.3 silently switches the quantifier universal->existential, so the
property holds for any injective map, even non-Keller `x->x^2,y->y`; Theorem
5.1 conflates ring-map injectivity with surjectivity, refuted by that same
`x->x^2,y->y` map (Jacobian `2x`, not Keller, not surjective); Appendix
A.4-A.6 has an explicit monoid counterexample (`H=<t^2,t^3>`).

**Breaking commit**: 9fd32c41 retires the lead same-slice, preserving the
pre-existing all-degree allocation rather than adopting any of the claim.

**Mechanism**: literature import, negative — a mandatory full-read audit (not
abstract-only) producing independent counterexamples per load-bearing step
before contamination. **Precursor**: proactive gatekeeping — the clean-room
policy (67b7d0d1, 43cd44d4, 6ce0678c, 2026-09-09) was already in force one day
earlier.

## Episode 3 — Gradient route retired by literature, not by proof (879244f5, 09-10)

**Blocker**: internal "gradient/boundary" producer route needed a specific
classification result. **What broke it**: full reading of Oka, *Boundary obstructions to the
Jacobian problem*, Kodai Math. J. 6 (1983) — Remark 6.4 is the route's
critical-point filter, Corollary 6.2 kills both interior branches, and Oka's
closing open question is verbatim the producer this lane wanted to construct.
Briançon answered it affirmatively in 1985; Briançon's polynomial and two
Artal Bartolo-Cassou-Nogues-Luengo polynomials were checked against every
support condition and satisfy them.

**Mechanism**: literature import — the question was already closed 40 years
earlier. Same commit records ancillary corrections (a Newton-polygon result
misattributed to Heitmann belongs to Jeffrey Lang; a Moskowicz section
quarantined as repeating a withdrawn claim). **Precursor**: no internal proof
progress for the route's whole life; the break came from reading primary
sources end-to-end.

## Episode 4 — Surface-rigidity cluster killed by a named counterexample (09-09)

Same day, in sequence: 855bf6e0 retires "factorial surface rigidity" against
the Kulikov counterexample; 2880d550 refutes a finite-subring moment bridge;
e018f9e5 refutes a global Hamiltonian groupoid generalization; 0e8ced4d
resolves a quadratic metric family while refuting generic arc selection;
c5a4488f replaces the refuted surface pilot with a polynomial Kähler
completeness route.

**Mechanism**: one classical counterexample object (Kulikov) from the
literature ended a whole rigidity approach in a single commit, faster than
the surrounding lemma attempts. **Precursor**: adjacent sub-lemmas were
failing the same day before the cluster-killing commit — the lane had already
gone slack-free.

## Episode 5 — PLAN narrative bloat forces a structural pivot (1fad2bf0, 09-13)

Not a math break — a process pivot. `PLAN.md` had grown to 1349 narrative
lines (archived verbatim at `docs/history/PLAN-before-corner-machine-20260913.md`).
Rewritten as a "corner-machine dashboard": routes R1-R6 with an evidence
class per step, blockers H1-H7 each with a named owner (controller/Chris vs
the "max" branch), technical packages T1-T8, formalization track F-A..F-F.

**Precursor**: the four commits right before it (67a48090, abc779e1, d43bd628,
7c4a89a1, all 09-12) are blocker-*sharpening* commits — "isolate", "record",
"refine", "sharpen" — blockers better understood but not closed, accumulating
narrative weight, which triggered the restructure.

## Episode 6 — Explosive parallelization after a hard-blocker snapshot (cbe86aeb, 09-14+)

cbe86aeb (09-14, 03:10) is an explicit "proved / expected mechanism / out of
reach" audit of every blocker on R1-R6 (`docs/hard-blockers-20260914.md`).
Commit volume then jumps from ~300-400/day to 893 (09-15) and 540 (09-16)
across many simultaneous lanes (R6-R11), with a repeating pattern: an
executor (Sol/Astra-B/named "fable" sessions) proposes, a reviewer (Opus)
marks CONDITIONAL-PASS, then it is integrated into nodes/gate/PLAN (e.g.
912f5ae5, 4a98d94a, 9bb6bfc6).

The R11 "Gordian-knot" lane (48 "R11 fable" commits in this window) is the
clearest hard, twisty lane: repeated sign/orientation corrections (d7d5a746,
0cc2d39b "fix near-DZ Jacobian/Hamiltonian inversion orientation", d6e815d9
"correct exterior-derivative sign") and outright withdrawals (fb5373ef
"withdraw the peeling-descent inference ... provably does NOT propagate")
before consolidating into one constraint sheet (5461ee44, "so a successor
need not re-derive any of it"). By 09-16 it is narrowed, not closed.

**Mechanism**: parallel counterexample/sign-correction-driven narrowing, no
single breaking commit — yields a reusable constraint sheet, not a proof.
**Precursor**: repeated same-lane sign corrections signal a coordinate
convention never pinned down before derivation started.

## Anti-patterns

- Plausible one-line genericity/transversality shortcuts recur, each needing
  an explicit counterexample to die (Episode 1's four shortcuts, Episode 4's
  arc-selection refutation) — falsify "generic position forces X" by
  computation before building on it.
- Unaudited external literature can cost a full audit cycle for zero payoff
  (Episode 2), mitigated only because a clean-room policy already existed.
- Repeated sign/orientation corrections inside one lane (R11, Episode 6)
  signal a convention that should have been fixed once, in writing, first.
- Narrative documents left to grow unbounded (Episode 5, PLAN.md to 1349
  lines) become their own blocker to navigation.

## Process lessons

- Independent review before promotion (Opus CONDITIONAL-PASS gating an
  Astra/Sol proposal, then integration), present from at least 09-15, appears
  load-bearing for the later parallelization to stay safe.
- The cheapest decisive falsifier (a named classical counterexample, or one
  computed family instance) repeatedly beat further lemma-chasing (Episodes 1
  and 4) — check for one before a long proof attempt.
- Parallelism scaled up (300/day -> 893/day) only after blocker ownership
  and review structure existed (Episode 5 precedes Episode 6): infrastructure
  before fan-out.
- Retirement commits naming *why* a route died, not just that it did (5461ee44,
  879244f5, the SSRN audit doc), let later lanes skip re-deriving dead ends.
