# Independent Luna Low proof audit: longer reduced words at D0

**VERDICT: PASS WITH SCOPE.** I found no invalid bridge in the stated D0 exclusion for reduced alternating Jung words of syllable length at least three.

## Frozen input audit

- Base commit: `8c323cc2c1ef730da32a274d1510796bc0b1d03d` (present).
- Candidate `result.md` SHA-256: `8f9298d8dd4c47271bc703b7662910195ccbdbd5117d326690eaafed257b9374` (matches `freeze.json`).
- `candidate.patch` SHA-256 and `worktree_patch_sha256`: `862f2a186b1bb7e49c8c468f2845d1ebf76f6a97264757209da9937a38cc6f25` (both match the file and manifest).
- All 12 pinned input hashes in `freeze.json` match the files at the frozen base commit, including both reviewed length-three controls, their review files and manifests, `PLAN.md`, and `docs/proof-graph.yaml`.
- The current working copies of `PLAN.md` and `docs/proof-graph.yaml` have advanced since the frozen base; I used their pinned base versions to audit this packet's claimed provenance and checked the current graph separately for scope. The graph still describes only the two reviewed length-three results and leaves longer words open.

## Claim reconstructed

At the literal generic D0 valuation, `v(x)=-2`, `v(y)=3`, and nonzero complex constants have value zero. The claim concerns only reduced alternating words in `Aff *_S E`, with every affine syllable outside `S` (lower-left coefficient `C != 0`) and every triangular syllable nonlinear. The required ordered mark has `v(XY)=1`.

For the rightmost three factors, the two possible patterns are exactly the reviewed `E-A-E` and `A-E-A` controls. In the first pattern, the inner triangular factor gives `v(x_1)=-2` and `v(y_1)>=0`; the affine lower-left term forces `v(y_0)=-2`; and the outer degree-`d` polynomial uniquely gives the output pair `(-2d,-2)`. In the second pattern, the inner affine gives `v(y_1)=-2` and `v(x_1)>=-2`; the middle triangular factor gives `(-2d,-2)`; and the outer affine gives either `(-2d,-2d)` or `(-2,-2d)`, according to whether its top-left coefficient is nonzero. These are the exact control formulas and cover arbitrary translations and determinant-compatible zero top-left cases.

For continuation, suppose a current pair has `v(X)=r < v(Y)=s < 0`. An outer affine with `C != 0` has second-coordinate value `r`; its first-coordinate value is `r` if `A != 0`, and `s` if `A=0` (then invertibility forces `B != 0`). No cancellation is possible at these unique minimum terms, and constants have value zero. Thus the output is `(r,r)` or `(s,r)`. An outer triangular map following either pair has second-coordinate value `r`; its degree-`e` term in the first coordinate has value `e*r`, strictly below both the prior first-coordinate value and `r`. Hence it gives `(e*r,r)` and returns to strict ordering. In the exceptional reversed `A-E-A` seed pair `(-2,-2d)`, the next triangular map also has degree term `-2de`, strictly below the old first-coordinate value `-2`; it yields `(-2de,-2d)` and enters that same induction.

Every terminal pair in these blocks has both coordinate valuations negative. Its product valuation, their sum, is therefore negative. For an affine continuation from an ordered pair the sum is `2r` or `r+s`; for a triangular continuation it is `(e+1)r`. Neither can equal the required `1`.

## Audit fields

- **First bad bridge:** None found. The induction hypotheses are maintained: triangular steps restore `v(X)<v(Y)<0`, while affine steps yield equality or reverse that order; the next triangular step handles either outcome.
- **Surviving suffix:** The full stated exclusion survives: every reduced alternating word with at least three syllables and the specified nonlinear/outside-`S` syllables has `v(X)<0`, `v(Y)<0`, and `v(XY)<0` at this literal D0 chart.
- **Nonclaims:** No conclusion for syllable lengths one or two, words with syllables in `S` that should first be reduced/combined, other D0 charts or marks, the full marked stabilizer, a terminating all-word normalization, an actual Keller-source normalization, or JC2.
- **Dependencies:** The length-three seeds are covered by `one-affine-factor/result.md` and its reviewed control, and `aff-tri-aff/result.md` and its reviewed control. Their formulas apply to the respective rightmost seed patterns; the longer-word result adds the separate valuation induction above.

This is an independent scoped review only. It does not change the graph or queue state and does not promote the candidate.
