# Independent review: W16 actual-overlap

25 September 2026. Independent audit of `result.md` against the frozen packet, its cited inputs, and the local BGV PDF. No author result, graph, queue, PLAN, or promotion state was edited.

## Freeze and verdict

**VERDICT: PASS WITH SCOPE.** The frozen result, candidate patch, and all 12 listed input hashes match their current bytes. The frozen base `638e6689db33b17fec5a14e9947e5e32feec6b5d` exists and is the checked-out `HEAD`; the packet is untracked relative to that base, consistently with its patch being a new-file diff. The BGV local PDF is arXiv v1, *On endomorphisms of affine spaces and the Jacobian problem*, 175 pages; SHA-256 `814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`. I read Theorem 11.2 and its proof (printed pp. 51–55) and Corollary 11.4 and proof (printed p. 54; PDF text extraction around pp. 52–56).

The conditional normalizer-level overlap claim is correct. There is no invalid bridge in the result as scoped. The first unavailable bridge for any stronger unconditional pairwise chart claim is the actual polynomial source-frame automorphism between the selected frames; per-prime admission does not supply it. For a comparison of the `q>1` auxiliary covers, the stated additional missing data are also necessary: a chosen component of the normalized fiber product and its local maps.

## Carrier and BGV reconstruction

Use `X=Spec(S)=A2` for the embedded source and `Y=Spec(A)` for its connected affine normal finite normalizer. For each actual irreducible boundary component `M_i`, Corollary 11.4(2) applied to this same embedding gives the open affine `V_i=X union M_i`. This is exactly the carrier used in the result; it is not a chart-parameter carrier. The hypotheses match: connected affine normal surface, open embedding of `A2`, not surjective. Corollary 11.4(1) says each boundary component is irreducible and isomorphic to `A1`; its proof shows that the selected component is disjoint from the union of the others. Theorem 11.2 is applied only on each `V_i`, whose complement of the source is the single irreducible `M_i`; its sphere-like hypothesis holds. Its conclusions used here include the `A1` fibration, the multiplicity `q_i`, and in characteristic zero the cyclic base change and affine line-bundle cover. None identifies distinct frames.

For distinct `i,j`, suppose `p` were in `M_i intersect M_j`. The open `V_i` contains `p`, so it contains every generization of `p`, including the generic point of the irreducible curve `M_j`. But that generic point is outside `X union M_i`, a contradiction. Thus the actual boundary curves are disjoint and `V_i intersect V_j=X`. Equivalently, an open neighborhood of an intersection point cannot omit the generic point of the other curve. This is a valid use of the open-subvariety conclusion, not merely a density heuristic.

## Local rings and q=1 formulas

At any point `p` on the actual normalizer, its local ring is `A_p`; on the source open it is `S_p`. A boundary point on `M_i` is absent from every `V_j` for `j != i`, and hence from their common open. Since `V_i` is open in `Y`, the local ring at a point of `M_i` is the same when calculated in `V_i` or `Y`. Corollary 11.4 gives at most one singular point on `M_i`; all other closed complex points there are smooth. The more precise cyclic quotient type and its invariant completed local ring use the separately frozen/reviewed singular-chart adapter, not Theorem 11.2 or Corollary 11.4 alone. That dependency is accurately disclosed. For closed complex points the stated completions are `C[[u_i,c_i]]^{mu_(g_i)}` at the quotient point and `C[[r,s]]` at smooth points; the generic point is not meant by this completed-local-ring notation.

When `q_i=q_j=1`, the actual frames are polynomial coordinate systems of the same source plane. Therefore a unique automorphism `(X_ij,Y_ij)` exists. Substituting the chart-i inverse coordinates into this automorphism and then into chart j gives the displayed rational transition. The denominators `u_i` (equivalently `s_i`) and `X_i` (equivalently `s_j`) are both required; the localized ring is exactly `S[s_i^(-1),s_j^(-1)]`. The companion source patches restore the loci `s_i=0` or `s_j=0`. The result does not pretend the automorphism is determined by `(e,beta)` or give a concrete automorphism without supplying the frames.

## q>1 field claims

For a source coordinate `s_a`, the valuation at the prime divisor `s_a=0` is one, so `T^q-s_a` is Eisenstein there. Thus adjoining `w_a` with `w_a^q=s_a` has degree exactly `q` over `K_source`; `u_a=1/w_a` generates the same extension. Roots for both coordinates can be chosen in one algebraic closure. Their compositum is a well-defined finite extension; on `D(s_i s_j)` the two Kummer maps are finite etale in characteristic zero because both functions are units there. The joint monodromy is the image subgroup in `mu_(q_i) x mu_(q_j)` and need not be the full product. This is a sound field/cover statement, not a construction of chart gluing.

Any nonempty open of integral `Y` has function field `K_source`. If either q exceeds one, the corresponding chart field is a strict extension; the compositum is also strict. Neither can be the function field of a common open of `Y`. This no-go does not assume an actual frame automorphism or equate the Kummer covers with the normalizer.

## Scope boundary

No mathematical repair is required to the stated conditional claims. The result establishes the common open but not a concrete cross-prime transition. The singular local type depends on its cited reviewed adapter. The Kummer compositum does not select a fiber-product component with local comparison maps. Stronger conclusions across those gaps would need that data.

## Hash audit

The `result` and `candidate_patch` hashes, and every input hash in `freeze.json`, were recomputed with `sha256sum` and match. Hashes are recorded verbatim in the accompanying `provenance.json`.
