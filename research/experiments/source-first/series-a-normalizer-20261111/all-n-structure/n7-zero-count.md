# Zero count of U in the 2-adic open unit disc at d = 7

**Result: N_7 = 3 on 64 of the 264 solutions and N_7 = 1 on the other 200. The proposed
step "N_d = 1 for all odd d" is false at d = 7.**

## Question

For the polynomial solutions (U, K) of exact degree d of

    (III)  3(K^2 - K - r) = 2 U (rU - r)',   U(0) = K(0) = 1,   deg U = deg K = d,

let N_d be the number of zeros of U with v_2(r) > 0, counted with multiplicity (v_2 is the
2-adic valuation with v_2(2) = 1). `../all-n-algebraic/attempt.md` section 7a proves N_d odd
for odd d and N_d = 1 => v_2(U'(0)) <= -1, and leaves N_d = 1 open. Here d = 7, with
2*Catalan(6) = 264 solutions.

## Method

1. Input system: `../higher-n/structure_g_exact.py` for d = 7 (unknowns g_j = u_j - k_j).
2. Rational parametrization: msolve (`-P 2 -t 8`), existing output of the sCluster job 3483594
   of 2026-11-11, `scluster:~/jc2run/series-a-d7/g_exact_d7.out` (8177393 bytes, mtime
   2026-11-11 21:01, sha256 `c69df107...d242e1`). No new msolve run for d = 7. The input file
   there is byte-identical to the one the committed script generates today.
3. 2-adic data: `padic_clusters.py 7 <dir> 7 1500` (pari factorpadic of the eliminant of g_1,
   one irreducible factor = one orbit under Gal(Qbar_2/Q_2), zero radii from the Newton polygon
   of U). Output: `padic_clusters_d7.log`.

Control: msolve and `padic_clusters.py` rerun on this machine for d = 1..6 reproduce
`../higher-n/structure_g_exact.log` and `padic_clusters.log` line by line (timings aside),
so N_1 = N_3 = N_5 = 1 on all solutions.

## Orbits at d = 7

v(r) > 0 entries are in bold. u_1 = U'(0).

| Orbits x size | Solutions | v(U'(0)) | Zeros of U as (v(r), multiplicity) | N_7 |
| --- | --- | --- | --- | --- |
| 4 x 8, 2 x 16 | 64 | -1 | **(1, 1)**, (-5, 6) | 1 |
| 1 x 8 | 8 | -1 | **(1, 1)**, (-1/2, 6) | 1 |
| 1 x 16 | 16 | -1 | **(1, 1)**, (-1/2, 2), (-2, 4) | 1 |
| 1 x 16 | 16 | -1 | **(1, 1)**, (-1/2, 2), (-1, 4) | 1 |
| 1 x 16 | 16 | -1 | **(1, 1)**, (0, 2), (-1/4, 4) | 1 |
| 2 x 40 | 80 | -1 | **(1, 1)**, (-1/2, 2), (-11/5, 4) | 1 |
| 2 x 8 | 16 | -1 | **(1, 1)**, **(1/2, 2)**, (0, 4) | 3 |
| 1 x 48 | 48 | -7/6 | **(7/6, 1)**, **(1/6, 2)**, (-1/6, 4) | 3 |

Consistency:

- 15 orbits, 264 solutions in total.
- Series tail u_8..u_14 is zero to the working precision on every orbit.
- v(U'(0)) = -1 on 216 solutions and -7/6 on 48, as cited in `attempt.md` section 6.
- N_7 is odd on every orbit, as Proposition E requires.

## Consequences

- N_7 = 3 on the two size-8 orbits with v(u_j) = (-1, 0, -2, 0, -2, 1, -2) and on the size-48
  orbit with v(u_j) = (-7/6, 1/3, -3/2, 2/3, -7/6, 2, -5/6). A proof of Conjecture C through
  N_d = 1 cannot work for d >= 7.
- The conclusion of the Corollary still holds at d = 7: v(U'(0)) <= -1 on all 264 solutions,
  so U'(0) != -3. On the N_7 = 3 orbits the innermost zero is simple and alone at its radius
  (v(r) = 1 or 7/6), and v(U'(0)) = -v(r) of that zero.
- Statement (U2) of `attempt.md` survives for d = 1, 3, 5, 7 and suffices: for odd d, U has a
  unique zero rho_1 of smallest absolute value. With U(0) = 1,

      U'(0) = -sum_i 1/rho_i,                                    (1)
      |U'(0)| = 1/|rho_1| > 1 = |-3|,                            (2)

  where (2) holds because the term 1/rho_1 strictly dominates the others in the ultrametric
  sum (1), and |rho_1| < 1 by Proposition D. Theorem C forbids (U2) for a Keller solution,
  which has at least three zeros of smallest absolute value. The open step is therefore (U2),
  not N_d = 1.

## Limits

- msolve reconstructs the rational parametrization from modular images without a final proof.
  The vanishing series tail checks each orbit against (III) only to 2-adic precision.
- 2-adic precision 1500. A rerun at precision 900 gives identical output.
- One msolve run for d = 7. No independent second computation of the eliminant.
- Data for one degree. Nothing follows for d >= 9.
