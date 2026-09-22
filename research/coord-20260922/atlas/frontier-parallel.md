# Atlas slice: frontier-parallel-20260920/ and frontier-parallel-20260921/

Scope per coordinator assignment. Method: git log, ls, README/status headers,
first ~25 lines of lead notes, grep of `docs/proof-graph.yaml` /
`docs/route-ledger.md`. No whole-file reads. Base `b2b8e751`.

## MISSING (relevant to the live frontier, not named in `docs/frontier-index.md`)

- **T123 (+ T123-crosslane-fable-20260921)** — `research/frontier-parallel-20260921/T123/`,
  `.../T123-crosslane-fable-20260921/`. 21 Sep 2026, active (last commit
  `bbce8de6`). Independent author lane for the **T1/T2/T3 covering
  obstruction** itself: Theorem S (intrinsic Seifert `S^3`-embedding
  criterion), lifted cover-invariant formulas, deck-symmetry/joint-boundary
  bounds (`|D_R|` divides `chi(X)`), actual-gluing rigidity, and a
  below-threshold coupling result for the single-cap family. All
  AUTHOR-PROOF, no independent review; `C_20260921_T123_GLUING_RESIDUAL` is
  explicitly `status: OPEN` in `proof-graph.yaml`. Stopped at: actual
  gluing matrices / source-to-decomposition construction still missing.
  Relevance: **HIGH** — this is necessary-condition machinery for exactly
  the live node "1 pi_1 covering ... torsion note 19 T1-T3 tests"; cross-
  linked from `torsion/38-rigidity-weight-theorem.md` (defect-dispersal
  partner) but not named in `frontier-index.md` or `PLAN.md`. Risk of
  re-deriving Theorem S or the deck-symmetry bound from scratch.

- **TEMPLATE-REPAIR** — `research/frontier-parallel-20260921/TEMPLATE-REPAIR/`.
  21 Sep 2026 (Astra Pro), one round, last commit `7e318865`. Constructs a
  canonical conductor-jet space for coprime-degree irreducible polynomial
  curves and proves `2*delta_bad <= s-2 => pi_1(A^2\Gamma)=Z` (AUTHOR;
  `C_20260921_CONDUCTOR_DELTA_SOURCE_FLOOR` is
  `INDEPENDENT-PASS-WITH-SCOPE`, `C_20260921_FINITE_JET_UNIVERSAL_CYCLICITY`
  is AUTHOR/pending). Stopped at: noncoprime/special-infinity and
  reducible-nongraph divisors excluded from scope. Relevance: **HIGH** —
  this is precisely the "algebraic input on polynomial curves" PLAN queue
  item ("restriction on the topology of unions of polynomial curves that
  Vitushkin-type configurations violate"). Handed off via
  `research/unblock-round-20260920/torsion/TEMPLATE-REPAIR-HANDOFF-20260921.md`
  (so reachable from the torsion base programme) but not named in
  `frontier-index.md` itself.

- **UNIFORM/{parity-spectral,support-recovery,conductor-infinity,
  local-ramification}** — `research/frontier-parallel-20260921/UNIFORM/`.
  21 Sep 2026, several independent sessions, last commit `ce121288`.
  Graph/spectral classification (bipartite spectral-radius-2 graphs are
  type `A_2k/E6/E8`: `C_20260921_PARITY_SPECTRAL_TEMPLATE_REDUCTION`,
  IPWS), integral vanishing-cycle basis (IPWS), split-handle C4 cocycle and
  marked-recovery-tree support theorems (AUTHOR, `C_20260921_SPLIT_HANDLE_UNIFORM_C4_COCYCLE`
  pending review), plus small-ramification local templates and a
  prime-projection-rank note explicitly feeding "T123/source-forcing/01's
  defect allocation" and "C/126 branch separation". Stopped at:
  disconnected/nongraph and heavy-profile cases open; several packets
  awaiting review. Relevance: **HIGH** — this is graph-dual / reducible-
  union combinatorics for the same covering-route residual
  ("graph duals (B_(r+1)), non-ordinary members... REDUCIBLE UNIONS") that
  `frontier-index.md` marks OPEN under the torsion base programme, but
  none of these four subdirectories is named there.

## Present, lower current relevance (documented at length in route-ledger, not flagged missing)

- **A0 / B0 / C0 / D0 / E-GENERIC / E-SPECIAL / external-candidates** —
  `research/frontier-parallel-20260920/{A0,B0,C0,D0,E-GENERIC,E-SPECIAL,external-candidates}/`.
  20 Sep 2026, ~10-20 notes each, heavily reviewed (many `R30_*` nodes,
  several `INDEPENDENT-PASS-WITH-SCOPE`). This is the case-exhaustion
  toolkit for the **old three-track architecture** in `route-ledger.md`
  ("Track A native-trace / red parent A0", "Track B RNS / red parent B0",
  "Track C one-source gluing / red parent C0"; D0/E are consumers).
  `research/idea-synthesis-20260922/README.md` already says "A0, C0, D0
  and E are tools and consumers, not independent evidence"; PLAN's current
  **F section** (22 Sep) cites an entirely different, newer path family
  (`research/autonomous-20260922/rational-deformation/...`,
  `danielewski-*`) and never points back to these directories. Stopped at:
  Track A/B/C red parents remain open per route-ledger; E-SPECIAL's
  descent chain looks internally complete (`ca84cd0a`) but unintegrated.
  `external-candidates` is explicitly triaged/retired (queue kills).
  Relevance: **LOW-MEDIUM now** (superseded by the newer F-section work),
  but not "missing" in the strict sense — `route-ledger.md` already
  discusses these tracks at length (search "Track A", "Track B", "red
  parent"). Not re-summarized further here to respect the size budget;
  flagging only that `frontier-index.md`'s compact tree omits them
  entirely, so an agent reading only the index could duplicate this
  toolkit under a new name.

## Notes

- No file in either slice directory is mentioned by path in
  `docs/frontier-index.md`.
- `docs/proof-graph.yaml` and `docs/route-ledger.md` both already carry
  substantial detail on every item above; the gap is specifically the
  compact frontier-index, which is what new agents are told to read first.
