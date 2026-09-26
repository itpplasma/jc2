# Independent review: q>1 beta admission after exact-J residue

25 September 2026. **VERDICT: PASS WITH SCOPE.** The frozen argument is correct as a necessary-condition result for an already admitted q>1 chart. Its profile witnesses are not actual Keller-source constructions or exclusions.

## Freeze verification

The candidate and candidate-patch hashes, all nine listed input hashes, and the PDF hash recompute exactly from `freeze.json`. `HEAD` equals the frozen base `bb3bd1a3ab9a2deb78917c37715110999ae7828f`. The patch adds only `result.md`. No candidate or authoritative state was changed.

## Reconstruction in dependency order

1. **Admitted chart and field scope.** Under the stated BGV adapter hypotheses, the retained Kummer chart has `x=w^q=u^-q`, `y=w^-n(c-beta(w))`, `n=q+e`, and `q>1`. Since `w,y` are algebraically independent, `[C(w,y):C(w^q,y)]=q`; `C(u,c)=C(w,y)` is the cover field, distinct from the source field. The packet keeps that distinction. The cited prior q>1 review checks BGV Theorem 11.2(1),(3.a),(3.c), including normal (not necessarily smooth) `V`, under exactly the connected affine normal surface/open A2/irreducible reduced A1 boundary/characteristic-zero assumptions stated here.

2. **Exact-J residue.** The exact-J adapter applies after separable extension to the common chart field. `A dB` is regular at `u=0`; an exact Laurent differential has zero `u^-1 du` coefficient. In `x dy`, only the beta term of index `e=n-q` contributes to that coefficient, which is `-q b_e`. Thus `b_e=0`. This does not descend or identify the cover with the source field.

3. **Interior support.** The cited q>1 chart adapter supplies a nonzero `b_k` for some `1<=k<n`; it is a chart-admission consequence, and its cover-coordinate reductio is not used as a source-coordinate normalization. Combining it with `b_e=0` gives nonempty interior support avoiding `e`.

4. **Stabilizer arithmetic.** Let `g=gcd(q,{n-k : b_k != 0})`, using all nonzero beta coefficients as stated. Reviewed generic normal etaleness gives `gcd(g,n)=1`; as `g|q` and `n=q+e`, this is equivalent to `gcd(g,e)=1`. The reviewed exact-chart-J invariant-monomial argument gives `e>=g+1` only for `g>1`. Hence the boxed criterion is a necessary conjunction of these reviewed inputs; it asserts no sufficiency.

5. **Small cells.** For `(q,e)=(2,1)`, `n=3`, residue kills `b_1` and interior support forces `b_2!=0`; then `n-2=1`, so `g=1` even after adjoining any higher support. For `(2,2)`, `n=4`, residue kills `b_2`; interior support forces `b_1` or `b_3`, each giving an odd `n-k` and therefore `g=1`, regardless of higher coefficients. The displayed monomial profiles meet these conditions. The marked action scales each coefficient below `n` by a nonzero scalar, so the cited invariant zero patterns also justify the stated failure to normalize `w^2` or a `b_3`-supported chart to `w`.

6. **Marked beta action.** The frozen reviewed formula
`beta_new(W)=alpha^n d beta(W/alpha)-W^n h(W^q/a)`
(with `alpha^q=a`) has shear image exactly `W^n C[W^q]`; for `j<n`, `b_j` maps to `d alpha^(n-j)b_j`. Thus all low-degree zero patterns, including `b_e=0`, are invariant. A pair-specific literal target-ring stabilizer only restricts this marked group. No arbitrary tail deletion or unmarked automorphism classification is claimed.

7. **General profile witnesses.** If `e>1`, `beta=w` has `S_int={1}`, avoids `e`, and `g=gcd(q,e-1)`. Then `gcd(g,e)=1`, and if `g>1`, divisibility `g|e-1` yields `e>=g+1`. If `e=1`, `beta=w^2` has interior degree 2 since `q+1>2`, avoids index 1, and `g=gcd(q,q-1)=1`. These are valid witnesses for the displayed beta/stabilizer/exact-J necessary conditions for all parameter pairs. The `q=4,e=3` example has `g=2`, `gcd(2,3)=1`, and `3=2+1`, so it also checks the claim that nontrivial stabilizer is not eliminated by these conditions.

8. **Source limitation.** The candidate explicitly retains the all-coefficient source/chart intersection predicates and exact Jacobian as outstanding admission checks. It does not infer that any witness profile realizes `P,Q`, nor does it infer that no such pair exists. No source exclusion follows.

## Required record

VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: frozen support/gcd arithmetic; q=2 examples; all-q/e profile witnesses; marked beta action and low-index invariance; cited BGV, stabilizer, and beta-residue inputs at the stated conditional scope.
FIRST BAD BRIDGE: none within the stated admitted-chart and marked-action scope.
EVIDENCE: exact recomputation of frozen hashes; direct gcd/support arithmetic above; cited independent reviews of exact-J residue, q>1 BGV chart/stabilizer constraints, and marked beta orbit; BGV Theorem 11.2(1),(3.a),(3.c), printed pp. 52–54 as recorded in the frozen inputs.
REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: all stated profile compatibility and marked-orbit consequences conditional on the reviewed admitted-chart hypotheses.
UNNECESSARY DEPENDENCIES: local BGV PDF reread; its exact theorem scope was already fixed in the hashed, independently reviewed q>1 input. No other listed input is unnecessary to its corresponding claim.
NON-CLAIMS: profile examples are not actual Keller pairs; no source-class q>1 exclusion, source-ring equality, chart selection, or W16 promotion.
REOPENING CONDITION: changed cited input/freeze, changed chart or marked-action hypotheses, or any attempted upgrade of the profile witnesses to actual source realizability/exclusion.
