# JC2 research contract

The immutable target is original unrestricted JC2 over C, with all four
polynomial inverse identities, or an exact genuine plane Keller
counterexample (`docs/target.md`). The target remains OPEN. The mission is
to close it by the corner machine of `PLAN.md` and to deliver the proof as
a paper, as the producer `jc2_of_mu_one_producer` of `itpplasma/jc2-formal`,
and as a Palomar package.

`PLAN.md` is the sole live dashboard. Read it together with `docs/target.md`
and the relevant nodes of `docs/proof-graph.yaml`; open a research note only
when the active question needs it. Do not create a parallel status system.
The archived narrative `docs/history/PLAN-before-corner-machine-20260913.md`
and the handoff/obstruction records in `research/general-pq-carry-20260911/`
are history and controls, not instructions.

## Roles and branches

- `main`: merged truth. Only the controller fast-forwards `chris` into it.
- `chris`: the big unblocks (PLAN section 3, H1..H7), worked by the
  controller and Chris. New mathematics is proved here.
- `max`: the technical packages (PLAN section 4, T1..T8), worked by
  Maximilian's lane. Mechanical, verifiable, no status promotion; `main` is
  merged into `max` after every chris wave.
- `itpplasma/jc2-formal`: the Lean development (PLAN section 5), branch
  `corner-machine`, gate `bash scripts/verify.sh`; `Challenge.lean` is never
  touched. Gate F: a statement is formalized only after it is PROVED HERE
  and reviewed on paper in this repository and shown to be load-bearing
  for the producer; reusable, non-proof-specific lemmas go to
  `itpplasma/algebraic-analysis` and are consumed pinned.
- Model policy: no frontier-model research lanes for the blockers of
  PLAN section 3. Bounded worker runs (Sol, Luna) only for the technical
  packages, always with an exact checker, never promoting a status.

## Stop list

Do not work on anything listed in `PLAN.md` section 7 (cusp-only
attempts, the universal producers G0/G1 and their feeders, the two-ended
budget, tuple-specific searches, immersed-reduction and family-minimality
arguments, the earlier direct-route handoffs). Their graph nodes carry
`execution: OBSOLETE-STOP`. A task is live only if it is in PLAN section
3 (chris) or section 4 (max).

## Evidence discipline

Keep PROVED HERE, QUOTED-CHECKED, CONDITIONAL, REFUTED, AUTHOR PROOF and
OPEN separate. A result is promoted to PROVED HERE only with a frozen
candidate (SHA256), a checker with an independent oracle, and a written
review recorded in `chris-wave-independent-reviews-20260913.md` or its
successor. Finite computation is a proof only of the fixed system it
computes; an exact computer-algebra certificate for a fixed (m,n) is a proof
for that (m,n) and nothing more.

```text
finite computation != universal proof
formal proof != statement faithfulness
conditional consumer != construction of its hypothesis
special class != terminal theorem
literature theorem != verified applicability
review verdict != project promotion
```

Preserve exact algebraic scope:

- retain every zero-coefficient stratum, every kernel constant of the
  root-projection normal form and every lower fractional mode;
- polynomial descent must be explicit (membership in the descent ring);
  fraction-field finiteness, Laurent polynomiality and integrality are
  not descent;
- never truncate a row system without the leading-form bound that makes
  it finite; the finite-row hostile family and the completion control
  f+alpha*w exist for this reason;
- keep source-root, coefficient and Keller-sheet covers distinct;
- do not promote fixed-degree-pair closure or modular replay to an
  unrestricted statement;
- do not identify GGV's degree-gcd minimality with degree-sum minimality
  without the bridge lemma;
- the cusp of the boundary parametrization is not used by the machine;
  do not reintroduce cusp-only arguments as load-bearing steps.

Hostile controls every argument must survive: the completion control
f+alpha*w (everything except descent), max's finite-row family (violates
the leading form), the (32,48) near-Keller control (fails J_11=0), the
extreme-row control (fails row 2), the Jacobian-zero composition
controls, the automorphisms P=x+y^n, Q=y+P^k.

## Working method

Before substantial work, freeze a compact working packet:

```text
TERMINAL CLAIM: exact target and quantifiers
ESTABLISHED: only facts needed by the proposed step
FIRST GAP: first unsupported implication or missing construction
FALSIFIER: what would kill the proposed step/mechanism
FORBIDDEN INFERENCES: exact recorded mistakes relevant here
CHECK: proof obligation, counterexample, source audit, or exact computation
```

Work backward from the terminal claim to the first load-bearing gap. Use
one mode at a time: DISCOVER, FALSIFY, REPAIR, REVIEW, INTEGRATE. Stop a
proof attempt at its first unsupported inference; name it exactly. State
every exact prediction before running the computation. When review defeats
a step, blacklist the failed inference, not the area.

## Commits and gates

Work in coherent waves; one commit per checkpoint (a theorem, a decisive
obstruction, a reusable control, a route-changing repair). Before every
push: reconcile `main`, run every directly relevant checker, validate
changed YAML/JSON, rebuild the proof map
(`python3 docs/proof-map/build_proof_map.py --build` must report zero
errors), update `PLAN.md` and `docs/proof-graph.yaml` once for the wave,
inspect the diff as one mathematical checkpoint. Every note has a checker;
every checker has an independent oracle where a proof is claimed. There is
no generic executable game layer and no parallel dashboard.
