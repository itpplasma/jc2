# Executable JC2 mathematical-frontier game

This directory is an executable instrument for the repository's existing
`math-frontier` workflow. It does not define the terminal theorem, replace
`PLAN.md` or `docs/proof-graph.yaml`, or certify mathematics.

## Authority and compatibility contract

Project-local state owns the mission. In this repository the authority order is:

1. `docs/target.md` for the immutable terminal statement;
2. `PLAN.md` for the sole live mathematical dashboard;
3. `docs/proof-graph.yaml` for the small load-bearing claim graph;
4. frozen theorem/counterexample sources named by the active frontier packet;
5. `research/game/snapshot.json` only as a generated machine projection.

The workflow is intentionally compatible with
`krystophny/prompts:skills/math-frontier/SKILL.md` and its research-program
composition rules: DISCOVER / FALSIFY / REPAIR / REVIEW / INTEGRATE, one
controller for authoritative promotion, distinct parallel mechanisms rather
than repeated votes, sparse persistence, and continuation from the terminal
mission after every durable delta.

The executable layer keeps the original "Scheme" game idea narrow:

- **mechanisms/models** make structured, falsifiable predictions;
- **frozen controls** are already-established positive or negative observations;
- **candidate cases** are exact environments on which surviving mechanisms can
  disagree;
- **replay** is falsification/regression, not theorem certification;
- **discrimination** chooses the cheapest registered exact case separating two
  surviving mechanisms;
- **integration** remains a mathematical/controller action outside the game.

Thus the game never promotes its own output. A passing model means only that it
has not contradicted the registered controls.

## Frontier packet

`status` exposes the same compact load-bearing packet used by `math-frontier`:

```text
TERMINAL CLAIM
ESTABLISHED
FIRST GAP
FALSIFIER
FORBIDDEN INFERENCES
CHECK
```

It also exposes the repository's frontier-selection policy. There are always
two views of the open work:

1. **cheap discriminator** — the lowest-cost exact case that can distinguish
   concrete mechanisms or close the immediate first gap;
2. **terminal leverage** — the smallest universal abstractions whose success
   would delete whole families of future cases.

Cheap cases are valuable when they test or generate a universal mechanism. They
must not become a substitute for the high-leverage lane.

Normal entry points:

```bash
python3 research/game/run.py status
python3 research/game/run.py fast
python3 research/game/run.py priorities
```

Candidate mechanisms:

```bash
python3 research/game/run.py replay --model NAME
python3 research/game/run.py discriminate MODEL_A MODEL_B
python3 research/game/run.py check-case CASE_ID
```

`full` reuses selected existing exact JC2 checkers. Passing them is evidence
about those checks only, never a universal proof.

## Open-ended discovery

Registered models and cases are not a whitelist. New mechanisms from any
mathematical area are encouraged when they attack a load-bearing first gap,
preserve the unrestricted terminal quantifiers, state falsifiable consequences
when possible, and survive applicable controls.

After two serious cycles returning `NO_DELTA`, `RETURNS_TO_HARD_CORE`, or the
same uncontrolled premise, stop extending that mechanism. Generate at least
three genuinely different mechanisms or abstractions and use a discriminating
exact test or theorem check to choose among them.

A local case wave should also ask what it teaches the terminal-leverage lane.
For the current spectral frontier that means looking for an all-beta
torsion/scalar-bracket obstruction, a uniform singular/generalized-Jacobian
argument, a terminal descent/lift theorem, or the arbitrary-p,q digit-defect
producer rather than merely accumulating beta=5 and beta=7 eliminations.

## Evidence discipline

Retracted claims are permanent negative controls. Frozen author proofs are still
AUTHOR PROOFS until independent review. Exact computation, replay, CAS output,
or formalization never upgrades the evidence class by itself.

The game must preserve coefficient-zero strata, source-root/coefficient/Keller
cover distinctions, actual polynomial descent, and every explicit non-claim in
the authoritative state.

## Persistent mission loop

A theorem, route obstruction, experiment, or commit is a checkpoint, not a
stopping condition. After every genuine delta: integrate it, run applicable
checks, commit/push, recompute the first gap from the terminal mission, and
continue.

Stop only at terminal proof, terminal counterexample, or a precisely identified
unavailable external input with no remaining executable route.
