# Independent Luna audit: q=2 intersection and B2 bridge

**Disposition: PASS WITH SCOPE.** The frozen packet proves the exact intersection and abstract Poisson surface identification for the specified conditional chart. It does not admit the chart or rule out arbitrary bracket-one pairs.

## Freeze and provenance

The frozen base and current HEAD are both `117ed60745402fe6964669866bd2287c9da192d9`. The result and candidate patch hashes reproduce the values in `freeze.json`. All eight listed input hashes also match their current files. The four q=2 family/all-row inputs are uncommitted and absent at the base commit; their individual hashes pin the reviewed contents. The four Danielewski/crosswalk inputs are present at the base and match there. The independent Luna reviewer and this audit found no hash mismatch.

## Exact intersection

Put `Z=XY^2` and `B=X(Z-1)`. For a weight `n=2a-j`, the chart expansion of `X^aY^j` contributes `c^ell w^(n-2ell)` with coefficient given by the Taylor coefficient of `C_n(z-1)`. Distinct weights have distinct powers of `w` in each fixed `ell` row, so membership in `C[u,c]` imposes the stated divisibility separately on every positive weight part; no cancellation between weights is possible.

For `n<=0`, monomials have form `Y^jZ^a`. For `n=2k>0`, a part has form `X^k f(Z)` and its weight polynomial is `f(z^2)`. Divisibility by `(z+1)^k`, together with even parity, gives zeros of multiplicity `k` at both `-1` and `+1`; hence `(Z-1)^k` divides `f`. The part is `B^k h(Z)`. For `n=2k+1>0`, a part has form `X^(k+1)Y f(Z)` and weight polynomial `z f(z^2)`. Divisibility by `(z+1)^(k+1)` and odd parity gives multiplicity `k+1` at `+1`, hence `(Z-1)^(k+1)|f`; the part is `YB^(k+1)h(Z)`. Thus every weight part belongs to `C[Y,Z,B]`, including arbitrary finite sums.

Conversely, substitution gives `Y=u^3c-u`, `Z=(u^2c-1)^2`, and `B=u^2c^2-2c`, so all generators lie in both source and chart rings. The identity is `Y^2B=Z(Z-1)`. `Y,Z` are algebraically independent in `C[X,Y]`, so the generated ring has transcendence degree two. The displayed relation is irreducible; its principal ideal is prime of height one. The kernel of the three-generator presentation is prime of height one and contains that ideal, so it equals it. This proves the asserted hypersurface presentation with no further relation.

The field statement is preserved: `C(w^2,Y)` is fixed by the nontrivial involution `w -> -w` of `C(w,Y)`, and `w` has degree two over it. Therefore this is a proper subfield inclusion.

## Poisson identification and transfer scope

Using `{f,g}=f_Xg_Y-f_Yg_X`, direct differentiation gives `{Y,Z}=-Y^2`, `{Y,B}=1-2Z`, and `{Z,B}=2XY(1-Z)`. With `x=Y`, `v=1-Z`, `w=B`, these become `{x,v}=x^2`, `{x,w}=2v-1`, `{v,w}=2xw`; also `x^2w=v(v-1)`. The signs and equation match the reviewed Danielewski convention for `a=1`. The nonzero-parameter rescaling to the `a=-4/27` B2 presentation and the bracket-constant conversion agree with the frozen crosswalk.

The listed B2 exclusions transfer only when the transformed coordinate satisfies each named class’s hypotheses. The two-chart result supplies its stated scoped `delta>=4` bound for a hypothetical bracket-one pair, and the affine-extension construction remains a control against the stated shortcut. None proves nonexistence of an arbitrary bracket-one pair, establishes admission of this q=2 chart, or gives a source-wide exclusion.

**First bad bridge:** none within the stated conditional scope.
