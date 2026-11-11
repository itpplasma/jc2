# Independent review of `notes.md`: no solution of (I)-(II) for n = 4..7

2026-11-11. Independent review; the reviewer took no part in writing `notes.md`. Scope: the claim
that (I) U V = 1 - beta^2 - r beta^4, (II) 2 r U' - U + 3 r V + 6 r beta^2 + 1 = 0
has no solution U, V, beta in C[r] with beta(0) = 0 and deg beta = n for
n = 4, ..., 7 (section 1 of `notes.md` and the logs it cites). Sections 4-6 of
`notes.md` (structure, equation (III), leads) were not reviewed.

## Verdict

**PASS** for "no solution for n = 4..7", with two non-blocking corrections to
the text (findings 5 and 6). No mathematical step is invalid.

- The argument (elimination, Lemma 1, Proposition 2, chart decomposition) was
  checked line by line and is correct as written (findings 1-4).
- n = 4, 5, 6 were reproduced independently at the prime p = 1000003 with the
  reviewer's own generator. For n = 4 and 5 this was done three ways
  (Singular charts, Singular on the weighted-homogeneous ideal itself, and a
  Groebner-free rank computation of the matrix M in the proof of
  Proposition 2); n = 6 with msolve charts.
- n = 7 is covered by reading, not by a complete reproduction: the note's
  conditions for n = 7 equal the reviewer's at both primes used in the note,
  and at p = 1000003 the reviewer found charts 2-7 to be unit ideals, but
  chart 1 (the expensive one) was not decided within the 2-minute limit.
- Positive controls (a planted solution, kept weighted homogeneous, at n = 4, 5, 6;
  the known solvable constants at n = 1) are reported as solvable by the same
  pipelines.

## Findings

1. **Elimination** (`notes.md` section 1, "Elimination form", lines 59-65).
   Correct. Multiplying (I) by 3r and substituting 3 r V from (II) gives
   U (U - 1 - 2 r U' - 6 g) = 3 (r - g - g^2) with g = r beta^2. (II) at r = 0
   forces U(0) = 1, which fixes the branch u_0 = 1 of u_0^2 - u_0 = 0; then the
   coefficient of r^k reads (1 - 2k) u_k + (1 - k) S_k - 6 G_k = 3 lam [k = 1] - 3 g_k - 3 (g^2)_k
   (S_k = sum_{0<i<k} u_i u_(k-i), G_k = sum_{1<=i<=k} g_i u_(k-i)), so U is unique;
   this is exactly the recursion in `common.py` lines 22-28. The bound
   deg U <= 2n+1 is not proved in `notes.md` itself but in `../result.md`
   (lines 223-247): in (II) the top degrees are deg U, deg V + 1, 2 deg beta + 1
   with deg U + deg V = 4 deg beta + 1, and the top coefficient (2 deg U - 1) u_top
   of 2 r U' - U never vanishes; if deg U > 2 deg beta + 1 it must cancel against
   3 r V, giving deg U = deg V + 1 and hence deg U = 2 deg beta + 1, a contradiction.
   beta = 0 gives U = V = 1 and 3r = 0. Hence u_k(b) = 0 for 2n+2 <= k <= 4n+2
   for every solution with deg beta <= n.

2. **Lemma 1** (lines 67-76). Correct. (U(sr), s V(sr), s^(1/2) beta(sr))
   solves (I_(s lam)), (II): both sides of (I) gain the factor s, and (II) is
   (II) evaluated at sr. In coefficients, b_i -> s^(i+1/2) b_i, lam -> s lam,
   u_k -> s^k u_k; with s = t^2 this is the grading wt(b_i) = 2i+1, wt(lam) = 2,
   wt(u_k) = 2k. Independently of uniqueness it also follows by induction from
   the recursion, since g_j = sum_{i+i'+1=j} b_i b_i' has weight 2j. The only
   division is by 2k - 1 <= 8n + 3, so p > 8n+3 gives p-integral coefficients,
   and reduction mod p commutes with the recursion. Confirmed by
   `review_gen.log` (weights for n <= 5; primes in denominators: 11, 19, 23, 31, 43
   for n = 1..5, all <= 8n+3).

3. **Proposition 2** (lines 78-91). Correct, every step:
   - only the origin as common zero over the algebraic closure, plus the
     Nullstellensatz, gives a power of every variable in J_p, so the graded
     quotient is finite-dimensional and its weight-w piece is zero for all
     large w, in particular for some even w;
   - the weight-w piece of J_p is spanned by mu * u_k with wt(mu) = w - 2k, because
     the generators are weighted homogeneous; so M mod p has full column rank;
   - a maximal minor that is non-zero mod p is a p-adic unit as a rational
     number, so M has full column rank over Q and lam^(w/2) is a Q[b, lam]-combination
     of the u_k; lam = 1 gives 1 in the ideal of the u_k(b, 1) over Q.
   No solution escapes: the original conditions are exactly the slice lam = 1
   (no other normalisation is used), the conclusion "1 in the ideal" covers
   every b in C^n including b = 0, and finding 1 covers every deg beta <= n.
   The remark on lines 93-96 (why homogeneity is needed) is motivation and is
   not used. Independent confirmation of the hypothesis without any Groebner
   basis: the reviewer's Macaulay matrix M (`review_macaulay.py`) has full
   column rank mod 1000003 at w = 54 for n = 4 (437 columns) and w = 72 for
   n = 5 (2363 columns), and is rank-deficient at w = 52 and 70. This matches
   the note's "smallest N with lam^N in J_p is 27, 36" (line 152) and the top
   weights 52 and 71 of the quotient that Singular reports
   (`review_singular_p1000003.log`).

4. **Chart decomposition** (lines 98-106). Correct. For a non-zero common zero
   of J_p over the algebraic closure, either b = 0 (then lam != 0 and
   u_k(0, lam) = c_k lam^k), or for the first m with b_m != 0 one picks t with
   t^(2m+1) b_m = 1; the scaled point is again a zero (u_k(t.x) = t^(2k) u_k(x)
   holds mod p) and lies in chart m with some value of lam, possibly 0. A unit
   chart ideal over F_p excludes every zero over the algebraic closure, so
   "chart ideal = unit ideal" is the right test, and the n charts plus b = 0
   cover everything. The b = 0 condition holds at every prime used: the
   numerator of c_(2n+2) factors as 3^3 29, 2 3^2 13 17 29, 3^2 68868937,
   2 3^4 123731 1289801, 2 3^3 7606400201651759, 2^2 3 61 566537 5627360844977,
   3^3 79 9857 1356083517994946801 for n = 1..7 (`review_gen.log`), which
   avoids 65521, 1000003, 1073741827 and 2147483629.

5. **Code** (task: does the code compute what the text says). Yes.
   - `common.py` `series_u` implements the recursion of finding 1;
     `conditions_beta` takes k = 2n+2..4n+2. The note's conditions equal the
     reviewer's independently generated ones over Q for n <= 6 and mod
     1073741827 and 2147483629 for n = 7 (`review_compare.log`).
   - `decide_charts.py` `chart(m)` sets beta = r^m + b_(m+1) r^(m+1) + ... + b_n r^n
     with lam free; the b = 0 test is lines 47-51. Running the note's script
     into a scratch directory at p = 1000003 and undoing its exponent
     substitution reproduces the reviewer's chart polynomials exactly for
     n = 4, 5, all m (`review_compare.log`).
   - Unit detection `body == ['[1]:']` matches what msolve 0.11 prints for the
     reduced Groebner basis {1} (checked on a toy unit and non-unit ideal); a
     timeout or crash is reported as NOT DECIDED, never as unit.
   - The monomial order does not matter: an ideal is the unit ideal iff its
     reduced Groebner basis in any order is {1}. Replacing each variable x_i by
     y_i^(e_i), e_i >= 1, is a free (hence faithfully flat) ring extension, so
     1 lies in the ideal before iff after. The reviewer ran charts with and
     without such a substitution (Singular `dp` without; msolve with
     exponents 2i+1, 2): same verdicts.
   - **Correction (wording, non-blocking).** `notes.md` lines 114-117 say the
     variables were written as powers "so that their unweighted order acts as
     the weighted one", and `decide_charts.py` line 8 says the exponent is the
     "halved weight". In fact the exponents are 1, 2, ..., n-m for
     b_(m+1), ..., b_n and 1 for lam (`decide_charts.py` line 25,
     `crosscheck_chart.py` line 11), which are neither the weights 2i+1, 2 of
     Lemma 1 nor their halves; a chart ideal is not weighted homogeneous in
     any case. Correctness rests only on the next sentence (free extension),
     which is right. Suggested text: "msolve and Maple were given each
     variable as a power of a new variable (exponents 1, ..., n-m for
     b_(m+1), ..., b_n and 1 for lam), only for speed. The polynomial ring is
     free over the subring of these powers, so the unit ideal is detected
     correctly." The substitution matters for speed: without it, msolve did
     not finish chart 1 for n = 6 within 120 s (`review_msolve_p1000003.log`).

6. **Controls** (section 3, lines 130-138; `controls.py`). The note's positive
   controls run on the slice lam = 1 (control A) and on n = 1 with free
   constants (control B). Neither exercises the decision path actually used
   for the verdict, namely `decide_charts.py` on the weighted-homogeneous
   family. Not an error, but the note's evidence that the chart pipeline can
   answer "solution exists" is missing. The reviewer's control fills it: a
   planted solution (U0, V0, beta0) of (I) + D(r), (II), with D_j entering as
   D_j lam^(j+1) so that the family stays weighted homogeneous. For n = 4, 5, 6
   chart 1 is then a proper ideal, J_p has dimension 1 (n = 4, 5), and the
   Macaulay matrix is rank-deficient by exactly 1 (n = 4, 5). Suggest adding
   this control, or citing this review. Also the status line 4
   ("Author-only; independent review not run") is now out of date.

7. **What remains to trust.** For n = 4 and 5 the reviewer's Macaulay
   check removes Groebner engines altogether: what remains is one
   deterministic rank computation mod 1000003 (Sage, FFLAS-FFPACK) and the
   proof of Proposition 2. For n = 6 the verdict rests on Groebner bases from
   msolve (note at two primes, reviewer at a third), Maple and Singular
   (note, p = 65521). For n = 7 it rests on msolve at two primes and Maple at
   65521 (note), each a complete proof via Proposition 2 since the b = 0
   condition holds at 65521 too (finding 4). The reviewer did not rerun the
   full n = 7 decision (see below).

## Reproduction

All runs on the workstation, single process, `timeout 120` per engine call,
engine calls under `local-cap.sh --mem 8G`. Prime p = 1000003 throughout
(differs from 65521, 1073741827, 2147483629). Generator: `review_gen.py`,
written from the eliminated equation, not from `common.py`: it solves for u_k
from the residual of the r^k coefficient (derivative 1 - 2k), then checks
E(U) = O(r^(4n+3)) by full polynomial multiplication in r. Run from this
folder with `python3 <script> ...` (SageMath 10.10, Singular 4.4.1, msolve 0.11).

| what | command | result | time |
|---|---|---|---|
| generator self-checks, n <= 5 over Q; n = 1 closed forms of `notes.md` section 4; c_(2n+2), n <= 7 | `review_gen.py` | identity holds, weights 2k, closed forms agree | 6.6 s |
| note's conditions vs reviewer's; note's chart files vs reviewer's charts | `review_compare.py <scratch> 1000003 4 5` | all equal | 7.6 s |
| Singular charts (dp, plain variables), n = 4 | `review_singular.py 1000003 4 5` | 4/4 unit | 0.2 s |
| Singular charts, n = 5 | same run | 5/5 unit | 7.0 s |
| Singular, weighted-homogeneous J_p, wp(3,5,..,2) | same run | n = 4: dim 0, vdim 2009, top weight 52; n = 5: dim 0, vdim 10719, top weight 71 | 0.1 s, 4.9 s |
| control: planted solution, n = 4, 5 | same run | u_k(b0, 1) = 0 over Q; chart 1 proper (dim 0); J_p dim 1 | < 7 s each |
| control: n = 1, c1 = -121/3, c2 = -88/3 | same run | chart 1 proper | 0.0 s |
| Macaulay matrix M mod p, n = 4 | `review_macaulay.py 1000003 4 50 52 54 56` | full column rank at w = 54, 56; deficient at 50, 52 | 2.7 s |
| same, planted control | `... 4 52 54 56 --planted` | deficient by 1 at 54, 56 | 2.4 s |
| Macaulay matrix M mod p, n = 5 | `review_macaulay.py 1000003 5 68 70 72 74` | full column rank at w = 72, 74; deficient at 68, 70 | 19 s |
| same, planted control | `... 5 72 74 --planted` | deficient by 1 | 13 s |
| msolve charts, plain variables, n = 4, 5, 6 | `review_msolve.py 1000003 n` | n = 4, 5: all unit; n = 6: charts 2-6 unit, chart 1 timeout (120 s, no verdict) | 1.9 s, 9.9 s, 131 s |
| msolve charts, variables as powers b_i^(2i+1), lam^2, n = 5, 6 | `review_msolve.py 1000003 n --powers` | all unit | 2.3 s, 25.7 s |
| same, planted control, n = 5, 6 | `... --planted --powers` | chart 1 proper | 1.6 s, 25.0 s |
| msolve charts with powers, n = 7 | `review_msolve.py 1000003 7 --powers` | charts 2-7 unit; chart 1 timeout (120 s, no verdict) | 130 s |

In the msolve logs the summary line "all tested charts unit: False" next to a
`FAILED rc=124` line means "not decided" (timeout), not "proper ideal".

Not done: the Macaulay check for n = 6 (w = 94: about 17000 x 14000 dense)
did not finish within 120 s, and chart 1 of n = 7 (the note's log: about
5 minutes with msolve, 91 s with Maple) was not decided within 120 s, so the
reviewer has no complete n = 7 decision of their own.

Files: `review_gen.py`, `review_singular.py`, `review_macaulay.py`,
`review_msolve.py`, `review_compare.py` and the logs `review_gen.log`,
`review_compare.log`, `review_singular_p1000003.log`,
`review_macaulay_n4_p1000003.log`, `review_macaulay_n5_p1000003.log`,
`review_msolve_p1000003.log`, `review_msolve_powers_p1000003.log`,
`review_msolve_powers_n7_p1000003.log`. Engine input files were written to a
scratch directory outside the repository.
