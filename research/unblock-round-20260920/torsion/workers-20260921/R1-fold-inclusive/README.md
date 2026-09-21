# R1-fold-inclusive: provenance and handoff

Fable/Claude frontier worker packet (H_A heavy R1 with folds), 21 September
2026. AUTHOR / evidence level; no authoritative status was edited; no Git
commands were run (COMMITS: none, handed to the coordinator).

## Provenance

* Live `refs/heads/main` at start: `3c5ca55043da2cf86a455c5240828168bab4528b`;
  at the final write: `37e23a38e83f21f4c302f2c9d589a3ea1e486f56` (the
  intervening commits touch PLAN, BP22, R1-no-fixed-sheet review; none
  changes a consumed input below).
* Consumed inputs (path, git blob at `3c5ca550`):
  C/284 `5b6ef6cfd829196cf6b0be27109cab67eb2967c1`; C/285
  `3a7fc90f2db6bde6ed054361d7d7de2bfe991e02`; C/295
  `3ba4fa73a42279f9e3b3f43ea5e2accc613d7151`; C/31
  `63a86c532c783ea0722164d5e3111b27cf0403f5`;
  `C/deepest-rotational-multicore-20260921.md`
  `9ae96a3fae430277cabaf04b3d753c407fda7997`; W1
  `../R1-nofold/02-result.md` `41b3549da9b69bae8f92e34908ca9e85547cbed8`; W2
  `../R1-clean-chain/02-result.md` `bcbb119abed58b70f4a4e16678a48406e4de4077`;
  `../R1-clean-chain/freegrp.py` `48fddf7712a1f167e0f1c00cb356e8b18680c929`
  (copied verbatim as `freegrp.py`); `../R1-clean-chain/straight_basis.sage`
  `553faaf7755e0f69ce2bf885f86d43dc3aa224a1` (adapted as
  `fold_straight.sage`: output directory option and comment only);
  `R1-TUBE/session-astra-two-critical/proof.md`
  `4843216b4d8be353279d7962e494a7364472c414`; cross-model review
  `final-assembly-20260921/cross-model-review-same-tube-chain-fable-20260921.md`
  `a22ee853f0ae1999a42459d451c37571696802d6`; SI members from
  `../SI-crossed-corridor/01-target-and-bridge.md` and
  `../SI-deepest-residual/receipt.txt` (line 103, `s = 7` polynomial).
* Scripts (SHA-256 prefix): `fold_profile.py b4ad0d76`, `fold_straight.sage
  6309f004`, `fold_chain.py ce892d67`, `fold_gap_test.g 4fdc7db5`,
  `fold_tube_words.py 4b7a728a`, `fold_tube_test.g f415b4e5`,
  `fold_hurwitz.py 36024a37`, `fold_action_test.g b1280fa4`,
  `wrong_frame_control.py 6cad5286`, `si_lam_profile_set.py 989db616`,
  `gen_fold_curves.py ed44880d`, `run_batch.sh c7deb01c`, `freegrp.py
  675c2b55`. Data: `*_words.py` (sirocco straight-arm factorizations, 24
  files), `gapdata/` (GAP presentations and chain/tube subgroups),
  `logs/` (every output), `receipt.txt` (every command).
* Environment: Sage 10.9 (sirocco), GAP 4.16.1, Python 3.14 / SymPy 1.14.0.

## Files

* `01-target-and-bridge.md`: EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  falsification log.
* `02-result.md`: Lemma F (fold groups are the base meridian group in the
  tube frame), Theorem 2 (fold-inclusive tube realization), instances,
  Theorem 3 (transport on fold strata; `s = 5` family), controls, SCOPE /
  CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS.

## Handoff

    LIVE SHA: 3c5ca55043da2cf86a455c5240828168bab4528b (start); 37e23a38e83f21f4c302f2c9d589a3ea1e486f56 (final)
    TARGET: fold-inclusive same-tube generation for complete irreducible A1-normalized divisors with unibranch
            bad points, ordinary nodes and smooth folds (01-target-and-bridge.md)
    STATUS: consumer side PROVED (Lemma F); producer side REDUCED exactly to W1's (EXISTS-BAD) -- fold groups
            add nothing in G -- and to the fibre-level FOLD-CLEAN-CHAIN (Theorem 2); infinite subclasses closed
            (Theorem 3 + certified members); fold-inclusive STRAIGHT-ARM REFUTED; AUTHOR level throughout
    NEW RESULT: (1) tube-whiskered fold group = <g_0>, fixes R pointwise, C/295 s.5 objection void; (2) Theorem 2:
            <K_t(tube): t bad> = im(H^ch_all) with fold passes; (3) Theorem 3: eight new coprime fold strata
            (n,s,k), k < s-1, closed (all G = Z; three further strata with k = s-1 are W2's in swapped
            coordinates); W2's s=5 special-infinity family has G = Z for all lam outside an explicit 25-element
            set S' (no equisingularity import); (4) exact G-level failure of a chain configuration on an actual
            curve (R295 dirty bases: S_4 image in the S_5 action); (5) straight-arm bases dirty for lam=3 from
            five base points; (6) two-critical A6 curve and all small-type fold curves tested have G = Z
    FIRST OPEN IMPLICATION: FOLD-CLEAN-CHAIN (or G-level index 1, or G = Z) for ONE member per generic fold
            stratum U^f_{n,s,k} not in the closed list, and per connected component of each non-generic stratum;
            plus the literal braid/path certificate that W1 (1.1) words (with fold passes) are C/284 tube groups
    DOWNSTREAM CONSUMER: C/284 Theorem 4.1 + C/285 (with C/201-202, C/31, C/126) via (EXISTS-BAD); reviewed
            abelian-complement node for G = Z members; no coprimality needed (C/284 s.2, C/285 s.3 quoted)
    EXACT CONTROLS: wrong-frame S_3 (wrong_frame_control.py); node-vs-fold union-bound contrast; bad-only chains
            never generate; dirty Hurwitz bases incl. two G-level dirty (R295 hw1m_1m, hw3p_3p); SIlam3 straight
            bases dirty x5 while SIlam1 clean; (F1)/(F2)/(T1)/(T2) identities verified
    RESIDUAL CLASS: generic fold strata (n,s,k) outside {(3,4,1),(3,5,1),(3,7,1),(4,5,1),(4,5,2),(4,7,2),(5,6,2),
            (5,6,3),(5,3,2),(5,4,3),(6,5,4)}, non-generic fold strata, special-infinity fold members outside the
            s=5 family minus S' and the single (4,14) A_4 member
    FILES: research/unblock-round-20260920/torsion/workers-20260921/R1-fold-inclusive/ (all listed above)
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of Lemma F (annulus argument, C/284 tube definition), Theorem 2 step (a)
            (vertical tube over a compact set of C^o as a C/284 tube; the same adapter flagged for
            R1-no-fixed-sheet's (3,8) closure), Theorem 3 (iii) (constancy of the ZvK presentation along the
            transported basis) and the s=5 family exceptional set S'; replay one nonabelian instance (R295) and
            one dirty basis (hw3p_3p) from the frozen words files
