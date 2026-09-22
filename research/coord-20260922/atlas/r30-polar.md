# Atlas slice: research/r30-general-polar-rules/ (r30-polar)

Directory: ~350 files, 18-20 Sep 2026, 314 `R30_*` proof-graph nodes (107
INDEPENDENT-PASS, 151 IPWS, 37 ECS, 7 OPEN, 3 REFUTED). Not a single dead
directory: it is a large closed(ish) programme with a few genuinely live
threads. Neither `PLAN.md` nor `docs/frontier-index.md` mentions `R30`,
`general-polar-rules`, `path-e-high-genus`, or "Route E" anywhere (grep,
0 hits both files). `docs/route-ledger.md` documents R30 extensively
(§"R30 general polar-rule programme", lines 1642-4239) but that is a
history ledger, not the live routing surface the reader is told to check
first.

## MISSING (relevant to the live frontier, not in PLAN.md / frontier-index.md)

- **R30 core Q3 contact/polar-budget synthesis** (`00`-`165*` numbered
  notes + `*-luna-review.md` pairs, ~165 note pairs, 18-19 Sep;
  `00-general-polar-rules-and-falsification-programme.md`,
  `02-literature-prior-art-and-provenance.md`). Claims: two AUTHOR-PROOF
  elementary identities (branch-complete Euler critical-value identity;
  generic/simple-zero first-band contact bounds), then a long chain of
  EXACT-COMPUTATION-SCOPED / INDEPENDENT-PASS-WITH-SCOPE Q3-partition
  stratum exclusions (`[2,2,2]`, `[2,2,1,1]`, `[4,2]`, `[4,1,1]`, ...)
  building toward a degree-uniform sparse-seed formula and a 24-unit
  polar-budget closure at the tested weighted-degree cell `(u,v;r)=(2,3;2)`.
  Stopped: note 00 states JC2 remains OPEN; the fourfold `[4,2]`/`[4,1,1]`
  audit is explicitly open, and the note-00 scope caveat (the `C0=0` chart
  is not covered) still stands. **Relevance: HIGH.** Two of its identities
  are actively consumed downstream: `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`
  is cited by the live covering-route base programme
  (`research/unblock-round-20260920/torsion/17-t3-seifert-criterion.md:55`,
  Corollary 7.1, in the T3-survivor line-component argument), and
  `time-pole-degree-and-missing-sheet-budget-20260919.md` /
  `frontier-survivor-gluing-20260919/06-projection-rigidity-and-discriminant-budget.md`
  are cited by `research/unblock-round-20260920/torsion/workers-20260921/CI-04-infinity-structure/`
  and `research/autonomous-20260922/two-polar-source-sections/continuation-max.md`
  respectively — i.e. this is live algebraic input into the covering route
  (T1-T3) and reducible-unions work, but the index gives no pointer to it.

- **`path-e-high-genus-20260920/`** (renamed "Route E" 20 Sep;
  `README.md`, `01-logarithmic-lift-obstruction.md` .. `04-luna-review.md`,
  `e_exact.py`). Claim: conditional terminal chain for a logarithmic-lift
  obstruction in the high-genus package, Luna-reviewed at note 04, exact
  jet certificates in `e_exact.py`. Route-ledger has a dedicated entry
  ("E polarized ramification consumer", line 4636). Stopped: conditional
  terminal chain complete but parallel discovery obligations left open
  (route-ledger line 2a3daac4-era commit). **Relevance: MEDIUM** — its
  "theorem E" is the object independently re-reviewed by
  `research/unblock-round-20260920/torsion/workers-20260921/CI-04-infinity-structure/`
  (fresh PASS 21 Sep), i.e. it feeds the covering-route CI-04 contract, yet
  the package itself is invisible from PLAN.md/frontier-index.md.

## In repo, self-contained, no live-frontier pointer found (informational)

- **`frontier-*-20260919/20260920/` mechanism dirs** (24 subdirectories:
  `frontier-a0-dilation-torsion`, `frontier-adapter-volume`,
  `frontier-boundary-cancellation`, `frontier-cross-domain`,
  `frontier-e4-boundary-collision`, `frontier-e4-conductor-defect`,
  `frontier-essential-jets`, `frontier-hermite-absorption`,
  `frontier-m2-rees-falsifier`, `frontier-monodromy-global`,
  `frontier-native-fiber-trace`, `frontier-rns-{angular-critical,
  angular-period,aperiodic-control,center-flow,e-cokernel-sieve,
  generator-graph,saturated-seed}`, `frontier-semigroup-gap`,
  `frontier-survivor-gluing`, `frontier-toric-moment-blind`,
  `frontier-trace-lattice`, `frontier-tr-keller`,
  `frontier-weight-symbolic`). Per commit log these are mostly closed
  no-go/retirement results ("Retire center-preserving RNS flow descent",
  "Retire smooth-divisor trace obstruction", 20 Sep) reviewed inline in
  proof-graph.yaml under scattered `R30_*` ids
  (e.g. `research/r30-general-polar-rules/frontier-rns-e-cokernel-sieve-20260920/...`,
  `frontier-rns-center-flow-20260920/01-center-flow-no-go.md`).
  **Relevance: LOW-MEDIUM** — dead-end controls; worth a one-line pointer
  from `docs/route-ledger.md`'s "Retired or parked" list (currently
  generic, names no specific R30 mechanism) so nobody re-attempts e.g. the
  RNS center-flow or semigroup-gap mechanisms without checking here first.

- **Top-level supporting notes** (`superelliptic-dual-torsion-20260919*`,
  `native-mate-pencil-and-source-bridge-20260919.md`,
  `terminal-mate-resonance-20260919.md`,
  `quadratic-generic-exactness-solver-20260919.md`,
  `vanishing-coefficient-source-bridge-20260919.md`,
  `resonant-terminal-compiler-20260919.md`,
  `global-mate-decision-and-source-face-20260919.md`, and their
  `verification_*.json/.log` receipts). These are lemma-level inputs
  already absorbed into the R30 core-synthesis narrative above (each has a
  `docs/proof-graph.yaml` entry, mostly INDEPENDENT-PASS/IPWS/ECS).
  **Relevance: LOW** as standalone items; already covered by the "R30 core"
  row's relevance assessment — no separate index action needed beyond that.

## Not missing / no action

- `02-literature-prior-art-and-provenance.md`: already records the prior-art
  check (Lê-Weber 1994, Cassou-Noguès-Dimca 1999, Gwoździewicz-Płoski
  2001/2002, Joe 2010, Artal Bartolo-Cassou-Noguès-Maugendre 2003,
  Guccione et al. 2017) and route-ledger §1646 quotes it — this satisfies
  the "check against literature" requirement for the R30 programme itself;
  no further literature gap found for this slice.

## Recommendation for coordinator

Add one line to `docs/frontier-index.md`'s covering-route (T1-T3) block
pointing at `research/r30-general-polar-rules/` as the source of
`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` and the survivor-gluing /
missing-sheet-budget inputs actually cited by
`research/unblock-round-20260920/torsion/` and
`research/autonomous-20260922/two-polar-source-sections/`, and a
one-line "Route E / path-e-high-genus" pointer near the CI-04 contract.
