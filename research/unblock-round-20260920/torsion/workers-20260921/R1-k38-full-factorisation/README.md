# R1-k38-full-factorisation

Worker packet (Fable/Claude, Opus, 2026-09-21): closes the failed bridge of
R1-no-fixed-sheet Instance (II) (the rigid `(3,8)` `A_2 + A_8` member) at
the level certified by the fresh tube-model review: full braid
factorisation, full ZvK relator set (computed with an independent Artin
implementation), exact normal-closure certificates for the frozen
pieces presentation, tube-whiskered words `c v^{-1} X_t v c^{-1}` with
`j0 = 3` in both bad clusters, index 1 (Stallings + GAP), `y`-projection
fingerprint cross-check, c295 positive control, mutation and fold controls.

## Provenance

HEAD at start: `7c0e54c004d9383bfd48d86de298002da2fb5faa` (shared checkout,
`main`). No git commands were run by this worker. Consumed dependencies
(git blob ids, full list with sha256 of every packet file in `receipt.txt`):

    ac1f4a9a  R1-no-fixed-sheet/02-result.md         dc2d85ff  R1-no-fixed-sheet/K38n_data.g
    acd82cf0  R1-no-fixed-sheet/review-luna-51b82ecf/review.md
    41b3549d  R1-nofold/02-result.md                 e6a0c2b8  R1-nofold/review-fable-tube-model-20260921.md
    e352bebd  R1-nofold/check_review_tube_model_fable.py   cfaf7c5c  R1-nofold/c295_data.g
    5b6ef6cf  C/284-heavy-r1-tube-frame-repair.md    3a7fc90f  C/285-luna-review-heavy-r1-tube-frame-repair.md

Tools: SageMath 10.9 with sirocco, GAP 4.16dev, Python 3.14.7. Scratch:
`/mnt/storage/claude-scratch/jc2/k38full/` (first interactive run,
17:27--17:39); the packet's `logs/` come from the replay `./run_all.sh`
(19:42--19:45) with identical decisive outputs.

## Files

* `01-target-and-bridge.md` -- EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  contract, falsification phase.
* `02-result.md` -- result (Theorem 2.1 with certificates, words, index,
  cross-checks, controls, SCOPE/CONSUMER/MUTATION CONTROLS/RESIDUAL/NON-CLAIMS).
* `bm_sirocco.sage` -- braid monodromy + `conjugate_positive_form`, exact
  `beta = gamma alpha gamma^{-1}` check; writes `data/NAME_bm.json`.
* `artin.py` -- free-group words, right Artin action (Sage convention),
  Stallings folding (index in `F_n`). Pure Python, independent of Sage/GAP.
* `make_data.py` -- full relator set, `braid_perm`, `braid_conj`, pieces
  `X, S, v`, pieces relators, normal-closure certificates (both
  directions, verified by free reduction); writes `data/NAME_data.g`
  (c295_data.g format), `data/NAME_pieces_data.g`, `data/NAME_cert.json`;
  compares with frozen files.
* `fold_controls.py` -- fibre-level certificates and mutations; writes
  `data/K38n_words.json` (the frozen words).
* `gap_checks.g` -- reviewer's `CoreChecks`/`Check52`/`MakeCocycle`
  (copied verbatim from `check_review_tube_model_fable.py`, blob
  `e352bebd`, test words parametrized) + new `DirectWords`,
  `LowIndexProfile`, `NormalClosureQuotients`, `BadOnlyChain`.
* `run_k38_direct.g`, `run_k38_core.g`, `run_c295_core.g`,
  `run_profiles.g`, `run_R295.g`, `run_k38_mut.g` -- GAP drivers (run
  from `data/`); `run_all.sh` -- full replay.
* `data/` -- K38n (x-projection), K38y (y-projection), c295, R295:
  `*_bm.json`, `*_data.g`, `*_pieces_data.g`, `*_cert.json`; `K38n_words.json`.
* `logs/` -- verbatim outputs of the replay; `receipt.txt` -- commands,
  environment, sha256/blob ids, all logs, unrun items.
* Present but NOT part of the pipeline (written by a parallel instance of
  this worker during the session; a run of `artin_vs_sage.py` was still in
  progress when this README was finalized): `run_k38_final.g` (unbounded
  GAP `Index()`/low-index 10; not run), `artin_vs_sage.py` (earlier
  `.sage` form timed out on the Sage side, EXIT 124, output lost),
  `disc_points.sage` (not run). They make no claim in this packet; any
  log they leave in `logs/` is not covered by `receipt.txt`.

## Handoff

    LIVE SHA: 7c0e54c004d9383bfd48d86de298002da2fb5faa (HEAD at start; no commits by this worker)
    TARGET: (3,8) A_2+A_8 member: identify the R1-no-fixed-sheet words with C/284 tube-whiskered local
            groups at the fresh tube-model review's scope (full factorisation, full relator set or same
            normal closure, j0 in every bad cluster) and re-certify index 1.
    STATUS: DONE at AUTHOR level (computation + Theorem 2.1 with exact replayable certificates); ready
            for independent review; no proof-status file touched.
    NEW RESULT: full ZvK presentation of the x-projection (12 relators, cocycles) via an independent Artin
            implementation; Theorem 2.1: the frozen 4-relator pieces presentation has the same normal
            closure (explicit free-group certificates both ways); frozen pieces X,S,v identical to the
            full factorisation; K_{A8}^{(3)} = <g2,g3>, K_{A2}^{(3)} = <g3,(g2g3g2)^{-1}g1(g2g3g2)> generate
            F_3 (Stallings) hence G (GAP index 1 at limit 4e6, < 1 s, both presentations); reviewer's
            CoreChecks pass (46 quotients <= 8); 5.2 chains index 1 for j0 = 1,2,3; y-projection (B_8)
            fingerprint [1,1,2,5,2,12,7] = x-projection = torsion/37.
    FIRST OPEN IMPLICATION: none for this member beyond the standing single-implementation status of
            Sage/sirocco braid monodromy; the exclusion composes through reviewed (1.1)(a) + C/284-285.
    DOWNSTREAM CONSUMER: C/284 Thm 4.1 / C/285 via R1-nofold (1.1) at review scope (a); replaces
            R1-no-fixed-sheet Instance (II)'s failed bridge; torsion/47 residual 1; PLAN sec. 3 R1 (3,8).
    EXACT CONTROLS: c295 regenerates frozen c295_data.g field for field + reviewer's checks + index 1;
            far-based factors / single local groups / wrong-frame (g1 g2) conjugation: proper subgroups
            certified by intransitive degree-4 and degree-6 actions; R295 fold curve: bad-only words of
            infinite index in F_5 (fibre control; G-level index 1 for Sage's basis, not a G-control).
    RESIDUAL CLASS: R1 programme unchanged: (4,7) vertical-tangent templates and higher r of torsion/47
            residual 1; two-bad-point heavy members remain per-curve GEN/ledger questions.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/R1-k38-full-factorisation/
            {01-target-and-bridge.md, 02-result.md, README.md, receipt.txt, run_all.sh, artin.py,
            bm_sirocco.sage, make_data.py, fold_controls.py, gap_checks.g, run_*.g, data/, logs/}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of (i) Theorem 2.1 and its certificate generator make_data.py
            (spec-to-code map), (ii) artin.py against the reviewer's GAP-reconstructed action (CoreChecks
            already agree), (iii) the trivial-base-loop instance of (1.1) for j0 = 3, and (iv) whether
            the exclusion of this member may now be recorded as reviewed-computational input to C/284-285.
