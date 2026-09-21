# R1-straight-arm worker packet (Fable/Claude, 21 September 2026)

AUTHOR-level packet on the R1 no-fold lane attacking W2's uniform
candidate STRAIGHT-ARM. Result: the universal statement and its
far-chamber weakening are REFUTED by exact countercontrols; an exact chamber/wall theorem makes the
per-curve question finite; complete chamber enumerations locate the
dirty bases; further generic types are closed through W2's Theorem T.
No authoritative file is edited; nothing outside this directory was
written. Commits: none (handed to the coordinator).

Provenance. Live HEAD at start `3c5ca55043da2cf86a455c5240828168bab4528b`
(shared checkout, other workers' uncommitted files present, untouched).
Predecessors: W1 = `../R1-nofold/`, W2 = `../R1-clean-chain/` (both
committed at start); git blob ids and sha256 prefixes of every consumed
file are in `deps_blobs.txt` (W2 `02-result.md` blob `bcbb119a`,
`chain.py` `ddae5529`, `freegrp.py` `48fddf77`, `straight_basis.sage`
`553faaf7`, `check_generic.py` `c82872a5`; W1 `02-result.md` `41b3549d`).
Tools: Sage 10.9 (sirocco, libbraiding), Python 3 / SymPy 1.14. Scratch:
`/mnt/storage/claude-scratch/jc2/R1-straight-arm/` (unused in the end;
everything is in this directory).

Files.
* `01-target-and-bridge.md` -- EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  falsification log F1--F5.
* `02-result.md` -- (2) exact countercontrols, (3) Theorem C with proof
  and exact validation, (4) complete chamber enumerations and the `N37`
  trace, (5) new closed types, (6) FAR-ARM refuted, the surviving
  existential/cusp-local candidates, (7) failed mechanisms (exact controls), (8) SCOPE /
  CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS.
* `sa_basis.sage` -- straight-arm basis from a Gaussian-rational base
  value (extends W2's `straight_basis.sage`: complex coefficients,
  general-position margin, critical values in argument order) ->
  `data/<tag>_words.py` (JSON).
* `sa_chain.py` -- chain test (imports W2's `chain.py`, `freegrp.py`).
* `crit_values.sage`, `pick_x0.py` -- critical values with cusp/node
  labels; base-value picker (far, in, nearc, nearn, colA, colB).
* `gen_curves.py` -- certified generic no-fold curves of a given type
  (W2's (U1)--(U4) as a function); `curves.txt` -- the 23 curves of F1.
* `make_nongeneric.py` -- the non-generic controls `C25`, `H5` (+ `F4`,
  `H3` certificates).
* `chambers.py` -- complete chamber enumeration and transport of one
  sirocco basis to every chamber by Theorem C (`--trace`: n = 3 slopes
  along the path to a dirty chamber; `--wall`: move list of one wall).
* `validate_transport.sage` -- exact check of Theorem C against sirocco
  transport braids. `fga_replay.py` -- independent GAP/FGA replay of
  the chain verdicts. `wall_move.py`, `wall_invariance.py`,
  `wall_compare.py`, `slopes3.py` -- wall diagnostics, n = 3 slopes.
* `run_batch_a.sh`, `run_batch_bc.sh`, `run_batch_d.sh`, `run_lean.sh`,
  `run_lean2.sh` -- exact batch commands; `logs/*.log` -- outputs;
  `receipt.txt` -- commands and decisive outputs; `data/` -- frozen
  braid data and critical values.

## Handoff

    LIVE SHA: 3c5ca55043da2cf86a455c5240828168bab4528b at start; cd79f7c60ebd804dc160dc4812b1b30c9066d01d at handoff (intervening commits by other lanes, none touching R1-nofold/R1-clean-chain)
    TARGET: STRAIGHT-ARM -- every straight-arm geometric basis (all base values in general position) of every generic no-fold curve of every coprime type is clean (chain-based cusp disks generate F_n); W2's uniform candidate for ONE-PER-TYPE
    STATUS: REFUTED by exact countercontrols (four types), and its far-chamber weakening FAR-ARM refuted as well; exact structure theorem (chambers/walls) proved at author level and validated; nine further types closed; no universal straight-arm producer survives, the residual is W2's ONE-PER-TYPE with existential/cusp-local candidates as evidence
    NEW RESULT: (a) exact: dirty straight-arm bases of certified generic members -- N37 (3,7) from x0 = -2031/500 +- i/50 (SL(2,Z) det -3), N49 (4,9) from -1001/500 - 31i/1000, N411s2 (4,11) from 869677/1000 +- i/500 AND from the far point 2000 + 5i (unbounded chamber), N413s8 (4,13) from -3059/1000 + i/500; all replayed by GAP FGA (rank n, index infinity); (b) THEOREM C: straight-arm bases are constant (up to transport conjugation) on the chambers of the wall-ray arrangement R_{a,b} = {c_a + l(c_a - c_b)}, and a wall crossing is the block reversal in which each farther factor is conjugated by the nearer ones (validated exactly against sirocco at 8 walls, blocks up to 5 collinear values); (c) complete chamber enumerations of ten curves (2698 chambers, 46 dirty): dirty chambers are rare, and in these curves bounded and node-adjacent; all cusp-adjacent chambers clean (T34 2/2, N37 10/10, A1 13/13, A2 14/14, A3 13/13, c295 12/12, N38s1 8/8, N49 32/32, N57 44/44, ...); (d) new generic types closed at author level via W2 Theorem T: (3,8), (3,10), (4,11), (4,13), (5,9), (5,11), (6,11), (7,8), (7,10) [(8,9): run unfinished, not closed]; (e) exact controls: naive Dehn-twist count and Farey sign identity fail at explicit walls; geometric vs reverse wall move (clean vs dirty); fold control fails coverage; non-generic curves clean
    FIRST OPEN IMPLICATION: W2's ONE-PER-TYPE for the coprime types outside the closed list (now W2's ten + nine); the surviving uniform candidates are EXISTS-CHAMBER (every generic no-fold curve has a clean straight-arm chamber; 31/31 curves) and CUSP-ARM (chambers adjacent to a cusp value are clean; all enumerated cusp-adjacent chambers and all nearc samples), both evidence only, no mechanism; any proof must be global (wall-crossing signs are not locally coupled, and far chambers can be dirty)
    DOWNSTREAM CONSUMER: one clean basis of one member -> W2 Theorem T (CLEAN-CHAIN on U_{n,s}) -> W1 5.2--5.3 (EXISTS-BAD) -> C/284 Thm 4.1 + C/285 -> C/201--202, C/31, C/126: no member of a closed U_{n,s} is the complete nonproper Keller divisor with mu > 1
    EXACT CONTROLS: dirty straight-arm bases in four types incl. a far chamber (base-value hypothesis load-bearing; "far" not sufficient); hw2p2 is not straight-arm (all 45 A1 chambers clean); geometric vs reverse wall move (N49 nearc: clean vs dirty); G_fold: true bad disks do not cover the sheets; F4/H3/H5/C25 non-generic yet clean; wrong wall direction gives no sirocco conjugation relation; T34 over/under flip (twist-count formula fails for arcs ending inside the node circle); N37 trace: Farey det -1 -> -3 at a node--cusp wall
    RESIDUAL CLASS: generic no-fold curves of coprime types outside the closed list (W2's ten + this packet's nine); all non-generic no-fold members; the fold class
    FILES: research/unblock-round-20260920/torsion/workers-20260921/R1-straight-arm/{01-target-and-bridge.md, 02-result.md, README.md, receipt.txt, deps_blobs.txt, sa_basis.sage, sa_chain.py, crit_values.sage, pick_x0.py, gen_curves.py, curves.txt, make_nongeneric.py, chambers.py, validate_transport.sage, fga_replay.py, fga_replay.g, wall_move.py, wall_invariance.py, wall_compare.py, slopes3.py, run_batch_a.sh, run_batch_bc.sh, run_batch_d.sh, run_lean.sh, run_lean2.sh, logs/*.log, data/*.py, data/*.json}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of (1) the countercontrols by independent replay (sa_basis.sage at the five base values; independent folding of data/N37_dirtyA_words.py, data/N411s2_wedgefar_words.py and the n = 3 det), (2) Theorem C's proof (isotopy extension, product preservation forcing the move direction, perturbation argument for blocks) and its implementation in chambers.py against logs/validate_walls.log, (3) the certificates and clean verdicts behind the newly closed types before any promotion via W2 Theorem T (itself still author level), (4) coordinator decision: retire STRAIGHT-ARM/FAR-ARM as stated, keep ONE-PER-TYPE with straight-arm bases from cusp-adjacent or far base values as the member-producing tool, and decide whether CUSP-ARM deserves a worker
