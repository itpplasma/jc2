# Atlas slice: research/frontier-global-20260920/

Scope: `research/frontier-global-20260920/` (dirs `C/`, `C/rootunity-zvk-20260921/`).
392 files in `C/` + a small `rootunity-zvk-20260921` sub-programme. Dates
2026-09-20 (13 commits) to 2026-09-21 (118 commits), plus uncommitted 21 Sep
additions (306, 307, deepest-rotational-multicore, infinity-separation-conductor,
same-tube-stable-letter-boundary-obstruction + 3 checkers, all in current
`git status`). `docs/proof-graph.yaml` carries **131 distinct node IDs** whose
`review:`/`files:` point into this directory (101+ `INDEPENDENT-PASS-WITH-SCOPE`,
several `AUTHOR-PROOF`, 6 still bare `OPEN`, 1 `REFUTED`, 2 repair-required).

## MISSING (relevant, not named in docs/frontier-index.md or PLAN.md)

- **research/frontier-global-20260920/C/ — the "C programme" (whole directory), 131 graph nodes.**
  Not mentioned by path or node ID in `docs/frontier-index.md`, `PLAN.md`, or
  `docs/route-ledger.md` (all three: 0 grep hits for `frontier-global-20260920`).
  **RELEVANCE: HIGH.** This *is* the detailed working-out of the frontier-index
  node `C_20260922_PI1_COVERING_OBSTRUCTION` residual line — "graph duals
  (B_(r+1)), non-ordinary members, m'>1, REDUCIBLE UNIONS — OPEN" — and of
  PLAN.md's "Covering route, note-47 residual list: ... reducible-S_F survivors
  ... then unions of graph duals" task. It works nodal/cuspidal union sources,
  B4/braid monodromy images, E6/E8 root-system presentations for peripheral
  structure, reducible non-proper divisors, and special-infinity families —
  the exact objects the covering route still needs decided. It should be added
  as a named sub-branch under the `pi1-covering` residual, or PLAN.md's
  note-47 task should point here as the current working state instead of
  restarting from note 47 cold.
  Current open frontier tips (bare `OPEN` in proof-graph, i.e. where the
  programme itself stopped): `C_20260920_QUARTIC_PERIPHERAL_TRANSPORT`,
  `C_20260920_UNIVERSAL_SOURCE_LABELLED_INCOMPATIBILITY`,
  `C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION`,
  `C_20260921_HIGHER_NONORDINARY_COMPONENT_FRONTIER`,
  `C_20260921_REDUCIBLE_NONGRAPH_CONTACT_TREE_FRONTIER`,
  `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER`; plus one `REFUTED`
  (`C_20260921_DEEPEST_R3_NONCOPRIME_SCOPE_CONTROL`) and two flagged for repair
  (`C_20260921_MAXIMAL_CUSP_UNIVERSAL_SPACE`, `C_20260921_RIGIDITY_WEIGHT_SCOPE`).
  Newest uncommitted notes (306/307 + the three `*-20260921.md` singles) extend
  the same programme into "stable-letter boundary obstruction", "deepest
  rotational multicore" and "infinity-separation conductor" — all still author
  work or freshly Luna-reviewed, not yet folded into any index.

- **research/frontier-global-20260920/C/rootunity-zvk-20260921/** (2 notes +
  3 checker scripts + `root_motion_rational.json`, 21 Sep). Chebyshev
  reduction and "certified marked generation" for root-of-unity source data,
  feeding `C_20260921_ROOTUNITY_CERTIFIED_MARKED_GENERATION` (reviewed at
  306/307-era notes). Not separately named in frontier-index.md. **RELEVANCE:
  medium** — feeds the same B4/torsion covering-route machinery above; treat
  as part of the C/ programme rather than a separate line.

## In index already

- Nothing in this slice is currently named in `docs/frontier-index.md` or
  `PLAN.md` by path. (`docs/proof-graph.yaml` is the only place that indexes
  it, via the 131 node IDs above — graph presence is not the same as frontier-index
  or PLAN visibility, per the coordinator's own evidence-vs-intake distinction.)

## Structure / how it reads (for whoever integrates it)

- File pattern is tight and mechanical: an odd-numbered/named "producer" note
  (AUTHOR-PROOF) immediately followed by one or more `luna-review-*` notes
  (INDEPENDENT-PASS-WITH-SCOPE, scoped PASS/repair verdicts) — visible e.g.
  01→02, 03→04→04b→05, 100→101, 251→252, 255→257, 306, 307. This is a
  legitimate author/review pair discipline, not duplication.
  `research/frontier-global-20260920/COORDINATOR.md` (16K, 20 Sep) is the
  programme's own handoff/contract doc explaining scope, the `sage
  check_hermitian_euler.py` oracle, and which threads are closed vs live as of
  its writing — read this first before touching any individual note.
- Thematic sub-threads inside the single numbering (not separate directories):
  nodal/cusp exclusion (01–09), E6/E8 root & ribbon presentations (100–113,
  255–261), union/reducible-source and graph-dual machinery (117–120, 251,
  262–296), special-infinity/conductor family (280–283, 298, 306–307,
  loose `infinity-separation-conductor-20260921.md`), rootunity/B4 monodromy
  (rootunity-zvk-20260921/, 278–279, 297).
- Every `INDEPENDENT-PASS-WITH-SCOPE` here is explicitly scope-bounded in its
  own `boundary:` field (per grep sample) — none claims unrestricted JC2;
  treat each as a real but narrow reviewed lemma, consistent with the
  project's evidence-vs-promotion distinction.

## Not read in full (per output-size budget)

Individual note bodies beyond first ~20-30 lines were not read; this is a
directory-level catalogue only. A follow-up integration pass should have
someone read `COORDINATOR.md` in full plus the 6 open-tip notes above before
deciding how this folds into `docs/frontier-index.md` / `PLAN.md`.
