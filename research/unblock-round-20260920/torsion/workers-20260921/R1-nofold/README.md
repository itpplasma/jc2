# R1-nofold worker packet (Fable/Claude, 21 September 2026)

AUTHOR-level evidence packet for the R1 same-tube joint-generation lane,
restricted to the NO-FOLD class (every root of `p'` is a unibranch singular
point of `C`). No authoritative file is edited. Commits: none (handed to
the coordinator).

Provenance. Live HEAD at start: `98a8b9aee4ba111ef9db91611924581aa077020b`
(shared checkout, uncommitted files of other workers present and not
touched). SHA-256 of every dependency read: `deps_sha256.txt`
(C/284 `0b8fd3a7...` and C/285 `8b660150...` agree with the hashes
frozen in C/295 and C/deepest-rotational). Tools: Sage 10.9 with sirocco
(braid monodromy), GAP 4.16.1, Python 3 / SymPy 1.14.

Files.
* `01-target-and-bridge.md` -- EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  falsification log.
* `02-result.md` -- exact model, hypertree re-rooting lemma, fibre-level
  counter-lemma, reduction theorem, closed examples, SCOPE / CONSUMER /
  MUTATION CONTROLS / RESIDUAL / NON-CLAIMS, handoff.
* `profile.py` -- SymPy singularity profile of `t -> (p,q)` (no-fold test,
  ordinary cusps, node residual, birationality).
* `nofold_bm.sage` -- Sage braid monodromy of the `x`-projection, local
  factors `X_t`, clusters, canonical conjugators, monodromy cocycle;
  writes `NAME_data.g`.  `hurwitz_data.sage` -- same after Hurwitz moves.
* `nofold_test.g` -- GAP: `NoFoldTest(file, maxindex, j0list)`; for every
  low-index transitive action computes `rho(Gamma)`, the achievable tube
  images per bad point and the transitive simultaneous choices.
* `nofold_words.g` -- GAP: `NoFoldProve` (explicit tube-path words and
  coset-enumeration proof of `H = G`), `StdGen` (far-based standard
  factors), `ChainFibre` (chain-based standard factors, free-group and
  `G` index).
* `fibre_level.sage` -- free-group test of transported disk groups over
  short monodromy words (stopped after the first curve; see log).
* `run_batch.sh`, `run_batch2.sh`, `run_gap.sh`, `run_prove.sh`,
  `run_receipts.sh` -- exact commands; `*.log` -- their outputs;
  `receipt.txt` -- index of commands, outputs and limits.
* `*_data.g` -- frozen braid-monodromy data (GAP input) per curve.
