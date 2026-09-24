# Independent Luna review: reduced Jung words of length at most two

**VERDICT: PASS WITH SCOPE.** I find no invalid bridge in the coefficient-complete classification of reduced Jung words of syllable length at most two satisfying the literal D0 test.

## Frozen input and dependencies

- Base commit: `6b873915d00f6c70edf8d09a14684ee74e97df5c` (checked out).
- Candidate `result.md` SHA-256: `9455f3cfd22595623308d884231443a1d6449b779e09208d24d8a13511ce7c35` (matches).
- Candidate patch SHA-256: `b8744764553a51397ca061d3774fcd95671136def1bf0313ecc00016ccec9302` (matches `candidate.patch` and the manifest's worktree patch digest). The patch adds only `result.md`.
- All 20 paths and SHA-256 values in `freeze.json` match the current files, including the exact chart proof, prior scoped results and reviews, controls, and context files.

I reconstructed the short-word claim from the displayed valuation data and Jung amalgam forms. The longer-word and length-three packets provide provenance and scope context; this verdict does not use their conclusions to infer the short-word classification.

## Independent reconstruction

At the generic D0 point, `v(x)=-2`, `v(y)=3`, and a nonzero complex constant has value zero. Distinct minimum valuations cannot cancel. Invertibility of an affine map is used throughout.

For an affine map `(X,Y)=(Ax+By+u,Cx+Dy+w)`, if `A,C` are both nonzero, both coordinates have value `-2`, so the product has value `-4`. If `C!=0,A=0`, then `B!=0`: `X=By+u` has value `3` precisely for `u=0`, and otherwise value zero; `Y` has value `-2`. This yields the survivor `A=0,u=0`, with product value `1`. If `C=0`, invertibility gives `A,D!=0`; `X` has value `-2`, while `Y=Dy+w` has value `3` precisely for `w=0`, otherwise zero. This gives exactly the other survivor, `C=0,w=0`. These cases exhaust the affine coefficients, including their translations.

For a triangular map `(ax+p(y),by+c)`, every polynomial term in `p(y)` has value at least zero, so the `ax` term uniquely forces `v(X)=-2`. The second coordinate has value zero for `c!=0` and value three for `c=0`. Thus exactly `c=0` preserves the mark, including affine triangular maps in the overlap subgroup `S`.

A reduced word of length two must have one nonlinear triangular syllable and one affine syllable outside `S`; the latter condition is exactly `C!=0` in its affine matrix.

For `alpha o beta`, write `beta=(ax+p(y),by+c)` with `deg(p)>=2`. The inner coordinates have values `-2` and either zero or three. The outer affine second coordinate has a unique pole term `C(ax+p(y))`, hence value `-2`. If its `A` is nonzero, the first coordinate also has value `-2`, excluding the mark. If `A=0`, invertibility gives `B!=0`, and the first coordinate is `B(by+c)+u`; its value is three exactly when `Bc+u=0`, and zero otherwise. Thus the sole survivor condition is `A=0,u=-Bc`, and its product value is `3+(-2)=1`. All other outer translations are covered.

For `beta o alpha`, the inner affine second coordinate has value `-2` because `C!=0`; the first coordinate has value at least `-2`, including `A=0` and any cancellation of its finite terms. If `d=deg(p)>=2`, the leading term of `p(y_0)` has value `-2d`, strictly below both lower polynomial terms and `a x_0` (whose value is at least `-2`). It therefore uniquely determines `v(X)=-2d`; `v(Y)=-2`. The product value `-2d-2` is negative and cannot be one. This also verifies that no translation or lower coefficient can restore the mark.

The amalgam accounting is exhaustive: a reduced two-syllable word alternates representatives outside `S`, and the only such factors are the two stated orientations. Affine or triangular maps in `S` belong to the one-syllable overlap classification; adjacent same-factor or `S` syllables are first combined/absorbed in reduced form. The identity is length zero.

## Audit fields

- **First bad bridge:** None in the stated classification.
- **Reviewed scope:** Complete list of reduced Jung words of syllable length at most two satisfying `v(XY)=1` at the literal generic D0 valuation in the displayed chart: affine `C=0,w=0`; affine `C!=0,A=0,u=0`; triangular `c=0`; and reduced `alpha o beta` with outer affine `A=0,u=-Bc`. The affine triangular overlap is counted consistently. Every reduced `beta o alpha` word fails.
- **Conditional suffix:** The D0 classification stands as stated. Each surviving family must still be checked against retained residue, E/M, and other global marks before any full-stabilizer inference.
- **Nonclaims:** No full marked-stabilizer theorem; no preservation of other marks; no terminating source normalization or decreasing invariant; no construction or normalization of a particular Keller source; no JC2 conclusion. The result does not classify words longer than two syllables or transformations outside the reduced Jung framework.
- **Reopening condition:** A change to the chart, the ordered condition `v(XY)=1`, the coefficient field, or the reduced-word hypotheses requires a new scoped audit.
