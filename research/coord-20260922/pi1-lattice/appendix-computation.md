# Appendix: computations for proof.md Section 4

## Tests and results

Inputs `covers.txt` (`gen_covers.g`: all 118 B_4-actions of index <= 13 with
a fixed sheet of s1, as note 19; the reduced Burau action over GF(7),
t = Z(7)^2, degree 342). Tests per cover, all free of framings, R-free except
the choice of s - s_0 unramified missing orbits at infinity:

* chi: s := chi(X) - 1 = mu - 3c + 2 n_cusp + n_node - 1 (c = #cycles of s1,
  n = #local orbits; (B) in exact form), and s_0 <= s <= #orbits at infinity
  (each Z_i has one peripheral orbit, every ramified one is missing);
* QHS (Thm 4(c)); node: s1, s3 never both nontrivial on a node orbit
  (Theorem A unibranch; this is C126's branch separation); ubr: at most one
  ramified cusp-peripheral orbit per cusp orbit; loc: 6.2 at each cusp orbit;
  cop: s = 1 and pairwise coprime local orders (6.2);
* genmax: H_1(Sigma)/<all K_O> = 0 (6.1 with every orbit allowed: s-free);
  gen: 6.1 for the exact s (all admissible missing sets).

| class | fails chi | QHS | node | ubr | loc | cop | genmax | passes chi and genmax |
|---|---|---|---|---|---|---|---|---|
| index <= 10 (28, incl. the 15 p-rank survivors) | 24 | 0 | 26 | 4 | 10 | 2 | 24 | 0 |
| index <= 13 (118) | 109 | 5 | 115 | 44 | 59 | 3 | 112 | 0 |
| Burau GF(7), mu = 342 | s = 103 > 33 orbits | b_1 = 16 | F | F | F | - | F | 0 |

No cover passes chi together with genmax, and none passes chi together with
node. The six genmax passers (covers 1, 2, 3, 4, 6, 115) all fail chi; covers
1-3 pass every other test. Method B: `lattice_test.py` (tree contraction,
unit-pivot elimination, PARI Smith form; controls RP^3, S^1xS^2, L(3,1), S^3).
Method A: `lattice_gap.g` (GAP Reidemeister-Schreier, no shared code).
`compare.py` normalizes to prime powers and compares H_1(Sigma), every
single-knot quotient, the all-knot quotient and the cusp data. Agreement was
confirmed on covers 1-56 when this note was frozen; GAP was still running on
the rest (see `lattice_gap.out`, rerun `compare.py`). The 342 cover is
Method-B only unless GAP finishes.

**Reproduction** (this directory; GAP 4, Python 3 with cypari2, sympy):

    gap -q gen_covers.g < /dev/null        # covers.txt (118 + 1)
    python3 lattice_test.py > lattice_fox.log   # Method B, ~3 s; lattice_fox.out
    gap -q -o 8g lattice_gap.g < /dev/null  # Method A -> lattice_gap.out (slow on mu=342)
    python3 compare.py                      # exit 0 iff A and B agree on all covers


## Cross-check status at freeze

`compare.py` (prime-power normal form; H_1(Sigma), every single-knot quotient,
the all-knot quotient, cusp H_1(L_x) and knot quotients): Methods A and B agree
on all 97 covers that GAP had finished (covers 1-97 of `covers.txt`), no
disagreement; exit code 2 means "agreement so far, run incomplete". The GAP job
was still running on the remaining low-index covers and the mu = 342 cover;
rerun `python3 compare.py` after it ends. Exit 0 requires every cover.
