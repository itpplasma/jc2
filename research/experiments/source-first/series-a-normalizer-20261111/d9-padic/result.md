# 2-adic valuations of the degree-9 solutions of (III)

2026-12-23. Author-only, not reviewed.

## Conclusion

- On all 2860 solutions of (III) of degree 9, v_2(U'(0)) < 0. So U'(0) != -3
  on every solution with nonzero coordinates, which is Conjecture C at
  d = 9 for these solutions. The homotopy run had already shown this
  numerically with |U'(0) + 3| >= 2.59.
- The pattern "v_2(U'(0)) = -1 for odd d" (all-n-algebraic) fails at
  d = 9: 396 of the 2860 solutions have v_2(u_1) in
  {-4/7, -15/14, -8/7, -7/6}.
- Test (T) fails at j = 3, so it cannot decide (U2) at d = 9.
- Per solution, (1) holds for j = 2, 3 on all 2860 solutions:
  min v_2(q_2) = 11/7, min v_2(q_3) = 1/2 (job 4589139). j = 4..9 is job
  4589216.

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

Job 4589139 (`run_d9_ratio.sbatch`, 340000 digits, refinement 2 h 16 min,
residual 10^-340018, peak 182 GiB, `run_d9_ratio-4589139.log`,
`summary_d9_340000_ratios.json`):

Table 2: v_2(q_j) over all 2860 solutions (value: number of solutions).

| | values | v_2 <= 0 |
|---|---|---|
| q_2 | 11/7: 56, 2: 52, 16/7: 28, 18/7: 168, 8/3: 144, 3: 800, 7/2: 32, 4: 640, 17/2: 176, 25/2: 128, 17: 4, 35/2: 64, 19: 32, 21: 24, 36: 96, 38: 128, 116/3: 288 | 0 |
| q_3 | 1/2: 56, 1: 48, 2: 344, 16/7: 28, 5/2: 800, 3: 644, 13: 176, 21: 128, 30: 4, 31: 64, 34: 32, 38: 24, 68: 96, 72: 128, 220/3: 288 | 0 |
| q_4..q_9 | PARI stack overflow (32 GiB) in `bestappr` | |

`bestappr` on a real, and also on an exact fraction, with a denominator of
130000 digits overflows a 16 GiB stack (reproduced locally). The recovery
now uses rational reconstruction modulo Q^K for a 62-bit prime Q (half-gcd,
0.04 s and small memory at that size). The d = 7 ratio control passes with
it locally (`ratio_d7_rr.log`). Job 4589216 (`run_d9_ratio2.sbatch`) repeats both d = 7
controls and computes q_4..q_9.
