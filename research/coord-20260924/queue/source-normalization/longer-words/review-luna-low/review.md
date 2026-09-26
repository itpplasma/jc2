# Independent Luna Low proof audit: longer reduced words at D0

**VERDICT: PASS.** No unsupported bridge found in the stated scope.

## Frozen input and evidence

- Base commit: `8c323cc2c1ef730da32a274d1510796bc0b1d03d` (commit object present).
- Candidate `result.md` SHA-256: `8f9298d8dd4c47271bc703b7662910195ccbdbd5117d326690eaafed257b9374`.
- `candidate.patch` and `worktree_patch_sha256`: `862f2a186b1bb7e49c8c468f2845d1ebf76f6a97264757209da9937a38cc6f25`.
- All 12 pinned inputs match their `git show <base>:path` bytes. The patch adds exactly the 145 lines of `result.md`; a unified-patch dry run succeeds.
- The two seed proofs and reviews are exactly the frozen `E-A-E` and `A-E-A` packets named in the manifest; their hashes match at the base.

## Review route

Fresh independent Luna Low agent review; no model wrapper or additional agents used.

## Reviewed scope

For the literal chart `t=xy`, `rho=x^3*y^2`, `x=rho/t^2`, `y=t^3/rho` over `C`, the ordered D0 mark requires `v(XY)=1`. The claim covers reduced alternating words of length at least three in `Aff *_S E`, with every affine syllable outside `S` and every triangular syllable nonlinear. It concludes `v(X)<0`, `v(Y)<0`, and `v(XY)<0`. No Keller-source transfer is asserted.

## Evidence

The subgroup convention agrees with Jung–van der Kulk: `E={(a*x+p(y),b*y+c): a,b != 0}`, `S=Aff intersect E`, and an affine map is outside `S` exactly when its lower-left coefficient `C` is nonzero. Nonlinear `E` syllables have `deg(p)>=2`.

For a current pair with `v(X)=r<v(Y)=s<0`, an outer affine syllable gives second-coordinate value `r` because `C*X` uniquely dominates. If its top-left coefficient `A` is nonzero, the first value is `r`; if `A=0`, invertibility gives `-BC != 0`, so `B*Y` uniquely gives first value `s`. Translations have value zero and cannot cancel these poles.

For either affine output `(r,r)` or `(s,r)`, an outer triangular syllable of degree `d>=2` has second value `r`. The leading term of `p(Y)` has value `d*r`, strictly below the first-coordinate value and `r`; lower powers, the linear `a*X` term, and translations all have larger value. The result is `(d*r,r)`, again strictly ordered and negative.

The rightmost three factors are exactly `E-A-E` or `A-E-A`. The first frozen seed gives `(-2d,-2)`; if followed by an affine step, its two outcomes are `(-2d,-2d)` and `(-2,-2d)`, and the next triangular step in either case gives `(-2de,-2d)`. The second seed gives `(-2d,-2d)` or `(-2,-2d)`; its next outer triangular step likewise gives `(-2de,-2d)`. Thus no affine recurrence is applied directly to an equal-valued pair: the A-E-A seed is followed by E, which restores strict inequality. The reviewed seed hypotheses match the present syllables exactly. Induction then alternates the two updates.

At every stopping point the sum is negative: the length-three seed sums are negative; after an affine update the sum is `2r` or `r+s`; after a triangular update it is `(d+1)r`. Since `X,Y` are nonzero coordinate functions of an automorphism, `v(XY)=v(X)+v(Y)<0`, excluding the required value `1`. This includes all terminal parities and arbitrary translations.

## Audit fields

- **First bad bridge:** none.
- **Replacement argument:** none needed.
- **Conditional suffix that survives:** the full stated D0 exclusion for the reduced family of syllable length at least three.
- **Unnecessary dependencies:** none material; after the two reviewed seed blocks, the extension is the direct valuation recurrence.
- **Nonclaims:** length-one or length-two words, any larger stabilizer classification, other chart marks, source normalization, and JC2.
- **Reopening condition:** any extension to length one/two, a different valuation chart or mark, or factor classes beyond the specified reduced `Aff *_S E` family requires its own audit.
