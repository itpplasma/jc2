# Independent adversarial review: uniform (2,n) emptiness author proof (H1)

Reviewer: independent agent, read-only on `/home/ert/proj/jc2` (branch `chris`, commit `d7aef41`).
All artifacts of this review are under
`/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-review-H1/`.
Independent oracle: `review_oracle.py` (own SymPy code; the supplied scripts are
never imported).

Target: `research/general-pq-carry-20260911/uniform-two-n-emptiness-author-proof.md`
(candidate SHA256 recorded in the note), checker
`research/general-pq-carry-20260911/check_uniform_two_n_emptiness.py`.

Status of this file: COMPLETE (written incrementally; sections were appended as
the corresponding check completed, and the verdict was written last).

## 0. Setup and provenance

Digests as found on disk (branch `chris`, d7aef41):

- `uniform-two-n-emptiness-author-proof.md` SHA256
  `439f10fc01ee5e1a0a17c5af226ccdced1371c5b9f09c93306704a4eee30789e`
- `check_uniform_two_n_emptiness.py` SHA256
  `d46550911239ffbda93cd47f4821d07be440412940b38c167d360a01dbf7f594`

The note records the frozen lane checker SHA256 as
`e4ed02ca8c733c9164757339192a4f449023e4ae828707ec208975b3d2447308` and says the
file was "copied verbatim". It was not: two later commits (`bce202a` "Point the
uniform (2,n) checker at the repository reproducer names", `a6b0cd9` "Repair the
import aliases of the uniform (2,n) checker") edited it. The edits are only the
import/alias plumbing, but the note's "copied verbatim" sentence and the frozen
digest are now false as written. **Bookkeeping FAIL (non-mathematical);
repair: update the digest line or add a provenance note.**

**Concurrency note.** The repository HEAD moved from `d7aef41` to `38ec02d`
while this review was running (other lanes: T6 literature, the (3,5) d-range,
the promotion of `uniform-chart-reduction-and-n5-witness.md`). **Neither target
file changed**: both SHA256 values above are the same before and after, and
`chart-polygon-consequences.md` (SHA256 `95f8a0a9...`) is also unchanged. The
only context file that changed is `uniform-chart-reduction-and-n5-witness.md`,
whose header was promoted; the n=5 witness data I use from it is verified
independently here, so nothing in this review depends on the edit.

Environment: Python 3, SymPy 1.14.0.

Supplied checker: `python3 -B check_uniform_two_n_emptiness.py` runs to
`ALL CANDIDATE CHECKS PASS 164`. Note that it is **not** an independent oracle:
its first statement is `import solve_chart_system_two_five_seven as old`, and it
reuses `old.A`, `old.B`, `old.jac`, `old.tails`, `old.check_coordinate_changes`
and `old.quadratic_r_pole_certificate`. Everything below is rebuilt from the
note text alone in `review_oracle.py`.

## 1. Normalization, parameterization, and the shift w_old = w + r  --  PASS

Re-derived independently (`review_oracle.py shift`, 17 checks, 0 failures):

- the pre-shift m=2 family `A = -rw^3+A2 w^2+A1 w+A0`, `B = rW w^2+Kw+U`,
  `K = rY-A2 W` (26 parameters) has `deg_w F = 6`, `F_6 = r^2`, total degree 8,
  total-degree top form `H^2 = (r(r-w)^3)^2`, and satisfies every descent slice
  (D) identically in all 26 parameters;
- `w_old = w+r` maps that family onto the note's post-shift family exactly, with
  the stated parameter maps
  `(a,b,d,e,f,g,h) -> (a, b+2a, d-2, e+b+a, f+d-1, g+a, h)`,
  `W_new = W`, `Y_new = Y-rW`, `U_new = U+rK+r^3W`;
- the budgets `deg W<=4`, `deg Y<=5`, `deg U<=7` are preserved (the r^4 term of
  A0 cancels, and U_new has no r^8/r^9);
- both blocks of the parameter map are invertible (A-block triangular; the
  19x19 B-block has nonzero determinant), so the shift is a bijection on the
  26 parameters as claimed;
- the shift has unit Jacobian determinant and carries `-kappa w_old` to
  `-kappa(r+w)`.

The c, lambda_0 normalization (`mu nu = c`, `lambda_0 nu = mu`, scale by
`mu^-8`, `mu^-4n`) was checked by hand: it gives leading forms `H^2`, `H^n` with
`H = r(r-w)^3`, descent divisor `c(rw+1)`, and new scalar
`kappa mu^(1-8-4n) nu^2`, nonzero iff kappa is. PASS.

**On exhaustiveness of the pre-shift family.** The note imports it from
`chart-system-two-five-seven-certificates.md`. I did not leave it as an import:
section 6.3 below proves it here in both directions -- the general F with
`deg_w F <= 6`, `deg_r F_j <= 8-j`, the top form `H^2` and every descent slice
has exactly 26 free coefficients, and its w-adic square root is forced to be
exactly the supplied `A`, with `B = F-A^2` of the supplied shape. So the only
genuinely external inputs are the corner data themselves.

## 2. Lemma S (square leading face)  --  PASS, with one wording correction

### 2.1 The written proof, re-derived

Setting: weights `(a_w, b_w)` with `a_w > 0`, `b_w >= 0`, `D = a_w+3b_w`,
`r = s^a_w`, `w = s^b_w v`.

1. *`wt(F) = 2D` and `deg_v H = 6`, leading coefficient 1.* The coefficient of
   `r^2 w^6` in F is fixed at 1 and `wt(r^2w^6) = 2a_w+6b_w = 2D` identically, and
   `deg_w F = 6`, so no weight-2D monomial has v-degree above 6. Correct in every
   stratum, including `b_w = 0` (where `H = [r^2]F` as a polynomial in w).
2. *`wt(P_j) <= jD`.* `F = r^2w^6(1+u)` with `wt(u) <= 0` (this is exactly
   `wt(A)<=D`, `wt(B)<=2D`) and `deg_w u <= -1`, so `F^{j/2} = (-1)^j r^jw^{3j}
   sum_k binom(j/2,k)u^k` has every term of weight `<= jD`; the positive
   projection is a sub-sum of monomials, so it cannot raise the weight. Correct.
3. *`deg K = 3n`, `K != 0`.* `deg_w P_n <= 3n` and the `v^{3n}` coefficient of the
   weight-nD part is `(-1)^n`. The lower odd modes have weight `<= (n-2)D` and
   the `polynomial in F` part has degree `<= (n-1)/2` in F (forced by
   `deg_w G = 3n`), hence weight `<= (n-1)D`; both are `< nD`. Correct.
4. *The leading Jacobian.* With `d(r,w)/d(s,v) = a_w s^{a_w+b_w-1}`,
   `J_{r,w}(F_top,G_top) = (D/a_w) s^{(n+2)D-a_w-b_w}(2HK'-nH'K)`,
   and `wt(-kappa(r+w)) = max(a_w,b_w)`. I re-derived this by hand and confirmed
   the exponent. Correct.
5. *`K^2 = cH^n`, `c != 0`, n odd => H a square.* `(K^2/H^n)' = K H^{n-1}
   (2K'H-nKH')/H^{2n} = 0`; `K != 0` gives `c != 0`; `n mu` even with n odd gives
   `mu` even for every root multiplicity `mu` of H. Correct, and it genuinely
   covers every repeated-root and zero-coefficient stratum, because nothing is
   divided by a parameter.
6. *Cubic-square consequence.* "M negative monic cubic, `deg V <= 2`, `M^2+V` a
   square implies `V = 0`": verified symbolically (`review_oracle.py table`,
   check `cubic-square consequence`) -- the system `deg 5,4,3` of `Q^2-M^2` has
   the unique solution `Q = M`.

### 2.2 The 12-row table  --  PASS (101 checks, 0 failures)

`review_oracle.py table` rebuilds the post-shift 26-parameter family from the
note text and, row by row, in the order printed in section 4 of the note:

- computes `wt(A)` and `wt(B)` under the accumulated substitutions and checks
  `wt(A) <= D`, `wt(B) <= 2D` (Lemma S's hypotheses);
- checks `wt(F) = 2D`, `deg_v H = 6`, leading coefficient 1;
- checks the printed face `H(v)` exactly;
- checks the strict weight inequality `(n+2)D-a_w-b_w > max(a_w,b_w)` already at
  `n = 3`;
- checks that H becomes a square exactly when the listed coefficients vanish
  (and is *not* a square when the first of them is set to 1).

All 12 rows reproduce the note's table exactly:

| weights | D | wt(A) | wt(B) | 2D | H(v) | forced |
|---|---|---|---|---|---|---|
| (6,5) | 21 | 21 | 42 | 42 | v^6+U7 | U7 |
| (5,4) | 17 | 17 | 34 | 34 | v^6+Y5 v | Y5 |
| (4,3) | 13 | 13 | 26 | 26 | v^6+W4 v^2 | W4 |
| (3,2) | 9 | 9 | 18 | 18 | (-v^3+e)^2+U6 | U6 |
| (5,3) | 14 | 14 | 28 | 28 | v^6+Y4 v | Y4 |
| (2,1) | 5 | 5 | 10 | 10 | (-v^3+b v)^2+W3 v^2+U5 | W3, U5 |
| (5,2) | 11 | 11 | 22 | 22 | v^6+Y3 v | Y3 |
| (3,1) | 6 | 6 | 12 | 12 | (-v^3+f)^2+U4 | U4 |
| (4,1) | 7 | 7 | 14 | 14 | v^6+W2 v^2 | W2 |
| (5,1) | 8 | 8 | 16 | 16 | v^6+Y2 v | Y2 |
| (6,1) | 9 | 9 | 18 | 18 | v^6+U3 | U3 |
| (1,0) | 1 | 1 | 2 | 2 | M(v)^2+W1 v^2+(Y1-aW1)v+U2 | W1, Y1, U2 |

The row *order* is load-bearing and is correct: at (5,3) the hypothesis
`wt(B) <= 2D = 28` needs `U6 = 0` (otherwise `u6 r^6` has weight 30); at (2,1)
it needs `Y4 = 0` (`y4 r^5 w` would have weight 11 > 10) and `U6 = 0`; at (5,2)
it needs `W3 = U5 = 0`; at (4,1) it needs `U4 = 0`. Every one of these is
supplied by a strictly earlier row. PASS.

Final forced shape, verified symbolically:
`A = rM(w)+N(w)`, `M = -w^3+aw^2+dw+g`, `N = -w^2+aw+h`;
`B = rB1(w)+B0(w)`, `B1 = zw^2+(Y0-az)w+U1`, `B0 = zw+U0`; `W = z` constant;
`B1 = 0` forces `B = U0` constant. A and B are linear in r, so F is quadratic
in r. PASS.

**Wording correction (not a mathematical error).** The note's Lemma S says "the
top part of G is `s^{nD}K(v)`, with `deg K = 3n`". The bound `deg_w P_n <= 3n`
that makes this true is used but not stated in the lemma; it follows from
`F^{n/2} = (-1)^n r^n w^{3n}(1+O(w^{-1}))`. Recommend adding the half-sentence.

## 3. Lemma T (squarefree leading cubic excludes a nonconstant remainder)  --  PASS

### 3.1 Re-derivation

Hypotheses: `a_w, b_w > 0`; weight-D part of A is `s^D M(v)` with M a cubic with
three distinct roots (M is automatically negative monic, because `A_3 = -r` and
`wt(r w^3) = D`); B nonconstant with `wt(B) = L`, `0 < L < 2D`, weighted leading
part `s^L V(v)`, `deg V <= 2` (from `deg_w B <= 2` and `b_w > 0`), `V != 0`.
`n = 2h+1`, `k = h+1`, `q = kL-D`.

1. `F^{n/2} = sum_j binom(n/2,j)A^{n-2j}B^j`; terms `j <= h` are polynomials;
   term j has weight `nD - j(2D-L)`, strictly decreasing in j because `L < 2D`.
   So the tail's top weight is the `j = k` term's weight `q = kL-D`. Correct.
2. **The interchange.** I re-derived it independently, and tested it directly
   (`review_oracle.py interchange`: the weight-q part of the actual negative
   tail agrees with `binom(n/2,k)[V^k/M]_-` on ten coefficients, symbolically
   and at a numeric point, for `n = 3,5`): the weight-q component of
   `B^k/A` is forced to be `(weight-kL part of B^k) x (weight-(-D) part of 1/A)`,
   because `wt(1/A) <= -D` and `wt(B^k) <= kL`; and the weight-(-D) part of
   `1/A` is `s^{-D}/M(v)` -- writing `1/A = -1/(rw^3) sum_k u^k` with
   `u = A_rest/(rw^3)`, `wt(u) <= 0`, the weight-0 part of u is `(M+v^3)/v^3`,
   so `1 - u_0 = -M/v^3` and the weight-(-D) part of 1/A is exactly `1/(s^D M)`
   expanded at `v = infinity`. Hence the weight-q part of the tail is
   `binom(n/2,k) s^q [V^k/M]_- = binom(n/2,k) s^q R/M`, `R = rem_M(V^k)`.
   Both operations "keep a subset of monomials", so they commute; the only real
   content is that the top weight of the *tail* is still q, which needs
   `R != 0`, and that holds because M is squarefree of degree 3 and
   `0 != V` has degree `<= 2`. The note's justification ("finitely many binomial
   indices above any fixed weight because 2D-L>0") is the same argument. PASS.
3. **Lower odd modes.** `wt(N_j) <= k_j L - D` with `k_j <= k-1`, so
   `<= q - L < q`. No cancellation is possible at weight q. Correct.
   `J(F, E(F)) = 0` kills the retained even part. Correct.
4. **Formula (T).** With `wt(F) = 2D` and weight-2D part `M^2` (this is where
   `L < 2D` is used a second time),
   `J_{r,w}(F,N)_top = (2/a_w)s^{2D+q-a_w-b_w} M[D M rho' - q M' rho]` with
   `rho = binom(n/2,k)R/M`, and `M[DM rho' - qM'rho] = binom(n/2,k)
   [D M R' - (D+q)M'R]`, `D+q = kL`. So
   `J(F,G)_top = -(2/a_w)binom(n/2,k)s^{D+kL-a_w-b_w}[D M R' - kL M' R]`,
   exactly formula (T). Verified by hand and, independently of the note's
   formula, by direct differentiation (below).
5. **Nonvanishing.** `D M R' - kL M' R = -kL M' V^k (mod M)`; `M` squarefree
   gives `gcd(M,M') = 1`; `M | V^k` with M squarefree gives `M | V`; `deg V <= 2
   < 3` forces `V = 0`, contradiction. Correct, and it uses no genericity: only
   `V != 0` (i.e. B nonconstant) and M squarefree.
6. **Constant B.** `F = A^2+c` gives `P_j = sum_i binom(j/2,i)c^i A^{j-2i}`, a
   polynomial in A, so `J(F,G) = 2A J(A, poly(A)) = 0` and `kappa = 0`. Correct.

### 3.2 Independent computation  --  PASS (54 + 13 checks, 0 failures)

`review_oracle.py lemmaT` builds, at weights `(a_w,b_w) = (1,1)` (the smallest
weights at which *all four* coefficients of a general cubic and *all three* of a
general quadratic are representable, so the lemma is tested with a genuinely
general M, not only the three one-parameter cubics of the application),
`A = -rw^3+m2 r^2w^2+m1 r^3w+m0 r^4 + (lower-weight junk)`,
`B = q2 rw^2+q1 r^2w+q0 r^3 + (lower-weight junk)`,
then computes `J(F, P_n)` from scratch (own Laurent-tail recursion for
`F^{n/2}`, own residual-row formula) and extracts the weighted leading part.

Result: for `n = 3, 5` with `m_i, q_i` fully symbolic, and for `n = 3,5,7,9` at
three random rational points, the leading weight is `D+kL-a_w-b_w` and the
leading part equals formula (T) exactly, and (T) is nonzero. PASS.

`review_oracle.py congruence` verifies abstractly, for `k = 2..6` with M a
general cubic and V a general quadratic, that
`M(D M L' - q M' L) = D M R' - k l M' R` for `L = R/M`, that the bracket is
`-k l M' V^k` modulo M, and that it has degree `<= 4`. PASS.

### 3.3 The three weights: do they cover every configuration?  --  PASS

This is the question H1 singles out. The answer is **yes**, and for a reason
stronger than the note spells out: in each of the three Lemma-T uses the cubic
`M` is *not* general -- it is pinned by the support and by the previously forced
vanishings to a one-parameter family with exactly two strata, squarefree or
triple root, and the triple-root stratum *is* the zero stratum the chain
continues with. Explicitly (verified in `review_oracle.py table`):

| weights | D | weight-D part of A | strata |
|---|---|---|---|
| (3,2) | 9 | `-v^3+e` | `e != 0` squarefree (disc `-27e^2`); `e = 0` triple root |
| (2,1) | 5 | `-v^3+b v` | `b != 0` squarefree (disc `4b^3`); `b = 0` triple root |
| (3,1) | 6 | `-v^3+f` | `f != 0` squarefree; `f = 0` triple root |

At (3,2) only `r w^3` and `r^3` have weight 9; at (2,1) only `r w^3` and `r^2 w`
(after `e = 0`); at (3,1) only `r w^3` and `r^2` (after `b = 0`). There is no
"double root plus simple root" configuration to miss, and no zero-coefficient
stratum is discarded: the excluded branch is `e != 0` (resp. `b`, `f`), the
retained branch is the equation the chain then uses. So the coverage claim is
complete. The weight inequalities also hold with room to spare:

- (3,2): residual weight `4+kL`, `wt(r+w) = 3`, and `wt(B) <= 17 < 18 = 2D`;
- (2,1): residual weight `2+kL >= 4 > 2`, `wt(B) <= 9 < 10`;
- (3,1): residual weight `2+kL >= 4 > 3`, `wt(B) <= 11 < 12`.

All three `wt(B) < 2D` bounds depend on earlier rows of the table and were
confirmed. PASS.

**One genuine imprecision in the note's summary.** The abstract at the top says
"if the leading cubic of the root A in the relevant weight has three distinct
roots, the highest odd Magnus mode produces a nonzero Jacobian term that the
lower modes cannot cancel; applied at three weights this forces A to be linear
in r." Read literally this suggests the three weights exhaust the
configurations of a *general* cubic. They do not, and do not need to: what the
three weights exhaust is the *support-restricted* cubic at those weights. The
body of the note is correct; the abstract should say "at three weights, where
the leading cubic is squarefree exactly off one coefficient". Cosmetic.

## 4. The uniform reduction to F quadratic in r  --  PASS

Combining sections 2 and 3: `U7 = Y5 = W4 = U6 = 0` (Lemma S), `e = 0`
(Lemma T at (3,2)), `Y4 = 0`, `W3 = U5 = 0`, `b = 0` (Lemma T at (2,1)),
`Y3 = 0`, `U4 = 0`, `f = 0` (Lemma T at (3,1)), `W2 = Y2 = U3 = 0`,
`W1 = Y1 = U2 = 0` (Lemma S at (1,0)). All verified symbolically.

Result: `A = rM(w)+N(w)` with `M = -w^3+aw^2+dw+g`, `N = -w^2+aw+h`;
`B = rB1(w)+B0(w)` with `B1 = zw^2+(Y0-az)w+U1`, `B0 = zw+U0`; hence
`W = z` is constant and `F` is quadratic in r. The `z = 0` stratum, the
`B1 = 0` stratum (which gives constant B and `J = 0`) and every earlier zero
stratum are retained, with no division by a parameter anywhere.
Every one of the eleven forcings is an application of the *same* cubic-square
consequence, which is a statement about polynomials, not about generic points.
PASS.

### 4.1 The endgame in the square-root normal form  --  PARTIAL (a real finding)

H1 asks to "express the endgame in the square-root normal form
`F = (A - W/(2w))^2 + E`, `W` constant, `E_1 = 0`" of
`chart-polygon-consequences.md` section 8. I did this, and the answer is only
half what section 8 conjectures.

Verified identities (own computation):

- `F = (A - W/(2w))^2 + E`, `E = E_1 w + E_0 + W A_0 w^{-1} - (W^2/4)w^{-2}`,
  `E_1 = K + W A_2`, `E_0 = U + W A_1`, for the general m=2 family;
- **`E_1 = r Y` identically**, before and after the shift, simply because
  `K = rY - A_2 W`. So "`E_1 = 0`" is literally "`Y = 0`".

What the uniform proof delivers is:

- **`W = z` constant: YES**, this is exactly the `W4 = W3 = W2 = W1 = 0` column
  of the table, and it is a genuine uniform intermediate conclusion. That is
  half of conjecture (i) of section 8, proved for every odd n;
- **`E_1 = 0`: NO.** The table forces `Y5 = Y4 = Y3 = Y2 = Y1 = 0` but leaves
  `Y0` free, so after the reduction `E_1 = r Y0` with `Y0` unconstrained. `Y0`
  is still free when the pole comparison closes the argument (in the `n=5`,
  `b0=2` stratum it is pinned to `alpha z`, not to 0). Nor can a further shift
  `w -> w + mu r` repair this: such a shift sends `E_1` to `E_1 - mu r^2 W`, so
  with `W = z` and `Y = Y0` both constant it can only produce `r Y0 - mu r^2 z`,
  which vanishes identically only if `Y0 = 0` to begin with.

Consequently the uniform proof does **not** prove conjecture (i) of section 8 as
a mechanism; it replaces it. (Once the theorem is proved the system is empty, so
"`E_1 = 0`" then holds vacuously -- but that is bookkeeping, not the mechanism,
and the distinction matters for H2/H3, where the section-8 shape is being
proposed as the invariant to generalize.) The fixed-n certificates do reach
`E_1 = 0`, but in their own `v = w - L` coordinates with `L = r + a/3`, an
r-dependent shift the uniform proof never performs. **Recommendation:**
`chart-polygon-consequences.md` section 8 should record that `E_1 = r Y`, that
the uniform proof proves the `W`-constant half only, and that the `E_1 = 0`
half is coordinate-dependent -- otherwise H3 will look for an invariant that is
not there.

## 5. Rational completion, (Q), (O), the triple root, the pole comparison  --  PASS

### 5.1 The completion and (Q)

`s = Mr+T`, `T = N+B1/(2M)`, `D = B0-NB1/M-B1^2/(4M^2)` gives `F = s^2+D`
identically (verified). The chain rule gives `J_{r,w}(F,G) = M(2sG_w - D'G_s)`
(verified concretely on a generic instance; the note's abstract statement is
correct), and `-kappa(r+w)/M = -kappa s/M^2 + kappa(T/M^2 - w/M)`, which is (Q).
`G` has degree n in r with `[r^n]G = M^n` -- this is Lemma S at (1,0) again,
now with `H = M^2`, so `K^2 = cM^{2n}` and `K = M^n` by matching the leading
coefficient `(-1)^n`. Hence G is monic of degree n in s over `C(w)`. PASS.

### 5.2 Even and odd parts: exhaustiveness  --  PASS

The parity split of (Q) is legitimate (`D'` is even, the operator
`op = 2s d/dw - D' d/ds` flips parity, `-kappa s/M^2` is odd, `kappa(T/M^2-w/M)`
is even). I verified by coefficient induction, symbolically for `n = 3,5,7,9`,
that the coefficient of `s^j` in `op(G)` is `2g_{j-1}' - (j+1)D' g_{j+1}`, so:

- even part: downward induction determines `g_{n-1}, g_{n-3}, ...` up to one
  constant each; the homogeneous solutions are exactly the constant-coefficient
  polynomials in `F = s^2+D`; the last equation is `2g_0' - 2D'g_2 =
  -kappa/M^2`, i.e. `H0' = -kappa/(2M^2)` with `H0 = g_0 - sum c_j D^j` in
  `C(w)`. Exhaustive; dimension count `h+1` matches.
- odd part: the same induction gives the general solution
  `[F^{n/2}]_+ + sum_{j<h} delta_{2j+1}[F^{(2j+1)/2}]_+`, and the residual
  `s^0` equation is `-D' g_1 = kappa(T/M^2-w/M)` with
  `g_1 = R_h(D) = sum_j delta_{2j+1} binom(j+1/2,j)D^j`, leading coefficient
  `binom(n/2,h) != 0`. That is exactly (O). Exhaustive.

Both ansatz identities `op(H0+sum c_j F^j) = 2sH0'` and
`op(sum delta [F^{(2j+1)/2}]_+) = -D' R_h(D)` were verified symbolically for
`n = 3,5,7,9,11`, and every lower odd constant stays free. PASS.

### 5.3 Rational primitive forces a triple root  --  PASS

`H0 in C(w)` with `H0' = -kappa/(2M^2)` and `kappa != 0` forces every residue of
`1/M^2` to vanish. Verified:

- simple root alpha: residue `-M''(alpha)/M'(alpha)^3`; `M''` is a nonzero
  linear polynomial, so it cannot vanish at three distinct roots;
- double root alpha plus simple root beta: `M''(beta) = -4(beta-alpha) != 0`;
- triple root: `1/M^2 = (w-alpha)^{-6}` has the rational primitive
  `-(1/5)(w-alpha)^{-5}`.

So `M = -(w-alpha)^3`. All three root strata are exhausted. PASS.

### 5.4 Pole orders  --  PASS

With `v = w-alpha`, `b0 = ord_{v=0} B1 in {0,1,2}` and leading coefficient
`beta != 0`, I verified *exactly* (not by leading-order estimate):
`ord(D) = 6-2b0` with leading coefficient `-beta^2/4`; `ord(D') = 7-2b0`;
`ord(D' R_h(D)) = (n+1)(3-b0)+1` for `n = 3,5,7,9` and every `b0` (and for
`n = 11, 13` in `review_oracle.py bign`), with the lower `delta` terms retained
and symbolic; `ord(w/M - T/M^2) = 9-b0`.

The equality `(n+1)(3-b0)+1 = 9-b0` reduces to `n(3-b0) = 5`, whose only
solution with n odd `>= 3` and `b0 in {0,1,2}` is `(n,b0) = (5,2)` (checked over
all odd `n <= 1999` and by the arithmetic). At `n = 9` the pairs are
`(31,9),(21,8),(11,7)` as stated; at `n = 7` they are `(25,9),(17,8),(9,7)`,
which is exactly the `(2,7)` certificate's own endgame, so the uniform argument
**does reproduce** the audited `(2,7)` mechanism. At `n = 3` the pairs are
`(13,9),(9,8),(5,7)`, all unequal, so `(2,3)` is also covered (by a different
mechanism than the `3TT' = z` ODE of the `(2,3)` certificate -- the conclusion
agrees, the route does not, which is legitimate). PASS.

### 5.5 The sole equality case n=5, b0=2  --  PASS

Rebuilt from scratch: `B1 = zv^2` (so `Y0 = alpha z`, `U1 = alpha^2 z` are
forced, not assumed), `B0 = zv+C`, `N = -v^2+alpha v+H`,
`T = -v^2+alpha v+H-z/(2v)`, `D = d0+zH/v-z^2/(4v^2)` with `d0 = C+alpha z`.
Equation (O) divided by `-t^2` is exactly the note's displayed identity. Its
`t^5` coefficient gives `kappa = 15z^5/128`; the `t^4` coefficient then gives
`(15/32)z^5 H = 0`, so `H = 0`; the constant coefficient gives `kappa = 0`.
`delta_3` and `delta_1` are never restricted. In addition -- a check the note
does not do -- the ideal generated by *all six* `t`-coefficients together with
`z y = 1` has Groebner basis `[1]`, so the exclusion holds with no
saturation and no order-of-elimination assumption. PASS.

### 5.6 Independent direct replay of the endgame for n = 3, 5, 7, 9  --  PASS

`review_oracle.py replay` takes the post-table family in `v = w-alpha`
coordinates with `M = -v^3`, `N = -v^2+alpha v+H`, `B1 = zv^2+p1 v+p0`,
`B0 = zv+C` (all six parameters free), imposes (O) as a rational identity, and
for each of the three `b0` strata and each `n in {3,5,7,9}` computes a Groebner
basis of the v-coefficients together with `y * kappa * (leading B1 coefficient)
= 1`. All twelve bases are `[1]`; `review_oracle.py bign` adds `n = 11`, again
`[1]` in all three strata. This confirms the exclusion for n = 3, 5, 7
and 9 (and 11) -- including the exceptional `(5,2)` stratum -- by a route that
uses neither the pole-order count nor the note's hand elimination. PASS.

## 6. Reproducing the audited certificates, and n = 9  --  PASS

### 6.1 Consistency with (2,3), (2,5), (2,7)

- **(2,7).** The uniform endgame's pole pairs at `n = 7` are
  `(25,9), (17,8), (9,7)`, which is verbatim the mechanism recorded in the
  header of `chart-system-two-five-seven-certificates.md` ("25 versus 9,
  17 versus 8, or 9 versus 7"), including the route: leading-form square
  arguments force F quadratic in r with W constant, completing the square needs
  a rational primitive of `1/M^2`, hence a triple root, then pole orders. So the
  uniform proof *is* the (2,7) certificate generalized, and it reproduces it.
- **(2,3).** Pairs `(13,9), (9,8), (5,7)`; all unequal, so the uniform argument
  excludes n = 3. It does so by a different route than the audited (2,3)
  certificate (`R2 = R1 = 0`, then `3TT' = z` with no polynomial solution). The
  conclusions agree; the intermediate claim `W = z` constant agrees too. There
  is no inconsistency: the uniform proof does not transplant the n = 3 equations,
  and it explicitly says so.
- **(2,5).** Pairs `(19,9), (13,8), (7,7)`. The third is the equality case,
  handled by section 6 of the note (reviewed in 5.5 above). The audited (2,5)
  certificate's route
  (degree-one product TX plus a quadratic identity) is different; conclusions
  agree.
- **n=5 witness of `uniform-chart-reduction-and-n5-witness.md`.** See section 7.

### 6.2 Direct computation at n = 9  --  PASS, two independent routes

Route A (`review_oracle.py replay`): equation (O) on the post-table family with
`M = -v^3`, all six F-parameters and all `delta` constants free, `kappa` and the
leading `B1` coefficient inverted -- Groebner basis `[1]` for each of
`b0 = 0,1,2`.

Route B (`review_oracle.py direct9`): **no use of (Q) or (O) at all.** For
`alpha = 0` and the post-table family `A = r(-(w-alpha)^3) + N`,
`B = rB1 + B0` with `H, z, Y0, U1, U0` free, I compute the five residual rows
of `J(F, P_9 + lam_7 P_7 + lam_5 P_5 + lam_3 P_3 + lam_1 P_1)` directly from my
own Laurent-tail recursion, impose `J(F,G) = -kappa(r+w)` row by row, and
Groebner the resulting ideal together with `y kappa = 1`. Result `[1]`. The same
computation returns `[1]` at `n = 3, 5, 7` as well, and at `alpha = 1`
(`n = 3` confirmed; the remaining `alpha != 0` instances were still running at
the time of writing and are recorded in `direct9.log`).

Supporting checks (`review_oracle.py highrow`): the top Jacobian row of a
difference is `2r(k g_k - 3 r g_k') w^{k+5}`, whose rational kernel is
`c r^{k/3}`, rational exactly when `3 | k`; `J(F,P_n)` has w-degree at most 4
for `n = 1,3,5,7,9` on a concrete chart F; and the negative-tail recurrence
`N_{n+2} = {F N_n}_-` holds on five coefficients for the steps
`1->3, 3->5, 5->7, 7->9`. PASS.

### 6.3 Exhaustiveness of the imported m = 2 parameterization  --  PASS
(proved here, both directions, not merely imported)

`review_oracle.py exhaust` sets up the *general* F with `deg_w F <= 6`,
`deg_r F_j <= 8-j`, imposes the total-degree top form `H^2 = r^2(r-w)^6` and
every descent slice (weight `-h` slice divisible by `(t+1)^ceil(h/2)`), and
solves the resulting linear system. Two directions:

- **Count.** The solution space has exactly **26** free coefficients.
- **Converse (the direction that matters).** Taking the w-adic square root of
  the *general* solution -- `A2 = -F_5/(2r)`, `A1 = (A2^2-F_4)/(2r)`,
  `A0 = (2A2A1-F_3)/(2r)` -- all three come out **polynomial in r** (no `1/r`),
  with exactly the supplied shapes
  `A2 = 3r^2+ar-1`, `A1 = -3r^3+br^2+dr+a` (the same `a` in both, as the note
  has it), `A0 = r^4+er^3+fr^2+gr+h`; and `B = F-A^2` has w-degree at most 2
  with `W` polynomial of degree `<= 4`, `Y = (K+A_2W)/r` polynomial of degree
  `<= 5`, `U` of degree `<= 7`. The seven A-parameters are independent free
  coefficients.

So the supplied parameterization is exactly the solution set of the m=2 chart
conditions: **exhaustiveness is proved here, not imported**. The uniform proof's
only genuinely external inputs are the corner data themselves (see scope
caveats). 14 checks, 0 failures.

## 7. Hostile controls: does any step exclude something it should not?  --  PASS

For each control I checked (a) that it really has the property the repository
claims, and (b) exactly which hypothesis *used by the uniform proof* it fails.
`review_oracle.py controls` and `review_oracle.py named_controls`, 59 checks,
0 failures. Polynomial data for the (32,48) and extreme-row controls is taken
from the repository notes; every Jacobian, descent and weight computation is
this reviewer's own.

| control | property | which used hypothesis it fails |
|---|---|---|
| completion `f + alpha w` (`f = r^8`, `g = (4/3)r^9`) | `J = -(3/2)alpha^2 w`, `kappa != 0` | descent (weight `-1` slice `alpha` is not divisible by `t+1`), **and** `deg_w F = 1 != 6`, **and** the leading form `H^2` |
| max finite-row family, `N = 0..4` | exact determinant `-kappa(w + (N+3)(-1)^N r^{N+1}w^{N+2} + (N+2)r^{2N+2}w^{2N+3})` | `J != -kappa w` (defect at `w^{N+2}`), and `[r^7w]F = 0 != -6`, so the leading form `H^2` fails |
| (32,48) near-Keller | descends, has both GGV faces `H^2`, `H^3` | `J_{11} = 486 r^4 != 0`; `J` has w-degree 11 > 4, so the high-row normal form of section 1 is unavailable |
| extreme-row control (both roots of `6tau^2-5tau+324`) | rows 0 and 1 correct, top row vanishes at both roots | row 2 defect `36(9tau-5) != 0`, and `deg_w F = 3 != 6` |
| n=5 witness (`R2 = r^2`, `J = 5r^2/8`) | descends, has faces `H^2` and `H^5`, **all** positive w-rows vanish | `J != -kappa(r+w)`: the right side is `5r^2/8`, an *even* function of s of s-degree 2 after the completion, so the odd chain that produces (O) never arises |
| Jacobian-zero composition (`B` constant) | `J(F, P_n) = 0` for `n = 3,5,7,9` | `kappa = 0`; this is exactly the branch the proof separates out |
| automorphisms `P = x+y^n`, `Q = y+P^k` | `J = 1` | their `(4,-1)` top forms are not `x^m(xy^4-lambda_0)^{3m}`, so they are not in the chart family at all |

**The sharpest test is the n=5 witness**, because it satisfies every *structural*
hypothesis the uniform reduction uses (descent, support, both prescribed leading
faces, all positive w-rows zero) and yet has `R2 = r^2 != 0`. I checked
explicitly that the uniform argument does **not** exclude it:

- after the shift it is `A = -rw^3-w^2`, `B = rw+1/3`, i.e. all 26 parameters
  vanish except `Y0 = 1`, `U0 = 1/3`. Every conclusion of the Lemma S table
  (`U7 = Y5 = W4 = U6 = Y4 = W3 = U5 = Y3 = U4 = W2 = Y2 = U3 = W1 = Y1 = U2 = 0`,
  `e = b = f = 0`) is *already true* for it, so the table does not contradict it;
- it lies inside the post-table family with `M = -w^3` (triple root, `alpha=0`),
  `N = -w^2`, `B1 = w` (so `b0 = 1`), `B0 = 1/3`;
- the pole-order step would give the pair `(13,8)` at `n=5, b0=1` -- but it is
  never applied, because `M(2sG_w - D'G_s) = 5r^2/8` is an even RHS of
  s-degree 2, not `-kappa s/M^2 + kappa(T/M^2-w/M)`, so both the even and the
  odd chains are different equations. Verified symbolically.

So the proof survives the witness for the right reason: it genuinely uses rows 1
and 0 (the exact scalar right side), not only the vanishing of the positive
rows. This is also what makes it immune to the finite-row and near-Keller
controls. PASS.

## 8. Gaps in the write-up (none of them invalidates the proof)

All three are one-line repairs. I state them precisely because H1's exit
condition is "PROVED-HERE-scoped with a written controller review, or the exact
gap", and a promoted note should not leave a used-but-unstated step.

**G1 (used but unstated, load-bearing).** Lemma S concludes "the top part of G is
`s^{nD}K(v)` ... all lower odd modes and the retained even powers have lower
weight". The retained even part is `E(F)`, an *arbitrary* polynomial in F by
section 1. Its weight is `<= 2 deg(E) D`, which is `< nD` only if
`deg E <= (n-1)/2`. If `deg E` could be `>= (n+1)/2` its weight would be
`>= (n+1)D > nD` and it would dominate `P_n`, destroying the lemma.
*Repair:* insert "`deg_F E <= (n-1)/2`, because `deg_w F^i = 6i` and
`deg_w G = 3n` (corner theorem), and the top w-rows `r^{2i}w^{6i}` and
`(-r)^n w^{3n}` cannot cancel; equivalently `8i <= 4n` from the total degree."

**G2 (used but unstated, minor).** Lemma S uses `deg_v K <= 3n` to conclude
`deg K = 3n`. *Repair:* insert "`deg_w P_n <= 3n` because
`F^{n/2} = (-1)^n r^n w^{3n}(1+O(w^{-1}))`."

**G3 (abstract overclaims).** The mechanism summary says Lemma T is "applied at
three weights" and that this covers the configurations of "the leading cubic".
As written it invites the reading that three weights exhaust the strata of a
general cubic. They do not. What is true, and what the body actually proves, is
that at each of the three weights the support forces the leading cubic into a
*one-parameter* family with only two strata, squarefree and triple root, and the
triple-root stratum is exactly the branch the chain continues on. *Repair:*
replace "applied at three weights this forces A to be linear in r" by
"applied at three weights, where the support leaves a one-parameter leading
cubic that is squarefree exactly off its zero stratum, this forces A to be
linear in r".

Two further remarks that are not gaps but should be recorded:

**R1.** The note claims in section 7 that "it does not infer that four positive
rows alone suffice". That is correct and essential: Lemma S and Lemma T both
compare the weighted leading residual with `wt(-kappa(r+w)) = max(a_w,b_w)`,
which is a statement about rows 1 and 0 as well. Any future restatement of
Lemma S/T must keep the exact right side, or the n=5 witness refutes it.

**R2.** H1 asks for the endgame in the square-root normal form. Section 4.1
above carries this out: the note proves the `W`-constant half of conjecture (i)
of `chart-polygon-consequences.md` section 8 uniformly in n, but **not** the
`E_1 = 0` half -- `E_1 = rY` identically and `Y0` stays free to the end. The
comparison is absent from the note and should be added *with this correction*,
because section 8 currently advertises "W constant and `E_1 = 0`" as the shape
to generalize to `m >= 3` (H2/H3).

## 9. Bookkeeping and checker findings

**B1 (FAIL, non-mathematical).** The note says the checker was "copied verbatim"
with SHA256 `e4ed02ca...`. The file on disk has SHA256 `d4655091...`; commits
`bce202a` and `a6b0cd9` edited it after the note was written. The edits are
import/alias plumbing only, but the frozen-digest claim is false as it stands.
Repair: update the digest, or add a "post-freeze edits" line naming the two
commits.

**B2 (FAIL against `AGENTS.md`'s "every checker has an independent oracle").**
`check_uniform_two_n_emptiness.py` begins `import
solve_chart_system_two_five_seven as old` and reuses `old.A`, `old.B`,
`old.jac`, `old.tails`, `old.check_coordinate_changes`,
`old.quadratic_r_pole_certificate`. It is a *consistency* checker against the
earlier lane, not an independent oracle. `review_oracle.py` in this directory is
one; it shares no code with either script.

**B3 (coverage gap in the supplied checker, not in the proof).** The uniform
pole-order step is the only place where the checker's coverage is thinner than
the claim. `verify_uniform_suffix` checks the *integer arithmetic*
`(left == right) == (n == 5 and order == 2)` only for `n in {3,5,7,9}`, and the
*exact* pole orders only through
`old.quadratic_r_pole_certificate()`, whose printed output is the n=7
specialization ("POLE CONTRADICTION ... 25 versus 9 / 17 versus 8 / 9 versus 7"
and "PROVED (2,7) reduced-system contradiction"). Nothing in the supplied
checker verifies the *exact* pole orders of `D' R_h(D)` and of
`w/M - T/M^2` for general n and general `b0`. `review_oracle.py poles` does
(symbolically, `n = 3,5,7,9`, all `b0`, with every `delta` retained), plus the
arithmetic for all odd `n <= 1999`, and `review_oracle.py replay` confirms the
conclusion by Groebner for `n = 3,5,7,9` in all three strata. The claim stands;
the checker should be extended.

## 10. Per-claim verdict table

| # | Claim (note section) | Verdict | Evidence |
|---|---|---|---|
| C1 | Normalization `c = lambda_0 = 1` by `mu nu = c`, `lambda_0 nu = mu`; new scalar `kappa mu^{1-8-4n} nu^2 != 0` (s.1) | PASS | hand re-derivation |
| C2 | `w_old = w+r` is a bijection on the 26 parameters, preserves all budgets, unit determinant, right side becomes `-kappa(r+w)` (s.1) | PASS | `oracle shift`, 17 checks |
| C3 | The 26-parameter family is the *complete* solution set of the m=2 chart conditions | PASS (**proved here**, both directions) | `oracle exhaust`: exactly 26 free coefficients, and the w-adic square root of the general solution is forced to the supplied `A`, `B` with all budgets |
| C4 | High-row normal form `G = P_n + sum lambda_j P_j` mod poly in F, incl. the constant row (s.1) | PASS | hand proof + `oracle highrow` (kernel operator, `deg_w J(F,P_n) <= 4`, tail recurrence 1->3->5->7->9) |
| C5 | Lemma S: `wt(P_j) <= jD`, `deg K = 3n`, leading Jacobian, `K^2 = cH^n`, n odd => H a square (s.2) | PASS (with G1, G2 unstated) | hand re-derivation; `oracle table` |
| C6 | Cubic-square consequence: `M^2+V` square, `deg V <= 2` => `V = 0` (s.2) | PASS | `oracle table` (unique solution `Q = M`) |
| C7 | The 12-row table: every face, every weight hypothesis, every forced coefficient (s.4) | PASS | `oracle table`, 101 checks |
| C8 | Lemma T: the interchange of weighted leading part and negative-w projection (s.3) | PASS | hand re-derivation (weight-q part of `B^k/A` is a single product; weight-`-D` part of `1/A` is `s^{-D}/M`); `oracle interchange` (10 tail coefficients, symbolic and numeric) and `oracle lemmaT` by direct differentiation |
| C9 | Lemma T: formula (T) `-(2/a_w)binom(n/2,k)s^{D+kL-a_w-b_w}[D M R' - kL M' R]` (s.3) | PASS | `oracle lemmaT`: symbolic for general cubic M and general quadratic V at `n = 3,5`; three random points at `n = 3,5,7,9` |
| C10 | Lemma T: `gcd(M,M') = 1`, M squarefree, `deg V <= 2` => bracket `!= 0` (s.3) | PASS | `oracle congruence`, `k = 2..6` |
| C11 | The three weights cover every configuration incl. repeated roots and zero strata (s.4) | PASS (abstract overclaims, G3) | `oracle table`: each leading cubic is one-parameter with exactly two strata |
| C12 | Constant B gives `J = 0` (s.3) | PASS | `oracle controls`, `n = 3,5,7,9` |
| C13 | Uniform reduction: `A = rM+N`, `B = rB1+B0`, `W = z` constant, F quadratic in r (s.4) | PASS | `oracle table` |
| C14 | Completion `s = Mr+T`, `F = s^2+D`, and (Q) (s.5) | PASS | `oracle completion` |
| C15 | `[r^n]G = M^n`, G monic of degree n in s (s.5) | PASS | Lemma S at (1,0) with `H = M^2`; leading coefficient `(-1)^n` matches |
| C16 | Even/odd split, exhaustiveness, `H0' = -kappa/(2M^2)` and (O) with `R_h` (s.5) | PASS | `oracle completion`: ansatz identities `n = 3..11` plus the full coefficient induction `n = 3..9` |
| C17 | Rational primitive of `1/M^2` forces a triple root; all three root strata (s.5) | PASS | `oracle poles` |
| C18 | Pole orders `(n+1)(3-b0)+1` and `9-b0`, exact, with nonzero leading coefficients (s.5) | PASS | `oracle poles`, exact orders for `n = 3,5,7,9` (and 11, 13) and every `b0` |
| C19 | Equality only at `n = 5, b0 = 2` for odd `n >= 3` (s.5) | PASS | `n(3-b0) = 5`; checked for all odd `n <= 1999` |
| C20 | The `n = 5, b0 = 2` endgame: `kappa = 15z^5/128`, then `H = 0`, then `kappa = 0` (s.6) | PASS | `oracle poles`; strengthened: the ideal of all six t-coefficients with `z` inverted is `[1]` |
| C21 | Agreement with the audited `(2,3)`, `(2,5)`, `(2,7)` certificates | PASS | `n = 7` reproduces the (2,7) mechanism verbatim; `n = 3,5` agree in conclusion by a different route, as the note says |
| C22 | n = 9 | PASS | two independent routes: `oracle replay` ((O), all `b0`) and `oracle direct9` (residual rows, no (Q)/(O) at all); `oracle bign` extends the (O) route to n = 11 and the exact pole orders to n = 13 |
| C23 | No hostile control is wrongly excluded | PASS | `oracle controls` + `oracle named_controls`, 59 checks |
| C24 | Endgame expressed in the square-root normal form (H1's explicit ask) | **PARTIAL** | `oracle sqrtnf`: `W` constant is proved uniformly, but `E_1 = rY` identically and `Y0` stays free, so the `E_1 = 0` half of conjecture (i) of `chart-polygon-consequences.md` s.8 is *not* established (section 4.1) |
| B1 | "checker copied verbatim, SHA256 e4ed02ca..." | **FAIL** (bookkeeping) | on-disk SHA256 is `d4655091...`; edited by `bce202a`, `a6b0cd9` |
| B2 | The supplied checker is an independent oracle | **FAIL** (process) | it imports `solve_chart_system_two_five_seven` |
| B3 | The supplied checker covers the uniform pole step | **FAIL** (coverage) | only integer arithmetic for `n in {3,5,7,9}` plus the n=7 specialization |

## 11. Scope caveats

1. **What is proved.** Emptiness, with `kappa != 0`, of the *finite d=4 literal
   chart system at m=2, alpha=1*, over C, for every odd `n >= 3`: that is, of
   the system with `F,G in C[r,w]`, `deg F = 8`, `deg G = 4n`, leading forms
   `H^2`, `H^n` for `H = r(r-lambda_0 w)^3`, `deg_w F = 6`, `deg_w G = 3n`,
   forced top slices, descent (D), and `J(F,G) = -kappa w`. This is the (32,16n)
   chart family and nothing else. It is **not** JC2, **not** B>20 (which needs
   the bridge lemma R6 *and* general m), and says nothing about `m >= 3` or
   `alpha > 1`.
2. **Inputs not audited here.** The corner data -- total degrees, the leading
   forms `H^2`, `H^n`, `deg_w F = 6`, `deg_w G = 3n`, the top rows, the row
   degree bounds -- come from `chart-polygon-consequences.md` and the GGV corner
   theorem at their recorded status (QUOTED-CHECKED / d=4 corner PROVED HERE).
   Descent (D) is the audited descent theorem. I used them as hypotheses; I did
   not re-audit them. Everything *downstream* of them, including the 26-parameter
   family, I re-derived.
   **The proof leans on `deg_w G = 3n` in two places (G1, G2) where the note does
   not say so.** If the corner theorem is ever weakened to a bound on the total
   degree only, G1's repair via `8i <= 4n` still works, but the dependency must
   be written down.
3. **n odd is exactly coprimality with m = 2**, so "all odd `n >= 3`" is the full
   coprime range at `m = 2`; `n = 1` is outside the statement.
4. **Characteristic zero** is used throughout (binomial coefficients `binom(n/2,k)`
   and `binom(j+1/2,j)` in denominators, division by 2, 4, `a_w`, residues).
5. **Finite computation vs. universal proof.** The universal quantifier over n is
   carried entirely by the written weight, squarefree-root, residue and
   pole-order arguments (C5-C10, C17-C19). Every computation in the note and in
   this review is a check of a fixed identity or a fixed `n`; none of them is the
   proof of the uniform statement. That division of labour is correctly drawn in
   the note and I found no place where a finite check is doing universal work.

## 12. First invalid step

**None found.** I looked specifically at the six places where an error of this
kind usually hides, and each survives:

1. *A genericity assumption inside Lemma T.* There is none. The only nonzero
   quantities divided by or asserted nonzero are `a_w`, `k`, `L`, the binomial
   `binom(n/2,k)`, and `V`; `V != 0` is exactly "B nonconstant", whose complement
   is handled separately (constant B gives `J = 0`). The squarefree hypothesis
   enters only through `gcd(M,M') = 1` and `M | V^k => M | V`, both valid for
   every squarefree cubic.
2. *A repeated-root stratum dropped by the three weights.* None is dropped: at
   each of the three weights the support pins the leading cubic to a
   one-parameter family whose only degeneration is the triple root, and that is
   the branch the chain continues on.
3. *The interchange of weighted leading part and negative-w projection.* Valid,
   and for a concrete reason: the weight-q component of `B^k/A` is forced to be
   the single product `(weight-kL part of B^k) x (weight-(-D) part of 1/A)`,
   and the second factor is exactly `s^{-D}/M(v)` as a series at `v = infinity`;
   no infinite rearrangement across weights occurs. Confirmed independently
   twice: directly on ten tail coefficients (`oracle interchange`) and by
   differentiation at four values of n (`oracle lemmaT`).
4. *Non-exhaustive solution of the even/odd system.* The coefficient induction
   is exhaustive; I verified the induction's recursion symbolically, and the
   dimension counts (h+1 even constants, h odd constants plus the monic top)
   match the claimed solution spaces.
5. *A step that also kills a legitimate control.* No. The decisive test, the n=5
   witness, passes every conclusion of the Lemma S table and lies inside the
   post-table family with a triple root; it is not excluded, because its right
   side is `5r^2/8`, so the (Q)/(O) chain is a different pair of equations.
6. *Finite computation standing in for the universal quantifier.* No. The
   uniformity is carried by weight and pole arithmetic; the computations check
   fixed identities.

## 13. Overall verdict

**PASS, at the stated scope, with three write-up repairs, one normal-form
correction, and three bookkeeping repairs required before promotion. No invalid
step was found.**

Mathematically I could not break the argument, and I re-derived every step
independently of the supplied scripts. The two new lemmas are correct, the
"three weights" coverage claim is correct (for a better reason than the abstract
gives), the uniform reduction to `F` quadratic in `r` is correct, the rational
completion and the residue argument forcing a triple root are correct, the pole
comparison is correct and exact, and the sole equality case `n = 5, b0 = 2` is
excluded with no saturation (I strengthened it to a Groebner basis `[1]` over
all six t-coefficients). The argument reproduces the audited `(2,7)` mechanism
verbatim and agrees in conclusion with `(2,3)` and `(2,5)`; `n = 9` is confirmed
by two independent routes, one of which uses neither (Q) nor (O). No named
hostile control is wrongly excluded, and the n=5 witness is retained for exactly
the right reason.

Recommended status: **PROVED HERE, scoped** -- "the finite d=4 literal-chart
system at `m = 2`, `alpha = 1`, `c, lambda_0 != 0` has no solution with
`kappa != 0` for any odd `n >= 3`" -- conditional on the corner data of
`chart-polygon-consequences.md` / GGV at their recorded status, which this review
did not re-audit. PLAN R5 can move from "AUTHOR PROOF under controller review"
to "PROVED HERE (audited), m = 2, all odd n" once:

- **P1** the three write-up repairs G1, G2, G3 of section 8 are made (G1 is
  load-bearing and must be written down);
- **P2** the frozen-digest line B1 is corrected;
- **P3** `check_uniform_two_n_emptiness.py` is either made import-free or is
  accompanied by an independent oracle (this directory's `review_oracle.py`
  qualifies), and its uniform pole step is extended beyond the n=7
  specialization (B3);
- **P4** the note records the comparison with the square-root normal form
  `F = (A-W/(2w))^2+E` of `chart-polygon-consequences.md` section 8, which H1
  explicitly asks for -- *including* the correction of section 4.1 above: the
  proof establishes "W constant" but not "`E_1 = 0`" (`E_1 = rY` identically,
  and `Y0` is free throughout). `chart-polygon-consequences.md` section 8 should
  be amended too, since H2/H3 are being pointed at that shape.

This is half of the first milestone. `B > 20` still needs H2 (general `m`) and
the bridge lemma R6; JC2 remains OPEN, and nothing here changes that.

## 14. How to replay this review

```
cd <this directory>
python3 -B review_oracle.py shift table congruence completion poles sqrtnf \
        interchange bign replay controls named_controls highrow exhaust \
        lemmaT direct9
```
Sections `lemmaT`, `direct9`, `exhaust`, `replay` and `congruence` are the slow
ones (minutes to tens of minutes each); the logs produced during this review are
`lemmaT.log`, `direct9.log`, `exhaust.log`, `replay.log`, `controls.log`,
`highrow.log`, `cong.log`, `interchange.log`, `n11.log` in the same directory.
Every check is an exact symbolic identity, a degree/weight assertion, an exact
pole order, or a Groebner basis over Q; nothing is numerical or sampled except
the three random rational specializations in `lemmaT` and the one numeric point
in `interchange`, both of which only supplement fully symbolic cases.

## 15. Totals

Independent oracle `review_oracle.py` (no import of any supplied script),
SymPy 1.14.0, all checks exact over Q:

| section | what | checks | failures |
|---|---|---|---|
| `shift` (S1) | normalization, pre/post-shift bijection, budgets, descent | 17 | 0 |
| `table` (S2) | Lemma S, cubic-square consequence, all 12 rows, forced shape | 101 | 0 |
| `lemmaT` (S3) | formula (T) by direct differentiation, general M and V | 54 | 0 |
| `congruence` (S3c) | `gcd(M,M')=1` step: 15 bracket identities/congruences `k=2..6`, 6 squarefree/gcd checks, 10 radical-membership tests | 31 | 0 |
| `completion` (S4) | square completion, (Q), even/odd exhaustion, (O) | 31 | 0 |
| `poles` (S5) | residues, triple root, exact pole orders, n=5 endgame, Groebner | 36 | 0 |
| `replay` (S6) | (O) Groebner `[1]`, `n = 3,5,7,9`, all three `b0` | 12 | 0 |
| `controls` (S7) | completion / max / n=5 witness / composition / automorphisms | 47 | 0 |
| `highrow` (S9) | kernel operator, `deg_w J(F,P_n) <= 4`, tail recurrence to n=9 | 33 | 0 |
| `direct9` (S10) | residual rows directly, Groebner `[1]`: `alpha=0`, `n=3,5,7,9`; `alpha=1`, `n=3` | 5 | 0 |
| `named_controls` (S11) | (32,48) near-Keller, extreme-row control | 12 | 0 |
| `exhaust` (S8) | chart conditions leave exactly 26 free F coefficients, and their w-adic square root is forced to the supplied A, B | 14 | 0 |
| `sqrtnf` (S12) | square-root normal form, `E_1 = rY` | 5 | 0 |
| `interchange` (S13) | weighted-leading vs. negative-w projection, 10 tail coefficients, symbolic and numeric, `n = 3,5` | 8 | 0 |
| `bign` (S14) | exact pole orders at `n = 11, 13`; (O) Groebner `[1]` at `n = 11`, all `b0` | 9 | 0 |
| **total** | | **415** | **0** |

Supplied checker `check_uniform_two_n_emptiness.py`: `ALL CANDIDATE CHECKS PASS
164` (reproduced here).

One supplementary run was still executing when this review was finalized and is
not counted above, and it is not load-bearing: the remaining `alpha != 0`
instances of `direct9`. `alpha` is symbolic in the `replay` route, so these only
re-confirm at particular `alpha` what is already established symbolically and at
`alpha = 0`. Its partial log is `direct9.log` in this directory.

Note on `congruence`: its first run counted 41 checks, of which 20 were a
disjunctive Groebner test and a placeholder. Those 20 are replaced in the
delivered oracle by 10 explicit radical-membership tests -- with the cubic's
parameter inverted, the bracket's coefficient ideal contains a power of each
coefficient of V, so its only zero is `V = 0` -- and the rerun (31 checks,
`cong.log`) passes for `k = 2..6` on both cubics. The 31 are what the table
above reports.

## 16. Summary of required actions

| id | severity | action |
|---|---|---|
| G1 | **must fix before promotion** | state `deg_F E <= (n-1)/2` in Lemma S, with its one-line proof from `deg_w G = 3n` |
| G2 | should fix | state `deg_w P_n <= 3n` in Lemma S |
| G3 | should fix | correct the abstract's "three weights" sentence |
| C24 | **should fix** | section 8 of `chart-polygon-consequences.md` and the H1 exit note: the proof gives "W constant" but not "`E_1 = 0`"; `E_1 = rY` identically |
| B1 | must fix | correct the frozen checker digest / record the two post-freeze commits |
| B2 | must fix | supply an independent oracle for the checker (or de-import it) |
| B3 | should fix | extend the checker's uniform pole step beyond the n=7 specialization |

None of these changes the mathematical verdict.

## 17. Post-review integration note (added after the verdict, read-only observation)

While this file was being finalized, the controller lane picked up an **earlier
snapshot** of it and of the oracle into the working tree of
`/home/ert/proj/jc2` (uncommitted at the time of writing) as

- `research/general-pq-carry-20260911/controller-uniform/review-uniform-two-n-opus.md`
  (SHA256 `5dac17b4...`),
- `research/general-pq-carry-20260911/controller-uniform/review_oracle_uniform_two_n_opus.py`
  (SHA256 `c3df06c8...`),

and applied all of G1, G2, G3, C24, B1, B2, B3 as addenda to
`uniform-two-n-emptiness-author-proof.md`, promoting it to PROVED HERE at the
stated scope, plus the C24 correction to
`chart-polygon-consequences.md` section 8. I did not write any of that; this
review changed nothing in the repository (`git status` shows no edit of mine,
and no git command run here changed state).

**The copies are stale in two respects, and should be refreshed from this
directory before the wave is committed:**

1. the copied text says "397-check oracle"; the final oracle has **415** checks
   (sections `interchange` (S13) and `bign` (S14) were added, and `exhaust` grew
   from 3 to 14 checks);
2. more importantly, claim **C3 was upgraded after the snapshot**. The earlier
   version said only that the chart conditions leave 26 free coefficients; the
   final version proves the *converse* as well -- the w-adic square root of the
   general solution is forced to be exactly the supplied `A`, with
   `A2 = 3r^2+ar-1`, `A1 = -3r^3+br^2+dr+a` (shared `a`),
   `A0 = r^4+er^3+fr^2+gr+h` all polynomial in r, and `B = F-A^2` of the
   supplied shape with `deg W <= 4`, `deg Y <= 5`, `deg U <= 7`. So
   exhaustiveness of the m=2 parameterization is **proved here**, not imported,
   and the note's dependency on
   `chart-system-two-five-seven-certificates.md` for that one point can be
   dropped.

Canonical, final versions: `review.md` (SHA256 of this file changes with this
paragraph) and `review_oracle.py` in
`/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-review-H1/`.
