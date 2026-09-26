# Unblock lessons from the Stafford programme

Source: `/home/ert/proj/stafford` (read-only mining), 1410 commits,
2026-08-13 to 2026-09-01. Goal: Stafford 1978 Conjecture 3.8 (scalar
identity in the Weyl algebra `A_n(k)`) and Bellamy cyclicity 3.4. Daily
commits: 12(8/13) 127(8/14) 169(8/15) 110(8/16) 119(8/17) 117(8/18) 87(8/19)
84(8/20) 91(8/21) **9(8/22)** 31(8/23) 60(8/24) 57(8/25) 70(8/26) 105(8/27)
85(8/28) 51(8/29) 24(8/30) 2(9/1). The 8/22 trough precedes a restart; the
8/30-9/1 tail is the terminal claim and its walk-back.

## 1. Route-1 refutation (falsification pre-empting an open attempt)
Blocker: published "Route 1" alternating-budget cofactor construction.
Failed repair (rejected): adjoining missing kernel directions — inflates
`Second_D`, worsens the budget. Breaking commit `f7661825` (2026-08-20):
three independent sweeps show obligation 1 false for `x1^k` (k=3,4) by
out-of-window cancellation, and the budget lossy by ~D (GK-dim 3 vs 2).
Mechanism: counterexample-driven + growth audit. Commit states the lesson
directly: "the falsification sweep cost one round and preempted an
open-ended proof attempt." Target 3.8/3.4 stayed OPEN; only the
configuration died, successor precondition (Bernstein-dim-2 window) named.

## 2. Route-2 "circularity": a false retirement caught by review
A note claimed Route 2 circular (petitio principii), proposing retirement,
while its own text already conceded "strict formal petitio principii: NO".
Breaking commit `a326de5f` (2026-08-20): review traces Prop 6.1 step by
step, shows (RC)=>(S_min) is machine-checked FALSE by an explicit
countermodel; the note conflated "equivalence at the minimizer" with
"presupposition". Only the cheapest, globally-minimal claim form dies;
stronger forms (`S_route`, `S_forall-h`, `S_asym`) escape. Mechanism:
proof-theoretic audit + countermodel against the retirement argument
itself. Precursor: a self-doubting retirement note is a sign the
*classification*, not the math, is overstated.

## 3. Extremal-quotient-freezing route killed by an explicit pencil
Blocker: selecting a "numerically extremal" bad quotient and freezing it
under perturbations. Breaking commit `dbd5e3f4` (2026-08-24): the
implication "extremal quotient => fixed quotient => idealizer derivative"
is false by an exact `A_2` pencil `P_{r_t}`, `r_t = x_2+t d_2` — every
cofactor in a 2-dim window is individually minimal, yet the obstructing
quotient moves through a whole projective line (nonzero Quot tangent
`tau_delta`), with independent oracle
`research/moving_extremal_obstruction_oracle.py`. Mechanism:
impossibility-of-failure-object (explicit counterexample, not asymptotics).
Precursor: bare numerical invariants (kernel dim, annihilator degree) kept
failing to force geometric rigidity in this programme.

## 4. Stafford 3.1 fixed-coordinate shortcut, retired same day
Commit `a1258432` (2026-08-24), same SEL-001 session as #3. The retirement
itself was formalized: `proofs/stafford31_fixed_coordinate_obstruction.lean`
(174 lines) plus a dedicated checker landed in the same commit. Lesson:
load-bearing retirements shipped with an executable witness, not narrative
only.

## 5. Monic staircase: two nested shortcuts refuted by countermodel
Span `817acafd` (00:46) -> `7759a344` (02:18), 2026-08-25, ~90 min apart.
Blocker: hoping bare connection data (`[nabla,Y]=1`) forces `Y`-surjectivity,
needed for a cancellation bridge. Breaking commit `7759a344`: minimal
countermodel `B=Q=Q[Y]`, `nabla=d/dY` — cyclic, relation holds, torsion-free,
yet right-mult by `Y` is NOT surjective. Formalized in
`proofs/monic_staircase_surjectivity_countermodel.lean`, independently
Luna-replayed. Mechanism: minimal Lean countermodel against an over-general
bare implication. Precursor: the claim was scoped narrowly ("below the
abstract uniform-torsion interface... not a claim about the terminal
theorem") before refutation, keeping the parent route undamaged.

## 6. The 8/22 trough and the 16-agent restart
Commit throughput collapsed to 9/day on 8/22 (vs 80-170/day around it);
`6bee5628` (8/21) explicitly "stop[s] the singularity shards from
selftesting" — a self-referential loop being cut. Breaking commit
`e8af2797` (2026-08-23), 345-line ROADMAP handoff: new Codex session,
`gpt-5.6-sol` at `xhigh`, `multi_agent_v2` raised 4->16 concurrent slots,
two stale Macaulay2 jobs killed, Pi/OpenCode disabled for the restart. Same
day, `ff192404` "k=2 class theorem UNCONDITIONAL" — an exhaustive
computational ladder (3125/3125 box battery, 28-operator atlas) replaced
earlier open-ended symbolic attempts. Mechanism: parallelism/compute-scaling
pivot -> computation-driven exhaustive sweep. Precursor: a session
re-testing its own artifacts with falling commit velocity is a
slack/circularity signal worth stopping for.

## 7. SRM retracted 80 minutes after being retired
Span `ab40e383` (06:58) -> `0139ffcf` (08:18), 2026-08-29, same author.
`ab40e383` "Bank the source-growth lemma; retire fixed-family SRM" proved
`r_D ~ dim L_D ~ D^q`, declared fixed-family SRM "essentially solved",
relocating the blocker to quantifier order (`exists D forall S` vs
`forall S exists D_0(S)`). `0139ffcf` "Amend the SRM assessment: the
deflation does not retire the microlocal estimate" — same day — shows
`rank(d kappa_D) <= dim S` only holds for *fixed*-dim `S`; occurring
families have `dim E_D ~ D^{2n}`, so the microlocal estimate stays
load-bearing. Mechanism: same-day self-critique caught an overclaim before
it propagated. Commit names the pattern itself: "third external item of the
day, a critique of the second, and the sharpest" — rapid-fire same-day
critique chains were already the practice.

## 8. Terminal claim (8/30) walked back to "candidate" (9/1)
`8fc7d260` (2026-08-30) "prove universal Stafford 3.8 by coisotropic
exclusion" (704-line PLAN.md contraction). Mechanism: literature import
(Gabber coisotropy, D-module characteristic varieties, an imported
Schnell PDF) + a repaired geometric limit. Review
`review-asymptotic-conormal-coisotropic-2026-08-30.md`: "PASS AFTER
REPAIR" — the tangent-limit sketch hid two steps (Grassmannian limit
through normalization ramification; lifting a limiting hyperplane to
nearby tangents), repaired via a DVR argument. Companion review
`review-stafford-universal-dmodule-2026-08-30.md`: PASS, with an explicit
check that `SOURCE-XN` is not used circularly. Walk-back: `f7d54f72`
(2026-09-01) "Mark archived universal claim as a candidate" reclassifies
leaf/parent status `PASS` -> `SUPERSEDED / OPEN FORMALIZATION`: the proof
was paper-level/literature-backed, never an end-to-end Lean theorem. States
the canonical continuation is `itpplasma/stafford38`, "whose formalization
coverage records `end_to_end_lean_theorem: false`" — the successor repo
exists to close exactly the gap this repo's PASS review left open.
Precursor: "PASS AFTER REPAIR" (not a clean PASS) on the decisive lemma,
reviewed by algebraic-geometry specialists rather than a Lean checker, is a
sign a literature-style proof needs a second, formalization-specific gate.

## Anti-patterns
- Retirement notes conceding doubt in their own prose (#2) still proposed
  retiring the route.
- Self-referential "shard" testing loops (#6, `6bee5628`) burn commits
  without narrowing the target; falling velocity (8/22) was the symptom.
- A same-day retirement amended by the same mechanism hours later (#7)
  shows single-pass retirement claims are not reliable without a second
  adversarial pass.
- A "PASS" verdict on a literature-heavy paper-level proof (#8) was not a
  closed theorem; the gap surfaced only after the fact, needing a whole
  successor repository.

## Process lessons
- Falsification-first: routes were killed by cheap sweeps (#1, #3, #5)
  *before* investing in open-ended proof, named explicitly as time-saving.
- Every load-bearing retirement in this sample shipped an executable,
  replayable witness in the same commit (Lean proof + checker, or Python
  oracle + shell checker); narrative-only retirements were not final.
- Model/parallelism allocation was itself a lever: the 8/22 stall broke via
  `multi_agent_v2` 4->16 and a model switch (`gpt-5.6-sol`, `xhigh`), not a
  new mathematical idea (#6).
- Author/reviewer separation by role ("independent Sol audit", "independent
  Luna replay") was used throughout, including for reviewing retirement
  claims themselves (#2) — author-is-not-referee, consistently applied.
- Formalization debt compounds silently: a reviewed "PASS" can still be
  non-terminal without end-to-end machine checking (#8) — track that as a
  status field distinct from the proof review verdict, as the successor
  repo now does.

Commits cited: `f7661825`, `a326de5f`, `dbd5e3f4`, `a1258432`, `817acafd`,
`7759a344`, `6bee5628`, `e8af2797`, `ff192404`, `ab40e383`, `0139ffcf`,
`8fc7d260`, `f7d54f72`.
