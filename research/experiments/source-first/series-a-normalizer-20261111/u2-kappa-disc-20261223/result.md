# (U2) at d = 7: failure on the circle |kappa|_2 = 1, no failure at 14 values with |kappa|_2 <= 1/2, and the limit equation behind the collision

2026-12-23. Author-only, no independent review. Read base `c71321af3`.

**Result.** The uniform route is refuted. At d = 7, (U2) fails on 16 of the 264 solutions at every tested
kappa with v_2(kappa) = 0 (kappa = 1, 3, 1/3, 5/3, -1). U then has three zeros of smallest absolute value
2^(-1/4). At kappa = 1 a Hensel certificate gives 16 exact solutions with this Newton polygon. So no proof of
(U2) on |kappa|_2 <= 1 exists, and step 2 was not started. (U2) holds on all 264 solutions at the 14 tested
kappa with v_2(kappa) >= 1, which includes kappa = 2/3. For v_2(kappa) >= 1 every zero radius of U is predicted
by a parameter-free limit equation (L) (equation (8)). In (L) the collision sits exactly on v_2(kappa) = 0.

**BEFORE/AFTER.** The surviving class of series-A sources is unchanged. The bridge "(U2) on |kappa|_2 <= 1 for
odd d => E_2 => Conjecture C" of [new-routes](../new-routes-20261223/result.md) is refuted at its first arrow.
E_2 (for odd d every Keller point of (1) has |kappa|_2 > 1) itself is not tested. The bridge "(U2) at
kappa = 2/3 for odd d => C" stays open.

## Question

For odd d and kappa in C_2 (completion of an algebraic closure of Q_2, v_2(2) = 1) consider

    (1)  K^2 - K - r = kappa U W,   W = (rU - r)',   U(0) = K(0) = 1,   deg U = deg K = d,

with U = 1 + u_1 r + ... + u_d r^d and K = 1 + k_1 r + ... + k_d r^d. Equation (III) is kappa = 2/3. A solution
is a Keller point if U'(0) = K'(0), that is U'(0) = 1/(1 - 2 kappa).
(U2) says that U has a unique zero rho_1 of smallest absolute value. Since U(0) = 1, the Newton polygon of U gives

    (2)  (U2)  <=>  v_2(q_j) > 0 for j = 2..d,   q_j = u_j / u_1^j.

The tested claim was (U2) for every solution of (1) with |kappa|_2 <= 1, d = 7.

## Step 1: method

- **Tracking** (`track.py`). The 264 solutions at kappa = 2/3 (`/tmp/jc2-d9/data/sols_d7_s1.txt.gz`, sha256
  `668e166c...43f14dd`) are continued along kappa(t) = 2/3 + (kappa_1 - 2/3)(t + i gamma t (1 - t)), gamma = 0.37,
  in the variable r = lam s with lam fixed per path. Every target ended with 264 finite pairwise distinct
  solutions (`logs/track_d7.log`). At kappa_1 = 1/3 one path failed at gamma = 0.37 and the run was repeated with
  gamma = 2.5. Control: the loop 2/3 -> 2 -> 2/3 on two arcs returns a permutation of the original set, maximal
  relative deviation 3.9e-9 (`logs/track_loop.log`).
- **Orbit data** (`kappa_padic.py`). Newton refinement to 30000 digits. Parametrization in x = u_1:
  w(x) = prod_s (x - u_1(s)) and V_c(x) = sum_s c(s) prod_{t != s} (x - u_1(t)) for every coordinate c, so that
  c(s) = V_c(u_1(s)) / w'(u_1(s)). Rational recovery with one common denominator per polynomial (heights up to
  10637 digits, integer gap at least 12000 digits at every kappa). A failed recovery would signal an incomplete,
  non-Galois-stable list. Then pari `factorpadic` of w at 2-adic precision 1500 (one factor = one
  Gal(Qbar_2/Q_2)-orbit), valuations through norms, Newton polygons. All 14 equations of (1) vanish to the
  working precision on every orbit at every kappa.
- **Validation** at kappa = 2/3. The multiset of orbit data (orbit size, v_2(u_j), v_2(k_j), zero radii of U, K,
  2K - 1) is identical to `../all-n-structure/padic_clusters_d7.log`, which came from an exact msolve
  parametrization (`compare_d7.log`).
- **Checks of the failure at kappa = 1.** (a) `ratio_test.py` recovers the characteristic polynomials of
  q_2..q_7 over all 264 solutions without the parametrization and without factorpadic. For each of j = 3, 5, 7
  exactly 16 solutions have v_2(q_j) = -3/2 < 0, and v_2(q_2), v_2(q_4), v_2(q_6) > 0 on all 264
  (`logs/ratio_kappa_1_d7.log`). In the orbit data the same 16 solutions carry all three.
  (b) `check_hensel.py` (`logs/hensel_kappa_1_d7.log`) gives on the failing orbit v_2(det J) = 9 for the
  Jacobian J of the 14 equations. After r = 2s all coordinates are integral, the determinant valuation
  becomes 9 + 49 = 58, and the residual valuation is at least 2945/2 > 2 * 58. The multivariate Hensel lemma
  then gives 16 exact solutions over Q_2(theta), theta a root of the orbit's factor of w, with the computed
  valuations. Control: kappa replaced by
  kappa (1 + 2^20) gives residual valuation 20.

## Step 1: results at d = 7

s = v_2(kappa). Zeros of U as (v_2(r), multiplicity) with the number of solutions. Full per-kappa table:
`summarize_d7.log`, logs per kappa: `logs/kappa_*_d7.log`.

| s | kappa tested | (U2) fails on | innermost zero v_2(rho_1) | other zeros |
|---|---|---|---|---|
| 6 | 64/3 | 0 | 7/2 (216), 11/3 (48) | as in (L), Table 2 |
| 4 | 16 | 0 | 5/2 (216), 8/3 (48) | as in (L) |
| 3 | 8, 8/3 | 0 | 2 (216), 13/6 (48) | as in (L) |
| 2 | 4, 4/3 | 0 | 3/2 (216), 5/3 (48) | as in (L) |
| 1 | 2/3, 2, 6, 2/5, 2/7, 2/9, -2, 10/3 | 0 | 1 (216), 7/6 (48) | as in (L) |
| 0 | 1, 3, 1/3, 5/3, -1 | **16** | 1/2 (200), 7/12 (48), **(1/4, 3)** (16) | (L) on 200, (1/12, 2) (-1/4, 4) on 48, (-1/4, 4) on 16 |
| -1 | 1/6, 3/2, 1/14, 5/2 | 0 | 1/4 to 3 | depend on kappa |
| -2, -3 | 3/4, 3/8 | 200 | negative | depend on kappa |

- (U2) holds for s >= 1 and fails for s = 0, s = -2, s = -3. It holds at all four tested kappa with s = -1.
- For s >= 1 every zero radius agrees with the prediction (9) from (L) below: rho_1 at (s - v_2(mu))/2 with
  v_2(mu) = -1 on 216 and -4/3 on 48 solutions, all other zeros at the zeros of V.
- On the failing orbit v_2(U'(0)) = 1/4, so |U'(0)|_2 = 2^(-1/4) < 1. U'(0) is not a 2-adic unit there, so
  kappa = 1 has no Keller point on this orbit, but (U2) does not show it.

## The limit equation (L)

Let rho be the zero of U of smallest absolute value and define V_kappa and mu_kappa by

    (3)  U = (1 - r/rho) V_kappa,   V_kappa(0) = 1,   deg V_kappa = d - 1,
    (4)  mu_kappa = kappa / rho^2.

With A = (r^2 V_kappa)' and B = (r (V_kappa - 1))',

    (5)  rU - r = r (V_kappa - 1) - (r^2/rho) V_kappa,
    (6)  W = B - A/rho,
    (7)  K^2 - K - r = mu_kappa [ r V_kappa A - rho V_kappa (A + r B) + rho^2 V_kappa B ]      (exact).

As kappa -> 0 (rho -> 0, mu_kappa -> mu, V_kappa -> V) the terms with rho and rho^2 in (7) drop:

    (8)  (L)  K^2 - K - r = mu r V (r^2 V)',   V(0) = K(0) = 1,   deg V = d - 1,   deg K = d,

equivalently (mu/2) (Phi^2)' = r (K^2 - K - r) with Phi = r^2 V. The coefficient of r forces K'(0) = 1. (8) has
2d - 1 equations for the 2d - 1 unknowns mu, v_1..v_(d-1), k_2..k_d and no parameter. If the 2-adic radii of a
solution of (1) are those of its limit, then by (3), (4)

    (9)  v_2(rho_1) = (v_2(kappa) - v_2(mu)) / 2,   other zeros of U = zeros of V,
    (10) (U2)  <=>  v_2(kappa) > sigma := v_2(mu) + 2 max{ v_2(zeta) : V(zeta) = 0 }.

Computed solutions of (8) (`limit_eq.sage` via msolve for d <= 6, `logs/limit_eq.log`, and `limit_padic.py` via
continuation from kappa = 10^-8 for d = 6, 7, `logs/limit_d6.log`, `logs/limit_d7.log`):

- The number of solutions of exact degree d is 1, 1, 2, 5, 14, 42 for d = 1..6 (msolve) and at least 132 for
  d = 7. This is Catalan(d - 1).
- Newton on (8), started from the 84 (d = 6) and 264 (d = 7) solutions of (1) at kappa = 10^-8 through (3),
  (4), reaches 42 and 132 distinct solutions of (L), each set closed under Gal(Qbar/Q) by the rational
  recovery.
- At d = 6 the continuation reproduces the msolve orbit data exactly.
- For d = 3, 5 the zero radii of V equal the outer zero radii of U at every kappa with v_2(kappa) >= 0 tested
  in [new-routes](../new-routes-20261223/result.md), and v_2(mu) = -1.

Table 2: orbits of (L) at d = 7. sigma from (10).

| solutions of (L) | v_2(mu) | zeros of V (v_2(r), mult) | sigma |
|---|---|---|---|
| 40 | -1 | (-1/2, 2) (-11/5, 4) | -2 |
| 32 | -1 | (-5, 6) | -11 |
| 24 | -4/3 | (1/6, 2) (-1/6, 4) | -1 |
| 8 | -1 | **(1/2, 2)** (0, 4) | **0** |
| 8 | -1 | (-1/2, 2) (-2, 4) | -2 |
| 8 | -1 | (-1/2, 2) (-1, 4) | -2 |
| 8 | -1 | (0, 2) (-1/4, 4) | -1 |
| 4 | -1 | (-1/2, 6) | -2 |

The largest sigma per degree is sigma_3 = -2, sigma_5 = -3/2, sigma_7 = 0. At d = 7 the orbit with sigma = 0
puts rho_1 on the double zero of V at v_2(r) = 1/2 exactly when v_2(kappa) = 0. The actual solutions at
v_2(kappa) = 0 have the triple zero at 1/4 instead of 1/2, and the 48 solutions with sigma = -1 also deviate
from (9) there (all radii shifted by -1/12). So (9) is exact at d = 7 for v_2(kappa) >= 1 and not at
v_2(kappa) = 0. v_2(kappa) = 0 is also where the characteristic-2 reduction of (1) keeps its right side (Lemma 3
of new-routes).

## Proof attempt

First unproved implication as posed: for every odd d and every kappa in C_2 with |kappa|_2 <= 1, every solution
of (1) satisfies (U2). REFUTED at d = 7 by the 16 solutions at kappa = 1 (Hensel certificate) and by the same
orbit type at kappa = 3, 1/3, 5/3, -1. The innermost zero does meet two other zeros inside the closed disc, so
no invariant prevents the collision there, and the rigid-continuation mechanism cannot be run on |kappa|_2 <= 1.
Following the brief, no proof was attempted.

What the data leave open, without proof:

- (U2) on |kappa|_2 <= 1/2 for odd d. With Proposition D of the [2-adic note](../all-n-algebraic/attempt.md)
  (|rho_1|_2 < 1) it still implies Conjecture C, since |2/3|_2 = 1/2.
- In the (L) picture it splits into two unsupported steps: the gluing statement (9) for v_2(kappa) >= 1, and
  sigma_d < 1 for every odd d. The second concerns (8) alone and is the first one to test. The values -2,
  -3/2, 0 for d = 3, 5, 7 increase. sigma_9 >= 1 together with (9) would make (U2) fail at kappa = 2/3 for
  d = 9, which the degree-9 computation at kappa = 2/3 decides directly.

## What did not work

- msolve on (8) at d = 7 (`limit_eq.sage 7`, 8 threads) did not finish in 10 minutes. It was replaced by the
  continuation in `limit_padic.py`, validated at d = 6.
- Tracking from 2/3 to kappa = 2048 stalled, so v_2(kappa) = 11 is untested and 64/3 is the largest tested
  valuation.
- At kappa with v_2 = -1 the expected failure of (U2) did not occur at d = 7. It fails at v_2 = -2 and -3.

## Next computation (not run)

sigma_9 from (8) at d = 9, with Catalan(8) = 1430 solutions:

    python3 track.py 9 /tmp/jc2-d9/data/sols_d9_s1.txt.gz 2/3 1/100000000 0.9 d9_small.txt.gz
    sage -python limit_padic.py 9 1/100000000 d9_small.txt.gz 80000 3000 28

Expected cost: tracking 1-2 minutes. The heights at d = 7 were 3300 digits for 132 solutions, so about 36000
digits are expected for 1430 solutions, hence 80000 digits. Refinement then takes roughly 30 minutes on 28
cores. factorpadic of degree 1430 is the unknown, since degree 264 took 90-470 s. The run belongs on a cluster
node with a memory guard.

## Files

| file | content |
|---|---|
| `track.py`, `logs/track_d7.log`, `loop_check.py`, `logs/track_loop.log`, `logs/track_small_kappa.log` | parameter homotopy in kappa and its controls |
| `kappa_padic.py`, `run_d7.py`, `logs/kappa_*_d7.log`, `summarize.py`, `summarize_d7.log` | orbit data at 25 values of kappa, d = 7 |
| `compare_d7.py`, `compare_d7.log` | validation at kappa = 2/3 against the msolve data |
| `ratio_test.py`, `logs/ratio_kappa_1_d7.log` | (U2) at kappa = 1 from the polynomials of q_j |
| `check_hensel.py`, `logs/hensel_kappa_1_d7.log` | Hensel certificate at kappa = 1 |
| `limit_eq.sage`, `logs/limit_eq.log` | (L) for d <= 6 by msolve |
| `limit_padic.py`, `logs/limit_d6.log`, `logs/limit_d7.log` | (L) for d = 6, 7 by continuation |

Each run took at most 12 minutes, most under 6, except `check_hensel.py` (25 minutes, mostly the determinant
on the 48-element orbit). The Hensel condition holds on all 12 orbits at kappa = 1. The solution lists and
recovered parametrizations are in `/tmp/jc2-u2k` and are not committed. The rational recoveries are numerical
reconstructions without a proof of completeness. The Hensel certificate at kappa = 1 does not depend on
completeness.
