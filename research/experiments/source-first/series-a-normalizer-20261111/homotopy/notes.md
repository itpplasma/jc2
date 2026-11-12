# Solutions of the symmetric equation (III) up to degree 13, by homotopy continuation

2026-11-11. Numerical computation, author-only; no independent review.

The equation is

    (III)   3 (K^2 - K - r) = 2 U (r U - r)',   U(0) = K(0) = 1,   deg U = deg K = d,

the weaker form of the series-A system of [`../result.md`](../result.md) in
which g = U - K is arbitrary (a series-A pair needs g = r beta^2, hence
g'(0) = 0, U'(0) = -3). The open statement for all n is Conjecture C of
[`../all-n-geometric/attempt.md`](../all-n-geometric/attempt.md): no solution
of (III) has U'(0) = -3, equivalently g'(0) = 0.

**Verdict.**

For 6 <= d <= 10 the computation is complete: all 2 Catalan(d - 1) solutions
of (III) were found. For d = 11, 12 and 13 it is not complete: 3 of 33592,
44 of 117572 and 121 of 416024 paths failed, so up to 121 solutions per
degree are missing. On every computed solution |U'(0) + 3| >= 2.59 and
|g'(0)| >= 0.8662 > sqrt(3)/2 = 0.86603, so no computed solution has
U'(0) = -3 (Conjecture C). This is numerical evidence, not a proof, and for
d >= 11 the failed paths could hide a solution.

## 1. Method

Unknowns x = (u_1, ..., u_d, k_1, ..., k_d), U = 1 + sum u_j r^j,
K = 1 + sum k_j r^j. Equation m (m = 1, ..., 2d) is the coefficient of r^m of
3 (K^2 - K - r) - 2 U (r U - r)'. These equations are derived from (III) with
fortsym ([`gen/app/gen_series_a.f90`](gen/app/gen_series_a.f90), output
[`src/generated/series_a_terms.f90`](src/generated/series_a_terms.f90),
regenerated and compared by [`check_generated.sh`](check_generated.sh)) and
checked against the closed-form convolution
E_m = 3 (k_m + sum k_i k_{m-i} - [m = 1]) - 2 sum (j + 1) u_j u_{m-j} for
d = 1, ..., 16 ([`test/test_series_a_terms.f90`](test/test_series_a_terms.f90)).

The mixed volume of these supports equals 2 Catalan(d - 1) for d = 3, ..., 11
(computed with HomotopyContinuation.jl), so the family with independent generic
coefficients on the same monomials has exactly 2 Catalan(d - 1) solutions with
all coordinates nonzero, and a solution of (III) of exact degree d has all
coordinates nonzero generically. The solver
([`app/series_a_solve.f90`](app/series_a_solve.f90)) uses the generic tracker
`fortnum_homotopy` of fortnum (lazy-fortran/fortnum#142 and its follow-up):

1. one random solution and random coefficients c_0 (planting);
2. monodromy loops c_0 -> c_1 -> c_2 -> c_0 with random c_1, c_2 until the
   2 Catalan(d - 1) solutions over c_0 are found;
3. one straight parameter homotopy from c_0 to the coefficients of (III).

The solutions of (III) are badly scaled: their coordinates span up to 38 orders
of magnitude, and unscaled Jacobian condition numbers reach 1e36 at d = 6 and
1e45 at d = 9. With rows scaled by their largest term and columns by the
coordinate sizes they are 4e3 to 6e6 at d = 6 (exact solutions) and reach
1e14 at d = 11. The tracker therefore equilibrates every linear solve, resolves
both ends of each segment (t near 0 and 1 - t near 0), switches to a residual
in quad precision when Newton stalls, re-tracks a path that fails in double
precision with every operation in quad precision, and re-tracks paths whose
endpoints coincide (a path that jumped). A run counts as complete only if all
2 Catalan(d - 1) paths reach (III), no endpoints coincide and all endpoints are
distinct in the summary.

## 2. Validation

- d <= 6: every computed g'(0) converges under Newton at 60 digits to a root
  of the exact eliminant of g'(0) (msolve, `../higher-n/structure_g_exact.py`),
  and the counts, real counts and ranges of U'(0) per class agree with the
  exact solutions (`../all-n-structure/archimedean.log`).
- d = 7: the exact computation over Q (msolve, `../higher-n/structure_g_exact_d7_cluster.log`)
  also has 264 solutions; individual values were not matched.
- Residuals of (III) at all solutions are below 1e-15 relative; the final
  relative Newton corrections are below 1e-11.
- Two random seeds give the same solution sets (d = 8).

## 3. Results

Per degree d: number of solutions found, the expected number 2 Catalan(d - 1),
and per class (the sign of k_d/u_d, as in `../conjecture-d/attempt.md`) the number of
real solutions, min |U'(0) + 3| and min |g'(0)|.

| d | found | expected | real (+, -) | min \|U'(0)+3\| (+, -) | min \|g'(0)\| (+, -) |
|---|---|---|---|---|---|
| 6 | 84 | 84 | 10, 10 | 2.939, 2.599 | 0.9795, 0.8664 |
| 7 | 264 | 264 | 20, 20 | 2.891, 2.599 | 0.9638, 0.8663 |
| 8 | 858 | 858 | 35, 35 | 2.856, 2.599 | 0.9520, 0.8663 |
| 9 | 2860 | 2860 | 70, 70 | 2.829, 2.599 | 0.9429, 0.8663 |
| 10 | 9724 | 9724 | 126, 126 | 2.807, 2.599 | 0.9357, 0.8662 |
| 11 | 33589 | 33592 | 252, 252 | 2.790, 2.599 | 0.9299, 0.8662 |
| 12 | 117528 | 117572 | 462, 464 | 2.775, 2.599 | 0.9251, 0.8662 |
| 13 | 415903 | 416024 | 924, 924 | 2.763, 2.599 | 0.9210, 0.8662 |

The minimum of |g'(0)| in the + class decreases slowly with d; in the - class
it stays at 0.8662, just above sqrt(3)/2 (Conjecture D of
[`../conjecture-d/attempt.md`](../conjecture-d/attempt.md)). Run times on
the cluster (64 cores): 38 min for d = 12, 4 h 13 min for d = 13.

## 4. Files

| file | content |
|---|---|
| `fpm.toml`, `app/series_a_solve.f90` | solver (fpm project; depends on fortnum at the pinned commit) |
| `gen/`, `src/generated/series_a_terms.f90`, `check_generated.sh` | fortsym derivation of the coefficient equations |
| `test/test_series_a_terms.f90` | generated terms against the closed-form convolution |
| `cluster/stage.sh`, `cluster/run.sbatch` | cluster build (gfortran, OpenMP) and run, one degree per job |
| `analysis/summarize.py` | per-class statistics of a solution file |
| `results/summary_d*_s1.json` | statistics per degree (solution files stay on the cluster; `results/*.sha256` identify those for d = 11 to 13) |
