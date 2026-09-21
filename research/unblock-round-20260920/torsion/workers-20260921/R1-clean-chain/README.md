# R1-clean-chain worker packet (Fable/Claude, 21 September 2026)

AUTHOR-level packet on the R1 same-tube generation lane, attacking W1's
residual bridge CLEAN-CHAIN for the NO-FOLD class. No authoritative file
is edited; nothing outside this directory was written. Commits: none
(handed to the coordinator).

Provenance. Live HEAD at start `12444d69346a8a12d6fef9303cebfd412ac47248`;
at handoff `a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784` (one intervening
commit, INFINITY-CORE, unrelated to R1). Predecessor W1 =
`../R1-nofold/` (uncommitted in the shared checkout at start; last
commit touching it `dac70c7a`); git blob ids and sha256 prefixes of every
W1 file consumed are in `deps_blobs.txt` (W1 `02-result.md` blob
`41b3549d`, `A1hw2p2_data.g` blob `81b1c688`). Tools: Sage 10.9
(sirocco, libbraiding), GAP 4.16.1, Python 3 / SymPy 1.14.

Files.
* `01-target-and-bridge.md` -- EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  falsification log.
* `02-result.md` -- (1) exact dirty-basis control, (2) orbit statistics,
  (3) intersection-invariance lemmas, n = 3 `SL(2,Z)`/Farey model and
  abstract enumeration, (4) transport theorem on the generic no-fold
  stratum `U_{n,s}` with proofs, (5) ten certified clean types,
  (6) straight-arm evidence, (7) SCOPE / CONSUMER / MUTATION CONTROLS /
  RESIDUAL / NON-CLAIMS.
* `freegrp.py` -- free-group words, Artin action (Sage convention),
  Stallings folding (index, rank, membership, conjugator to a meridian).
* `chain.py` -- local free factors, Hurwitz moves with factor transport,
  chain configuration and its index in `F_n`.
* `orbit.py` -- bounded BFS over Hurwitz orbits with the chain test.
* `psl3.py`, `abstract3.py` -- n = 3 reduction to `SL(2,Z)` slopes,
  Hurwitz moves on slope tuples, abstract factorization enumeration.
* `bm_words.sage` -- Sage braid monodromy -> `NAME_words.py` (braid words,
  local pieces, `X_t`).  `straight_basis.sage` -- straight-arm geometric
  basis from a chosen base point via `braid_in_segment`.
* `gen_examples.py`, `check_generic.py` -- candidate generation and exact
  certificate of membership in `U_{n,s}` (conditions U1--U4).
* `hw2p2_G.g` -- GAP low-index check of the dirty basis in `G`;
  `fga_replay.g` -- independent FGA replay of the free-group indices.
* `run_more.sh`, `run_straight.sh` -- exact batch commands; `*.log` --
  outputs (gitignored); `receipt.txt` -- commands and decisive outputs;
  `*_words.py` -- frozen braid data (pure Python) per curve and basis;
  `deps_blobs.txt` -- provenance of consumed W1 files.

## Handoff

    LIVE SHA: 12444d69346a8a12d6fef9303cebfd412ac47248 at start; a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784 at handoff
    TARGET: CLEAN-CHAIN for every no-fold C (one geometric basis whose chain-based standard bad disks generate F_n), W1's residual for (EXISTS-BAD)
    STATUS: partially closed -- transport theorem + ten certified types; strictly smaller bridge isolated (ONE-PER-TYPE / STRAIGHT-ARM); target not universally proved, not refuted
    NEW RESULT: (a) exact: W1's twice-moved A1 basis is genuinely dirty (infinite index in F_4, every base sheet) but in no proper subgroup of G of index <= 8; (b) exact lemmas: intersection of two bad disks is invariant under Hurwitz moves between them and under a third factor passing both; (c) n = 3 Farey model (clean <=> |det| = 1, verified 47/47), no abstract adversary of algebraic type at the enumerated bounds; (d) THEOREM T: CLEAN-CHAIN is constant on the connected generic no-fold stratum U_{n,s} (explicit open conditions U1--U4); (e) certified clean members => CLEAN-CHAIN, (EXISTS-BAD) and the C/284--285 exclusion for ALL generic no-fold curves of types (3,4),(3,5),(3,7),(4,5),(4,7),(4,9),(5,6),(5,7),(5,8),(6,7)
    FIRST OPEN IMPLICATION: ONE-PER-TYPE -- for each remaining coprime (n,s), s>n>=2, one member of U_{n,s} with a clean basis (uniform candidate STRAIGHT-ARM: straight-arm bases are clean, 15/15 evidence); plus one clean member per connected component of each non-generic equisingular-equicritical no-fold stratum
    DOWNSTREAM CONSUMER: W1 5.2--5.3 (tube realization, author) -> (EXISTS-BAD) -> C/284 Thm 4.1 + C/285 -> C/201--202, C/31, C/126: no complete nonproper Keller divisor with mu > 1 in the closed strata
    EXACT CONTROLS: dirty basis hw2p2 (basis hypothesis); W1 5.4 far-basing failure (A3); F4 fails U4 (critical-value collision, Theorem T inapplicable); two-cusp crossing factorization dirty in its whole orbit but never algebraic (SL(2,Z) trace); G_fold and a (3,6) pair fail the certificate; GAP index <= 8 (G-level not refuted)
    RESIDUAL CLASS: generic no-fold curves of coprime type (n,s) outside the ten closed types; all non-generic no-fold members (several singular points per fibre, bad points of type (m,b) != (2,3)); the fold class (outside R1 no-fold)
    FILES: research/unblock-round-20260920/torsion/workers-20260921/R1-clean-chain/{01-target-and-bridge.md, 02-result.md, README.md, receipt.txt, deps_blobs.txt, freegrp.py, chain.py, orbit.py, psl3.py, abstract3.py, bm_words.sage, straight_basis.sage, gen_examples.py, check_generic.py, hw2p2_G.g, fga_replay.g, run_more.sh, run_straight.sh, *_words.py, *.log}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of (1) Theorem T (Lemmas A, B; the transport proof, in particular constancy of the standard bad disks and of the chain configuration along a path in U_{n,s}, and the openness of U4), (2) the certificate check_generic.py against the definition of U_{n,s}, (3) independent replay of chain.py/freegrp.py on A1_words.py (Sage basis clean, hw2p2 dirty) and on one N* curve, (4) the SL(2,Z) lifting claim in 3.2; then coordinator decision whether ONE-PER-TYPE or STRAIGHT-ARM becomes the next R1 assignment
