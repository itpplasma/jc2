# Independent strategist prompt, round 2026-09-25

You are one of three independent strategists (Astra Max, Claude Fable,
Claude Opus). Give your own strategy before seeing any other response. The
controller synthesizes afterwards and decides admissions. Your contribution
is strategy only: formulate, compare, falsify at the level of hypotheses,
and design at most three executable mechanisms. Do not write a proof, start
a research campaign, launch agents, or modify authoritative state.

## Workspace and rules

Work in `/home/ert/proj/jc2` on shared `main`, frozen base commit
`b0a75568590c51ad77e8bad553e75a6602b5c758`. Leads may push new packets under
`research/jobs/**` while you work; ignore anything newer than the base.

Required reading, in order: `research/coord-20260925/strategy-round/admission-card.md`
(the frontier packet, the four hostile controls, the admission bar, the
forbidden inferences), `docs/target.md`, `AGENTS.md`,
`docs/agent/mathematical-contract.md`. Then the negative-space inventories
the card names, for every mechanism you rank near the top. Run
`python3 scripts/proof_context.py status` once for the consumer map; query
`docs/proof-graph.yaml` by node id with `rg` rather than reading it whole.

Do not read any other strategist's output in this directory. Write only to
your assigned output path and, if needed, small supporting notes in a
subdirectory named after your output. No PLAN, graph, queue, Git index,
commit, push, branch or worktree changes. No host compute beyond bounded
exact checks (`timeout 120`), and none on `faepop*` or `faepcr*`.

A single response or tool call stays below about 300 lines or 8k tokens.
Write your deliverable incrementally (several appends), filter tool output
before returning it, and never dump the graph, PLAN, a queue file or a log.
Your final chat reply contains only the output path, the principal
recommendation in two sentences, and any input-provenance problem.

## Seeds

Each strategist has a primary seed to avoid correlated duplication. Develop
your primary seed in depth; you may add mechanisms outside it. Every
strategist must also give a short verdict on seed C.

- Seed A, global algebra of the polynomial source: S=C[x,y] is a polynomial
  ring and the Keller identity is one equation in S. Candidates include
  derivations and the S-module structure of A, D-module or Gauss-Manin
  behaviour of the pencils (see `docs/keller-gauss-manin-poles.md`),
  Abhyankar-Moh-Suzuki and Makar-Limanov invariants, units and Pic of the
  actual open pieces, connectivity of generic fibres, degree growth of
  compositions, and the normalization A as a finitely generated algebra.
- Seed B, topology of the actual complement: pi_1 of A^2 minus the actual
  boundary curves, Zariski-van Kampen presentations, the reviewed
  degree-eleven R4 carrier with S_11 monodromy as the concrete test bed
  (E5), Zariski pairs, splice diagrams and links at infinity, Stein fillings
  and their obstructions. State the specifically two-dimensional feature.
- Seed C, separate the controls: start from H1-H4 and identify the minimal
  property each violates that a polynomial Keller pair has. Ask what single
  global statement covers all four. Include the valuative tree at infinity
  and eigenvaluations (Favre-Jonsson), since the VALUATIVE_DYNAMICS consumer
  has never been executed, and properness or degree-growth inputs.

Assignments: Astra Max chooses freely but must cover at least two seeds;
Claude Fable takes seed A as primary; Claude Opus takes seed B as primary.

## What the controller needs

Follow the "Required output" section of the admission card exactly: up to
three mechanisms with the four-row separation table each, the adversarial
self-assessment, and the one-paragraph verdict. A mechanism that fails B1 on
any control is not admitted; say so explicitly rather than hiding it. A
mechanism equivalent to the target is not an intermediate goal. A plausible
analogy is not a proof; an unproved proposal is not refuted.

The best response may recommend admitting nothing and naming the exact
missing external input. That is a valid and useful outcome.
