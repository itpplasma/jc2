# 2-adic valuations of the degree-9 solutions of (III)

2026-12-24. Author-only, not reviewed.

## Conclusion

- On all 2860 solutions of (III) of degree 9, v_2(U'(0)) < 0. So U'(0) != -3
  on every solution with nonzero coordinates, which is Conjecture C at
  d = 9 for these solutions. The homotopy run had already shown this
  numerically with |U'(0) + 3| >= 2.59.
- The pattern "v_2(U'(0)) = -1 for odd d" (all-n-algebraic) fails at
  d = 9: 396 of the 2860 solutions have v_2(u_1) in
  {-4/7, -15/14, -8/7, -7/6}.
- Test (T) fails at j = 3, so it cannot decide (U2) at d = 9.
- (U2) holds on all 2860 solutions: (1) holds for j = 2..9 on every
  solution, with the smallest value min v_2(q_3) = 1/2 (Table 2, jobs
  4589139 and 4589216). The error radius of each solution is ten times its last
  Newton correction, not a certified bound.

## Question and equation

Equation (III): 3 (K^2 - K - r) = 2 U (r U - r)' with U = 1 + sum u_j r^j,
K = 1 + sum k_j r^j, deg U = deg K = d. Conjecture C: no solution has
U'(0) = u_1 = -3. (U2): U has a unique zero of smallest 2-adic absolute value,
equivalently

    v_2(q_j) > 0 for j = 2..d,   q_j = u_j / u_1^j,                    (1)

because the first segment of the Newton polygon of U then has length 1.
(T), sufficient for (U2) on all solutions:

    min_s v_2(u_j(s)) > j max_s v_2(u_1(s)),   j = 2..d.               (2)

## Method

`charpoly_padic.py`. The 2860 homotopy solutions
([homotopy/notes.md](../homotopy/notes.md)) are Newton-refined to 170000
digits. Then prod_s (x - f(s)) is formed in arb ball arithmetic, with the
last Newton correction times 10 as the error of each value. Its rational
coefficients are recovered with one common denominator (PARI `bestappr`) and
accepted only if L times the ball radius stays below 10^(-digits/8). The roots'
2-adic valuations come from the Newton polygon of the integer polynomial.

Completeness: the mixed volume of the supports is 2 Catalan(8) = 2860, and
all 2860 paths end at distinct solutions (homotopy notes), so these are all
solutions with nonzero coordinates. Solutions with a zero coordinate are not
covered.

Control at d = 7 on the same node (`control_d7.py`, `control_d7.log`). The
polynomial of g_1 = u_1 - k_1 equals msolve's eliminant (degree 264). The
multisets of v_2(u_j), j = 1..7, equal the exact per-orbit data of
[padic_clusters_d7.log](../all-n-structure/padic_clusters_d7.log).

Run: sCluster job 4589128 (`run_d9.sbatch`, 64 cores, memory guards at
471 GiB, peak 216 GiB, 1 h 23 min). Summary in `summary_d9_170000.json`, the
polynomials (20-90 MB each) stay in the run directory
`~/jc2run/series-a-d9-padic/out9` on sCluster.

## Results

Table 1: v_2 over all 2860 solutions (value: number of solutions).

| | values |
|---|---|
| u_1 | -4/7: 56, -1: 2464, -15/14: 168, -8/7: 28, -7/6: 144 |
| g_1 | same as u_1 |
| u_2 | min 0, max 110/3 |
| u_3 | min -2 (48 solutions), max 211/3 |
| u_4 | min 0, max 106 |
| u_5 | min -2 (48 solutions), max 416/3 |
| u_6..u_9 | not recovered: denominators beyond the bound 10^74000 of `bestappr` at 170000 digits |

For (T) at j = 3: min v_2(u_3) = -2 < 3 max v_2(u_1) = -12/7. Multiplicities
suggest that the 48 solutions with v_2(u_3) = -2 have v_2(u_1) = -1, where (1)
holds for j = 3. The multisets do not pair the coordinates, so this is not
shown.

## Per-solution test

`charpoly_padic.py ... ratios` recovers the polynomials of q_j, j = 2..d,
with the error of q_j propagated by the ball arithmetic, and counts the
solutions with v_2(q_j) <= 0. Control at d = 7 (`control_ratio_d7.py`): the
multisets of v_2(q_j), j = 2..7, equal the exact orbit data, with no
solution at v_2(q_j) <= 0 (local `ratio_d7.log`, and on the cluster in both
jobs below).

Both jobs below use 340000 digits.

Table 2: v_2(q_j) over all 2860 solutions (value: number of solutions).

| | values | v_2 <= 0 |
|---|---|---|
| q_2 | 11/7: 56, 2: 52, 16/7: 28, 18/7: 168, 8/3: 144, 3: 800, 7/2: 32, 4: 640, 17/2: 176, 25/2: 128, 17: 4, 35/2: 64, 19: 32, 21: 24, 36: 96, 38: 128, 116/3: 288 | 0 |
| q_3 | 1/2: 56, 1: 48, 2: 344, 16/7: 28, 5/2: 800, 3: 644, 13: 176, 21: 128, 30: 4, 31: 64, 34: 32, 38: 24, 68: 96, 72: 128, 220/3: 288 | 0 |
| q_4 | 22/7: 56, 4: 52, 32/7: 28, 36/7: 168, 16/3: 144, 6: 800, 25/4: 32, 79/10: 640, 41/2: 168, 21: 8, 65/2: 96, 33: 32, 45: 4, 93/2: 64, 51: 32, 57: 24, 102: 96, 108: 128, 110: 288 | 0 |
| q_5 | 29/14: 56, 3: 48, 32/7: 196, 14/3: 144, 11/2: 800, 6: 36, 39/5: 640, 24: 176, 40: 128, 57: 4, 59: 64, 65: 32, 73: 24, 133: 96, 141: 128, 431/3: 288 | 0 |
| q_6 | 33/7: 56, 6: 52, 48/7: 28, 54/7: 168, 8: 176, 49/5: 160, 52/5: 640, 61/5: 640, 65/2: 24, 593/18: 144, 33: 8, 105/2: 96, 53: 32, 73: 4, 151/2: 64, 83: 32, 93: 24, 168: 96, 178: 128, 544/3: 288 | 0 |
| q_7 | 7/2: 56, 5: 52, 6: 28, 7: 168, 22/3: 144, 8: 32, 93/10: 160, 113/10: 640, 63/5: 640, 37: 32, 341/9: 144, 61: 128, 86: 4, 89: 64, 98: 32, 110: 24, 200: 96, 212: 128, 216: 288 | 0 |
| q_8 | 44/7: 56, 8: 52, 64/7: 28, 72/7: 168, 32/3: 144, 11: 32, 64/5: 160, 76/5: 640, 17: 640, 89/2: 32, 275/6: 144, 145/2: 128, 101: 4, 209/2: 64, 115: 32, 129: 24, 234: 96, 248: 128, 758/3: 288 | 0 |
| q_9 | 71/14: 56, 7: 52, 58/7: 28, 67/7: 168, 10: 176, 123/10: 160, 151/10: 640, 87/5: 640, 48: 32, 448/9: 144, 80: 128, 112: 4, 116: 64, 128: 32, 144: 24, 264: 96, 280: 128, 856/3: 288 | 0 |

q_2 and q_3 come from job 4589139 (`run_d9_ratio.sbatch`, refinement
2 h 16 min, residual 10^-340018, peak 182 GiB, `run_d9_ratio-4589139.log`,
`summary_d9_340000_ratios.json`). For q_4..q_9 `bestappr` overflowed a
32 GiB PARI stack (also on an exact fraction with a denominator of 130000
digits, reproduced locally). Their coefficients are recovered by rational
reconstruction modulo Q^K for a 62-bit prime Q (half-gcd), with the same
acceptance test. Job 4589216 (`run_d9_ratio2.sbatch`, refinement 2 h 11 min,
residual 10^-340018, peak 177 GiB, `run_d9_ratio2-4589216.log`,
`summary_d9_340000_ratios_q4q9.json`) first passed both d = 7 controls with
this recovery on the same node. Every scaled coefficient L c_i, ball radius
included, lies within 10^-212730 of its integer (smallest margin, q_9).
