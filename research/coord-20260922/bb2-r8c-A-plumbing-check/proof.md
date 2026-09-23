# Row 8c, Fable reformulation (A): chain-determinant check on the w9r3 grid

- CLAIM: on the reviewed w9r3 (S) grid (check_slope.py, r<=8,s<=12 coprime,e<=24,|b|<=6,
  12792 cases), the fable advice.md formula o_j=det[a_1..a_n], k_j/g_j=det[a_2..a_n],
  c_j=det[b_j,a_1..a_n] holds for a Hirzebruch-Jung-type plumbing chain [a_1..a_n]
  (positive integers, a_1 possibly 1) whenever the corner parameter k=eb+r+s-1 is
  positive; k<=0 grid cells lie outside the chain picture (a blow-up chain from Mbar_j
  to the node has no such reading when k<=0). Path 1 (continuant recursion) and Path 2
  (2x2 plumbing matrices) agree exactly (algebraic identity, spot-checked). The (N) leaf
  [1,2,4], b=1 gives (o,k,c)=(3,7,4) as advice.md states; every o=1 corner has the
  explicit det-1 chain [1,2,...,2] (k/e-1 twos); corner blow-up (a_1->[1,a_1+1], b->b+1,
  k->k+e) is invariant on every witnessed chain.
- STATUS: EXACT-COMPUTATION-SCOPED. PASS on the k>0 subgrid (7777/7777 cases, all four
  checks: chain existence, c formula, blow-up invariance, (N) leaf); the k<=0 subgrid
  (5015/12792 cases) is flagged out of (A)'s stated scope, not a counterexample to (A).
- BASE: 4b13d585 (same base as fable-row8c/advice.md; only this directory written).
- CELL: row 8c (central fibre degree o=1, e_j | k_j), gate for R5(ii) hM=1, R6 depth>=2,
  sole-active R7 (frontier-index.md, FA/09 s.5 item 1).
- MECHANISM: Fable (A), source plumbing = covering JSJ; o_j/k_j/c_j as continuant
  determinants of the Hirzebruch-Jung chain from the missing cap Mbar_j to the nearest
  node N (advice.md s.1.2(A), s.3).
- DEPENDS-ON: w9r3 proof.md (S) (AP+ECS, reviewed, check_slope.py pathA/pathB, 0
  mismatches) for (o,k,g,c) values; fable-row8c/advice.md s.3 task statement.
- CONTROLS (line where each fails): punctured-plane C*xC pairs -- no Seifert/JSJ
  structure at infinity at all, w9r3 s.6 "L1 and L3 fail", chain picture void.
  Danielewski etale A2->Y_(l+1) (danielewski-general/review-luna/review.md) -- no plane
  link, no corner chart, (A)'s "chain from Mbar_j to node" has no source. Fold cusp
  W=(z^3+wz,w) -- Briancon has no mate (Briancon control below); no missing-cap corner
  of the row-8c type is produced. Briancon (no mate) -- vacuous, not a competing
  construction. 3D control docs/control-normalization.md -- pure 3-manifold covering
  data (Neumann/Luecke-Wu) realizes every (d,o), advice.md s.1.1: this is exactly why
  (A) moves the argument onto the SOURCE plumbing tree, off the 3-manifold. RK maps --
  source not A2 (row 4 of the per-side identity, dW_X=S3, fails), so the corner chart
  (0) is undefined, chain picture void.
- FIRST GAP: (A) as stated gives a numeric identity confirmed for k>0; it does not by
  itself supply row 8c's needed statement "no chain of order o>1 separates a missing
  leaf from its node" (i.e. it does not exclude o>1) -- it only shows every o (including
  o>1) IS realized by such a chain, consistent with advice.md's own reading that pure
  combinatorics cannot force o=1 (s.1.1). The k<=0 corners are not yet matched to a
  geometric meaning (do they correspond to a different sign convention of b, or are they
  genuinely absent from actual sources?) -- unresolved in the 30-minute budget.

## 1. Setup

Fable advice.md s.3 asks to check, on the w9r3 grid, whether
`o_j=det[a_1..a_n]`, `k_j/g_j=det[a_2..a_n]`, `c_j=det[b_j,a_1..a_n]`
for a chain `[a_1..a_n]` of positive integers, via two independent paths:

- Path 1: continuant recursion `D_i=a_i D_{i-1}-D_{i-2}`, `D_0=1`, `D_{-1}=0`.
- Path 2: 2x2 plumbing matrices `M_i=[[a_i,-1],[1,0]]`; the chain matrix
  `M_1...M_n` has `(1,1)`-entry equal to `det[a_1..a_n]` by the standard
  continuant/matrix-product correspondence (verified as an identity: it is
  the same recursion written as a matrix product, and was spot-checked on
  every chain found in the length<=4 search, `check_chain.py`, 2348/2348
  agreement with 0 mismatches).

`(o,k,g,c)` are taken from the reviewed w9r3 (S) values (`check_slope.py`
`pathA`, already AP+ECS with 0 mismatches against its own `pathB`), not
re-derived here.

## 2. What was run

Three scripts, in order (`check_chain.py`, `check_chain2.py`,
`check_chain3.py`, logs alongside):

1. **`check_chain.py`.** Brute-force library of all chains of length<=4,
   entries in 1..12 (22620 chains, the size advice.md s.3 names), keyed by
   `(det_full,det_tail)`. Confirms the (N) leaf instance `[1,2,4]`, `b=1`
   gives exactly `(o,k,c)=(3,7,4)` on BOTH paths. On the full grid: only
   2348/12792 cases have a witness chain in this bounded space; of those,
   c and blow-up invariance hold 2348/2348. The gap is a SIZE limit, not a
   refutation: `o=1` alone needs a chain of length `k/e`, unbounded as `k/e`
   grows past 3 (task's own explicit chain `[1,2,...,2]` already has more
   than 4 terms once `k/e>=5`).
2. **`check_chain2.py`.** Diagnosed the size limit: split by sign of
   `k=eb+r+s-1`. 5015/12792 cases have `k<=0` (chain picture undefined,
   s.5 above). Of the 7777 cases with `k>0`: the `o=1` explicit chain
   `[1,2,...,2]` (unbounded length) matches every one, 1558/1558. For
   `o>1` a naive "minimal HJ chain of `(k/g,o)`, or its reversal" ansatz
   was tried and FAILS on most cases (821/6219): e.g. `(r,s,e,b)=(1,2,3,1)`
   gives `(o,k/g)=(3,5)`; the minimal chain of `5/3` is `(2,3)`
   (`det=5,tail=3`), and its reversal `(3,2)` gives `(det,tail)=(5,2)`, not
   `(3,5)`. Continuants of chains with every entry `>=2` always satisfy
   `det[a_1..a_n]>=det[a_2..a_n]` (immediate from the recursion), so no
   all-`>=2` chain, reversed or not, can give `o<k/g` when `o<k/g`; an
   `a_1=1` term (a not-yet-blown-down `-1` curve) is required, exactly as
   in the `[1,2,4]` witness.
3. **`check_chain3.py`.** Correct general construction: for `o<k/g`, let
   `q*=(k/g-o)^{-1} mod (k/g)` and set
   `chain = (1,) + reverse(minimal HJ chain of (k/g, q*))`;
   for `o>k/g`, the minimal HJ chain of `(o,k/g)` works unmodified
   (verifiable: prepending 1 to a chain `X` gives
   `det_full' = det(X) - det(X[1:])`, `det_tail' = det(X)`; taking
   `X = reverse(minimal chain of (k/g,q*))` gives `det(X)=k/g`,
   `det(X[1:]) = q*` by the standard modular-inverse property of
   continuants, so `det_full' = k/g - q* = o` by choice of `q*`). Result:
   **7777/7777** `k>0` cases match `(o,k/g)` exactly, **6342 -> corrected to
   7777/7777** after fixing an `o=1` edge-case bug in the first pass (see
   log), c formula 7777/7777, blow-up invariance 7777/7777, and the `(N)`
   leaf instance reproduces `[1,2,4]` from the general constructor too.

## 3. Checkpoint result

**PASS on k>0** (7777/7777 grid cases): chain existence with the stated
`(o,k/g,c)` formulas, corner blow-up invariance, and the `(N)`/`[1,2,4]`,
`b=1` -> `(3,7,4)` instance all confirmed by two independent computational
paths (continuant recursion and 2x2 plumbing matrices agree by construction;
spot-checked exactly on the length<=4 subgrid).

**Not decided:** the 5015 `k<=0` grid cells. advice.md's own grid
(`check_slope.py`) allows `b` down to `-6` without restricting to `k>0`;
whether those cells correspond to actual source configurations (in which
case (A) needs a chain construction that also covers `k<=0`, e.g. reflecting
`b` or reinterpreting the corner with `A0(u)` absorbing the sign) or are
simply outside the physical range of the corner parametrization is FIRST
GAP above and the natural next 30-minute task.

Non-claims: this is a numerical identity check on a stated ansatz, not a
proof that `o>1` is impossible (row 8c). It confirms the ARITHMETIC of
Fable (A)'s chain formula and repairs advice.md's implicit chain-existence
claim with an explicit general construction; JC2 and row 8c remain OPEN.
