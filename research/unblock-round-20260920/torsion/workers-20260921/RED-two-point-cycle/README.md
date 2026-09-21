# RED-two-point-cycle: worker packet (Fable/Claude, 21 September 2026)

Lane: reducible overlap/cycle/multibranch generation. Scratch evidence;
no authoritative file edited. COMMITS: none (handed to coordinator).

## Provenance

* Live main at start `98a8b9aee4ba111ef9db91611924581aa077020b`; refreshed
  `71ed7a0a2fc2e4b738b86a176fdb7da29e6af01a` (HEAD during the work; only
  files outside this directory changed upstream).
* Frozen dependencies (git blob ids at that HEAD):
  `C/forest-local-core-source-euler-20260921.md` 28381e28,
  `C/300` 5fe30b6d, `C/31` 63a86c53, `C/284` 5b6ef6cf, `C/287` 0cdd83cc,
  `C/126` ee7313cd, `C/273` e32ce42f,
  `final-assembly-20260921/05-keller-to-divisor-interface.md` 67a138f1,
  `final-assembly-20260921/cross-model-review-union-budget-chain-fable-20260921.md` 57464b2d.
  Verdict-level reads of C/274--276, C/291--292, C/299, C/305 +
  asynchronous packet, C/186--187 (summaries only; not consumed as premises
  beyond the statements quoted in `01`/`02`).
* Environment: Linux 7.2.6-arch2-1, Python 3.14 (sympy 1.14.0 unused), GAP
  4.16.1. Artifact SHA-256 in `receipt.txt` section 7 and below.

## Files

| file | role |
| --- | --- |
| `01-target-and-bridge.md` | EXACT TARGET, FIRST UNSUPPORTED BRIDGE, plan |
| `02-result.md` | Lemma 1, exact identity, refutation, SCOPE/CONSUMER/CONTROLS/RESIDUAL/NON-CLAIMS |
| `check_two_point_cycle.py` | permutation controls (a),(c): H1--H7 checker, C/300 S5 replay, exhaustive `mu<=5` |
| `zvk_two_cubics.py` | curve/strand tracking, bump-isotopy word extraction (calibration only) |
| `test_basic.py` | bump-method relation words -> `relations.json` |
| `hurwitz.py` | exact Hurwitz/braid transport, swap rule, calibration, `tube_class` |
| `hurwitz_loops.py` | 16 relators + 15 loop words -> `words.json` |
| `make_gap.py`, `gap_lowindex.g` | presentation of `G`, `LowIndexSubgroupsFpGroup(G, 9)` -> `reps.txt` |
| `analyse_reps.py` | missing sets, (L)/separation, cycle excess, ledger -> `analysis.json` |
| `receipt.txt` | actual commands and outputs of the final replay |

Artifact hashes (sha256, final replay): `check_two_point_cycle.py`
fe73fe82, `zvk_two_cubics.py` 2a841d5f, `test_basic.py` 12efb570,
`hurwitz.py` cb6132a6, `hurwitz_loops.py` 720e6ab4, `make_gap.py`
011eabdd, `analyse_reps.py` c908ed21, `relations.json` 72a492e0,
`words.json` 51f6ef8f, `reps.txt` 961a119a, `gap_lowindex.g` 2cabe326,
`analysis.json` 81d63e25.

## Method notes for the reviewer

1. Control curves `C_1: y^2 = x^3`, `C_2: y^2 = (x+3)(x-3/2)^2`. Bezout
   check: `x^3 - (x+3)(x-3/2)^2 = (3a^2/4)x + a^3/4` with `a = -3`, one
   `x`-value `x = 1`, two transverse points `(1, +-1)`, `I_infinity = 7`.
   Both curves are `(t^2, t^3)`-type up to affine equivalence (Chau type
   `(2,3)`, `m_i = 1`), consistent with `05-...` Lemma 3.
2. Fibre `x_0 = 0.9`, strands `s1 = x^{3/2}`, `s2 = -(x-3/2)sqrt(x+3)`,
   `s3 = -s1`, `s4 = -s2`; basepoint `R = 40i`; generators `g_j` = ccw loop
   around strand `j` from `R` (cuts straight down). Words are lists of
   signed indices, read left to right = path composition; permutations act
   on the right, sets transport as `S^{rho(word)}`.
3. Bump-isotopy word extraction is used ONLY to calibrate the Hurwitz swap
   rule: it reproduces all words of the `x=1`, `x=0`, `x=-3` loops (12/12)
   and 2/4 of `x=1.5`; the two mismatches (`g3`, `g4`) are a silent failure
   of the chord approximation on an exponentially stretched path: the bump
   word `g4 -> g4` is not a full-twist automorphism, whereas the Hurwitz
   word gives `[g4, g1 g2 g1^{-1}] = 1`, the same relation as the `g2`
   word. All 16 relators and every loop word in `words.json` come from the
   exact Hurwitz transport (derived rule: the strand passing below is
   conjugated by the strand passing above; simultaneous disjoint swaps
   from the `y -> -y` symmetry are processed together; a tilted generic
   cut direction removes projection ties on negative real `x`).
4. Loop dictionary (all literal paths, tube offset `0.1 * mindist * i`):
   `w1`/`w1p` = `C_1` tube `y_1 -> y_2` along `t = e^{+-i theta}`
   (`x = 0.9 e^{+-2i theta}`); `w2`/`w2p` = `C_2` tube along
   `u = 1.975 e^{i(pi -+ theta)}` (`x = -3 + 3.9 e^{i phi}`, cw/ccw);
   `l1_cusp` (twice around `x = 0`), `l1_y1`, `l1_y2` (tube loops around
   the punctures of `C_1^o`); `l2_y1`, `l2_y2`, `l2_nodeA`, `l2_nodeB`
   (punctures of `C_2^o`); `cusp_a/b` (local group at the cusp, whiskered
   through the `C_1` tube to `x = 0.2`); `node_a/b` (local group at the
   `C_2` node, whiskered through the `C_2` tube to `u = -2.1`);
   `thetaA` = whisker to branch A, tube path A -> B through `y_1, y_2`,
   local hop B -> A, retrace (transports the branch-B missing set).
   Sanity: `l1_y1 = g2`, `cusp_a = g1`, `cusp_b = g3`, `node_a = g2`,
   `node_b = l2_nodeA = g3^{-1} g4 g3`, `l1_cusp * g1 = (g3 g1)^3`.
5. Tube-point framing (winding about its own strand) changes every
   connector by a right factor `g_k^m` with `g_k` in the local group at
   its endpoint; every set and count computed is invariant under this.
6. Missing sets: `E_i` = union of the orbits of the `C_i` tube-group image
   meeting `supp rho(g_i)` (ramified sheets are missing; the retained set is
   preserved by every tube path), optionally enlarged by whole tube-group
   orbits (order-one missing primes); all choices enumerated.

## Handoff

    LIVE SHA: 71ed7a0a2fc2e4b738b86a176fdb7da29e6af01a
    TARGET: (CYC) two-point cycle holonomy preserves R_2 (equivalently the
      C/300 bound 1 + r without the forest hypothesis), 01-target-and-bridge.md
    STATUS: REFUTED as a universal statement; replaced by an exact identity.
    NEW RESULT: Lemma 1 (ordinary mutual nodes: Delta_y = 0 from (L)+C/31) and
      |A_{y1} n A'_{y2}| = 1 + r - eps_i, eps_i = |A_{y1} n E'_j| in the
      C_i-tube frame, 0 <= eps_i <= min(1+r, e_j); C/287 (3)'s repeated cost
      e_j is the sharp worst case. Countercontrols: (a) permutation data with
      all reviewed local hypotheses + ledger and eps > r (C/300's S5 datum,
      both frames fail; mu=5 e=(1,2) r=1 eps=2); (b) actual pi_1(A2\D) of
      y^2=x^3 u y^2=(x+3)(x-3/2)^2 has degree-9 transitive actions (#14, #15)
      with every local hypothesis, Delta=0 at the nodes, eps_1 = 1 for all
      arc choices (C_1 frame empty, C_2 frame keeps {1}); ledger 11 != 8.
    FIRST OPEN IMPLICATION: X = "for an actual Keller source, eps_i <= r"
      (immersed D: eps_i = 0), i.e. no source point over y_1 continues along
      C_i into Z_j over y_2; must use chi(X) = 1 / the actual source, since
      topological covers satisfying all local hypotheses violate it.
    DOWNSTREAM CONSUMER: C/287--288 (3) and C/300 (F) with the closing edge
      charged eps instead of e_j; then P3 joint generation -> C/273--274.
    EXACT CONTROLS: check_two_point_cycle.py (a1,a2,c; M-type mutations
      H1--H7), analyse_reps.py on reps.txt (#14, #15), receipt.txt.
    RESIDUAL CLASS: two-point (and one-cycle) incidence with
      min_i eps_i > sum_{S\T} Delta_z; for immersed D: eps_1, eps_2 > 0.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/RED-two-point-cycle/
      {01-target-and-bridge.md, 02-result.md, README.md, receipt.txt,
       check_two_point_cycle.py, zvk_two_cubics.py, test_basic.py, hurwitz.py,
       hurwitz_loops.py, make_gap.py, gap_lowindex.g, analyse_reps.py,
       relations.json, words.json, reps.txt, analysis.json, hurwitz_convention.json}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of (i) Lemma 1 and the identity in
      02-result.md section 2 (short, set-theoretic), (ii) the Hurwitz swap
      rule and loop dictionary (hurwitz.py, hurwitz_loops.py) by
      reconstruction from the frozen words, (iii) the local-hypothesis
      encoding H1--H7 against C/31/C/126/C/284. Proposed status for the
      coordinator: C/300 section 5 remark upgraded from permutation control
      to actual-complement-group control; PLAN prompt 4 residual for cycles
      restated as eps_i <= r.
