# Independent Luna review: retained-line coordinate-pole obstruction

23 September 2026. Fresh reviewer; author proof and source files unchanged.

## Frozen inputs

- Base: `53cf1978c801f8b4d43b9276d4b0f0bab1cd9a12`.
- Frozen patch SHA-256: `8dd356995ae73081eb586885a277507e70ce94753e8d8787b7e45c20597c25b8` (matches `frozen.patch`).
- Proof SHA-256: `c95c95e05b2590a45f86ed789867decc7fe9b041785d66225f657342551f7a6e`.
- The declared base is the current review HEAD. No author or authoritative files were changed.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE** for the narrow route kill: the exhibited original-plane completion and retained valuation satisfy the stated source-geometric, volume-order, and dependent-output conditions, while no polynomial coordinate has pole order one at that valuation. Therefore the reviewed short-stub coordinate theorem cannot be made applicable by changing the smooth boundary completion while retaining that same normalized valuation.

No bad bridge found in this claim. This does not refute or exclude actual row-8c Keller data, and it is not a counterexample to any result assuming the full row-8c cable contract.

## Reconstruction of the surface and valuation

Starting from `P2` with `t=1/x`, `z=y/x`, the line at infinity has ray `(1,0)` and the retained curve `z=0` has ray `(0,1)`. Blowing up their intersection gives `(1,1)`. Blowing up successively the intersections of that exceptional curve with the strict transform of `z=0`, then the next exceptional curve with that strict transform, gives `(1,2)` and `(1,3)`. Blowing up the intersections `(1,2)/(1,3)` and then `(1,3)/(2,5)` gives `(2,5)` and `(3,8)`. All centers lie over the original line at infinity, so these changes leave the affine plane unchanged. The resulting boundary chain is `L-A-B-D0-E-C`, with the additional free exceptional divisor `M` attached to `E`; its weights are exactly those listed in the proof. The retained `z=0` curve is not a boundary component.

For the primitive ray `(3,8)`, the adjacent primitive ray `(1,3)` gives the unimodular chart

` t=a^3 b, z=a^8 b^3 `, hence `x=a^-3 b^-1`, `y=a^5 b^2`.

The determinant of the exponent matrix is `3*3-1*8=1`. The divisor `E` is `a=0`; blowing up its free point `b=1`, with `b=1+ac`, creates a `(-1)` leaf `M`, and `M\setminus E` has coordinate `c`, hence is `A1`. Direct differentiation gives `dx∧dy=-a da∧db`; after the free blowup this is `-a^2 da∧dc`. Thus the canonical orders are `1` on `E` and `2` on `M`. Also `x^5y^3=b`, `x^2y=a^-1`, and

`G=x^2y(x^5y^3-1)=a^-1(b-1)=c`

in the `M` chart. This proves regularity on the open surface obtained by retaining `M`, and its restriction to `M\setminus E` is the affine coordinate `c`. Accordingly `G^2,G^3` have retained degrees `(2,3)` and pole orders `(2,3)` along the neighboring `E`. Their dependence, `P^3=Q^2`, correctly prevents them from being mistaken for a Keller pair.

The boundary intersection matrix has determinant `1`. I independently computed it with exact rational elimination: in the proof's permuted order its leading principal minors are `-2,-1,3,-5,15,-16,1`, giving LDL pivots `-2,1/2,-3,-5/3,-3,-16/15,-1/16`; hence the signature is `(1,6)`. Solving `Q k=(-2-w_i)_i` gives canonical coefficients `(-3,-2,-1,0,1,0,2)` in the proof's vertex order, agreeing with the direct chart computation at `E,M`. These checks are consistent with a boundary blowup completion of the original plane.

## Coordinate-pole semigroup

At `v_M`, `v(x)=-3` and `v(y)=5`. Let `H` be a polynomial coordinate, so it is one component of a polynomial automorphism. Jung generation over `C` writes a completing automorphism as a word in triangular automorphisms

`(x,y) -> (a x+R(y), b y+c)`

and the swap. Choose a word with the least number of swaps. Every interior triangular factor has degree at least two: if one were affine, the two adjacent swaps and that factor combine to an affine map, which has a representation with at most one swap, shortening the word after merging adjacent triangular factors.

After the initial triangular factor the coordinate pole orders are `(3, bounded)`. With no swaps, the outputs are one pole of order `3` and one bounded affine function of `y`. With one swap, the last factor either leaves the first output bounded affine in `y`, or makes it polar with pole order a multiple of `3`; the other output has pole order `3`. With at least two swaps, the first nonlinear interior factor produces orders `(3d,3)` for `d>=2`. Each following interior swap and nonlinear factor changes `(r,s)` with `r>s>0` to `(dr,r)`, `d>=2`; since `dr>s`, the terms cannot cancel at equal valuation. At the last factor the orders are either `(s,r)` for a constant polynomial or `(dr,r)` for a nonconstant polynomial, with `d>=1`. Thus every pole of a coordinate has order divisible by `3`, and any bounded coordinate is `lambda*y+mu`, `lambda!=0`.

The last bounded-coordinate conclusion and the reduced-word step are in the reviewed bounded-coordinate lemma of `submersion-all-words-max` (Astra independent pass); the present valuation argument is a specialization with `m=3`, `v(y)=5`. The values are attained: `y+x^d` has pole order `3d` for every `d>=1`; `y` has valuation `5`; and `y+mu` for nonzero constant `mu` has valuation zero. Therefore the coordinate valuation set is exactly `{0,5} union {-3d:d>=1}`. In particular, no coordinate has pole order one.

The reviewed short-stub theorem applies only if the same source plane has a completion with the full `M(-1)-E1(-1)-E2` incidence pattern. Its pencil `|M+E1|` supplies a polynomial coordinate whose infinity fibre is the reduced divisor `M+E1`, and hence whose pole order at the normalized valuation `M` is one. The coordinate-pole result forbids that in every completion preserving this valuation. This uses only the coordinate conclusion of the reviewed theorem; its separate volume-order-two degree-transfer statement is not needed for the contradiction.

## Oracle and scope checks

`python3 research/autonomous-20260923/row8c-stub-producer-low/check.py` exits zero. I independently checked the intersection determinant, inertia, and adjunction solution by rational elimination above; the two differential orders and `G=c` also follow directly from the monomial chart substitutions. The checker is arithmetic corroboration, not the proof of Jung's all-word assertion or the semigroup theorem.

The obstruction's carrier does **not** supply the hypotheses that would make it an actual row-8c/Keller source: there is no finite normalizer or finite target map, no constant nonzero Jacobian, no Keller pair (the displayed outputs are dependent), no cable covering or marked lifted fibre, no `(N)/(1,9)` continuant, and no target corner correction `u^7 w^3`. Its neighbor `E` has weight `-2` and full boundary valence three, rather than the stub's `E1(-1)` of valence two. Thus it kills only the upstream implication from the listed geometric/volume/output data to short-stub production. Additional Keller and cable information could still force pole-one coordinates in real row-8c cases; this review gives no result on that question.

The argument is specific to a smooth surface completion of `A2` and classification of actual polynomial automorphism coordinates by Jung generation. It does not apply to the three-dimensional finite-normalization control in `docs/control-normalization.md` and does not imply invertibility there.
