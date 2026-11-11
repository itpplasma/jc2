# Independent review: section 7a of `attempt.md` (Proposition E and its Corollary)

2026-11-11. Proof audit of the section "7a. Outside the unit disc: one parity,
and a lower bound" of [`attempt.md`](attempt.md), in the working copy on top of
`fdded8339` (SHA256 of the file
`6fc207593a382f8160dbbe2327c142a6a2ed68c6d36023971545f47784814628`). Reviewed:
section 7a. Of the earlier sections, (AS) was re-derived from (III), and the
standard facts (F1)-(F5) on Gauss norms were used as stated, not re-proved;
nothing else in sections 2-6 is reviewed. The reviewer had no part in writing
the section.

Notation of the section: `k1 = K - 1`, `Y = U - 1`, `W = (1 + theta) Y`,
`y, w, kappa1` their Gauss norms at radius rho, d = deg U. `2^Q` denotes the
value group of C_2. The marks grade the mathematics, not the sentence: INVALID
means a result or step fails and no repair is known; REPAIR means the text is
wrong or incomplete as written, the fix is given here, and the result stands;
PASS means correct as written.

```text
AUDIT KIND: proof
VERDICT: REPAIR. Nothing is INVALID. Proposition E, its consequences at
  radius 1, the Corollary and the identity of "What this does not give" are
  correct. Three places in the proof need a fix (R1-R3) and one line of the
  data check is wrong for 12 of the 28 solutions of degree 5 (R4).
FIRST PLACE THAT NEEDS A FIX: the clause "the dominant part of a product is
  the product of the dominant parts" in the opening paragraph, used in (b)
  and (c). False as written, true for reductions (R1).
WHAT SURVIVES: every statement of the section.
NOT NEEDED: steps (a), (b) need neither reductions nor parity (R2). The last
  sentence of the Corollary needs neither Proposition E nor d odd (see there).
LIMITS: tested on the solutions of degree <= 5 only; the number 28 of
  solutions of degree 5 is not certified here; zero counts are read off Newton
  polygons, no root of U was located independently.
```

Recommended way to apply the fixes: replace (a), (b) by the first item of R2,
which holds for every real rho > 1 and makes R3 and the part of R1 about (b)
unnecessary; keep (c), (d) for rho in `2^Q` in the wording of R1; add the
second item of R2 for the other radii.

## Findings, in the order of the text

**R1. REPAIR.** Opening paragraph: "after rescaling it reduces to a nonzero
polynomial over k, and the dominant part of a product is the product of the
dominant parts"; used in (b) ("the dominant part of the right side is the
product of the dominant parts of Y and W") and in (c) ("the dominant part of
the left side is that of `k1^2`").

The second clause is false as written. If k1 has two dominant indices i < j,
the product of the dominant part of k1 with itself contains `2 k_i k_j r^(i+j)`,
of norm `kappa1^2 / 2`, which is not in the dominant part of `k1^2`. This
happens for the solutions of degree 3 at rho = sqrt 2 (i = 1, j = 2). In the
same way the dominant part of `k1^2 + k1 - r` and that of `k1^2` have the same
indices but not the same coefficients.

What is true and is all the proof uses: for rho in `2^Q` take lambda with
`|lambda| = rho` and, for each polynomial f, a constant `c_f` with
`|c_f| = ||f||_rho`, and let fb be the reduction of `f(lambda t) / c_f`. The
exponents occurring in fb are exactly the dominant indices of f, and by (F1),
(F5) the reduction of `f h` is `fb hb` (with `c_fh = c_f c_h`). Then (b) reads:
by (a), `y > 1`, so `1 + Y` reduces to Yb, and the reduction of
`(2/3)(1 + Y) W` is a nonzero constant times `Yb Wb`, which is divisible by
`t^2`. And (c) reads: `kb^2 = s Yb Wb`, with kb the reduction of k1 and s the
reduction of `2 c_Y c_W / (3 c_k1^2)`, a unit by part 1. The parity facts used
afterwards are correct: `kb^2` has even exponents only; if `Yb_e != 0` then
`w = y` and `Wb = (1 + theta) Yb = Yb_e`; `k[t]` has no zero divisors, so
`Yb_o Yb_e = 0` forces `Yb_o = 0` and `Yb_o Wb_e = 0` forces `Wb_e = 0`.

**R2. REPAIR.** "*Proof.* Fix rho > 1." The reduction needs lambda with
`|lambda| = rho` (hypothesis of (F5)), so the proof as written covers rho in
`2^Q` only, while the Proposition is stated for every real rho > 1 and its
strict inequalities do not pass to limits. Fix:

- Part 1, for every real rho > 1, without reduction. `k1^2` has no term in
  r, so the coefficient of r in (AS) is `k_1 - 1 = (4/3) u_1`. Assume
  `kappa1^2 <= rho`. Then `|k_1| rho <= kappa1 < rho`, so `|k_1 - 1| = 1` and
  `|u_1| = 4`; hence `y >= 4 rho`, `w >= |2 u_1| rho = 2 rho`, and
  `(2/3)(1 + Y) W` has norm at least `4 rho^2`, while `k1^2 + k1 - r` has
  norm at most rho. So `kappa1^2 > rho`. Then `k1^2 + k1 - r` has norm
  `kappa1^2 > 1`, which excludes `y <= 1` (norm of `(2/3)(1 + Y) W` at most
  1/2) and gives `kappa1^2 = y w / 2`. This replaces (a) and (b).
- Parts 2 and 3 for rho not in `2^Q`. Two monomials of equal norm at radius
  rho force a power of rho, hence rho, into `2^Q`. So Y and W each have a
  single dominant index at such a rho, the same on a neighbourhood, and the
  neighbourhood contains radii in `2^Q`, where (c) and (d) apply: the index of
  Y has the parity of d, and for d odd the index of W is odd. This gives parts
  2 and 3 at rho; for even j, `|y_j| rho^j = |W_j| rho^j < w` because j is not
  the dominant index of W. The jump radii used at the end of (c) lie in `2^Q`.

**R3. REPAIR.** Step (a): "they are `k1^2 - r` (if kappa1^2 = rho) or `- r`
alone". The case `kappa1^2 > rho` is missing. There `kappa1 > 1`, the term
`k1^2` alone has maximal norm, and `k1^2 + k1 - r` has norm `kappa1^2 > 1/2`,
a contradiction. With this line the case list of (a) is complete; (b) and (c)
list all cases (`kappa1 <= sqrt rho < rho` in (b), `kappa1^2 > kappa1` in
(c)).

**Steps (c), (d) and the passage to radius 1: PASS** (for rho in `2^Q`, read
with R1). At a jump radius the old and the new index are the smallest and the
largest dominant index, both dominant, so the parity is constant on rho > 1
and equals that of d. For d odd, `w <= y/2` because the norm of W is attained
at an odd j, where `|1 + j| <= 1/2`; `kappa1^2 = y w / 2 <= y^2 / 4` and
`y > 2 sqrt rho` follow. The statements at radius 1 are weak inequalities and
follow from the continuity (F4).

**R4. REPAIR.** "Check against section 6 ... 1 -> 3 -> 5 (d = 5)". This holds
for the 16 solutions of the first row of degree 5. For the other 12 the
dominant index jumps from 1 directly to 5, at `rho = 2^9` (row with
`v(u_5) = 35`) and at `rho = 2^5` (row with `v(u_5) = 19`); index 3 is never
dominant. The rest of the paragraph is correct.

**Corollary: PASS.** The count is the right one for the open disc: the number
of zeros in `|r| < rho`, with multiplicity, is the smallest dominant index
((F3) states only the closed disc, with the largest; the open-disc form should
be added there). It may be read off Y because `||Y||_1 >= 2 > 1` makes the
index 0 non-dominant for `U = 1 + Y`. No even index is dominant at radius 1:
part 3 gives `|y_j| rho^j < w <= y/2` for rho > 1, hence `|y_j| <= ||Y||_1 / 2`
in the limit. If the smallest dominant index is 1, then
`|U'(0)| = |u_1| = ||Y||_1 >= 2`. The next sentence ("So for odd d Conjecture
C follows from ...") follows. The reference to Theorem C after it lies outside
the reviewed scope.

Not needed for that last implication: any polynomial U with `U(0) = 1` and
exactly one zero z in the open unit disc has `U'(0) = - sum 1/z_i` over its
zeros, hence `|U'(0)| = 1/|z| > 1`, for every d and without (III). What
Proposition E adds for d odd is that the number of zeros in the open unit disc
is odd, so the only alternative to one zero is three or more, and the bound
`|U'(0)| >= 2`.

**"What this does not give": PASS.** The identity is
`k1 + k1^2 - r = (k1 - X)(1 + k1 + X)` with `r = X + X^2`. The series is
`X = sum_(n >= 1) (-1)^(n-1) C_(n-1) r^n` with Catalan numbers `C_n`; its
coefficients are integers, odd exactly for n a power of 2, so X converges
exactly on the open unit disc and reduces to `t + t^2 + t^4 + ...`. If
`||k1||_1 = 1`, then `|k1(r)| <= |r| < 1` and `|X(r)| <= |r| < 1` on the open
disc (no constant terms), so `|1 + k1 + X| = 1` there and the second factor has
no zero. A power series with integral coefficients whose first coefficient of
absolute value 1 has index j has j zeros in the open unit disc, which gives
the stated count (with multiplicity). The hypothesis is not automatic: the two
solutions of degree 4 in the second row of the table have `||K - 1||_1 = 2`.
The example of section 5 solves its reduced equation (checked by hand:
`Kb^2 + Kb + t = t^8 + t^10 + t^20 = Ub t^5`) and is consistent with the
identity: `Kb - 1` first differs from `t + t^2 + t^4 + ...` at index 8, and the
smallest exponents of Ub and of the reduction `Pb + Ub_1 = t^5` of W are 3
and 5.

## Computations

Script [`review_7a_check.py`](review_7a_check.py), output
[`review_7a_check.log`](review_7a_check.log); a few seconds, no failure.

- All polynomial solutions of (III) of exact degree d = 1, ..., 5 were
  computed from the coefficient equations: 2, 2, 4, 10, 28 solutions. Every
  solution was substituted back into (III) exactly. The count is certified by a
  Groebner basis for d <= 4; for d = 5 it is the count returned by msolve.
  In degree 1 the equations are `3 (k_1 - 1) = 4 u_1`, `3 k_1^2 = 4 u_1^2`,
  with the two solutions `u_1 = -3 (1 + h)`, `k_1 = -(3 + 4 h)`, `h^2 = 3/4`;
  the script confirms this form.
- The 2-adic valuations of all `u_j`, `k_j` were computed per solution, in two
  independent ways for d <= 4 (agreeing) and in one way for d = 5. They
  reproduce the table of section 6 row by row, including the pairing of the
  `v(u)` rows with the `v(k)` rows and the multiplicities.
- On every solution, parts 1-3 of Proposition E were checked for all rho > 1
  (the logarithms of the Gauss norms are piecewise linear in log rho; every
  linear piece was checked exactly), then the bounds at rho = 1, the Corollary
  for d = 1, 3, 5, and the zero count of the identity wherever
  `||K - 1||_1 = 1`. All hold. Three altered valuation profiles are rejected by
  the same checks.
- The identity `(k1 - X)(1 + 2X + k1 - X) = (2/3) U W` was checked as a power
  series modulo `r^24` on all solutions of degree <= 4.
- Not done: degree 6. The valuations of its solutions could not be computed
  within two minutes, and the log contains nothing for it.
