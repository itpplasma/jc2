# W16 source entrance: omitted points and the retained-source map

25 September 2026. Scoped source-admission audit; no graph, queue, PLAN, or status change. Base revision: `638e6689db33b17fec5a14e9947e5e32feec6b5d`.

## Verdict

The singular-chart theorem does account for isolated singular points on each selected partial normalizer and gives an actual morphism from a smooth chart into that partial normalizer. The omitted infinity components lie over the nonproper boundary, not over the original open plane. Applying the construction separately to every actual missing prime therefore does not silently discard an isolated singular point of the finite normalizer.

The stronger phrase “the source chart is the original open source” is true only after restoring the second base chart when `q=1`. For `q>1`, the exact map on the retained source is the degree-`q` Kummer map, not an open embedding or an isomorphism of source fields. In every `q`, the single affine chart `A2_(c,u)` omits the retained-source fiber `x=0`; the companion chart is required even when `q=1`. The current admission result itself is valid at its reviewed scope, but it supplies neither one simultaneous chart for all missing primes nor a source-isomorphism for `q>1`.

## Point-by-point accounting

Let `X=Spec S=A2_(x,y)` be the original plane in its actual finite normalizer `Y`, and write the reduced boundary as the finite union of actual prime curves `M_1,...,M_r`. For each fixed `M_i`, BGV Corollary 11.4 gives the partial open `V_i=X union M_i`, affine and normal, with reduced boundary `M_i ~= A1`; the cited singular-chart review applies BGV Theorem 11.2 to this actual embedding. This is a separate construction for each `i`: its coordinate `x_i`, pole order `q_i`, exponent `e_i`, and `beta_i` need not agree with those for another prime.

Every singular point of `Y` lies outside `X`, since `X` is smooth, and hence belongs to at least one actual boundary component. If a point `p` is omitted from a particular `V_i` because it lies on another boundary component, it is not lost globally: use the partial open for a boundary component containing `p`. If `p` lies on the retained `M_i`, it is among the at-most-one singular point allowed by BGV Corollary 11.4 on that partial open. The reviewed singular adapter identifies this point, when present, as the cyclic quotient `1/g(1,-e_i)`, with `g|q_i`, `gcd(g,e_i)=1`, `e_i>=g+1`.

For this fixed `i`, BGV forms the normalized Kummer base change

```text
Z_i^full = normalization(V_i x_(P1_x) P1_w),   x=w^q_i.
```

Its finite map to `V_i` is the identity over `X` only when `q_i=1`. Over the whole retained source the base-changed open is

```text
Spec C[w,y] -> Spec C[x,y],   (w,y) |-> (w^q_i,y).
```

The reduced infinity fiber has finitely many components `L_j`, all over `M_i`. BGV's line-bundle opens retain one such component and delete the others; those opens cover `Z_i^full`. Since the deleted `L_j` are over infinity, this deletion removes no point over `X`. It also does not remove the singular point of `V_i` from the *image*: the selected component's chart maps to that point as described below.

The W16 chart is one base-affine patch of one retained-component open, not the whole open. Write `u=1/w`. Its map is

```text
lambda_i: A2_(c,u) -> V_i,
x_i=u^(-q_i),
y_i=u^(q_i+e_i)*(c-beta_i(1/u)),
beta_i in w C[w].
```

On `u!=0` its image is over `x_i!=0`; the omitted fiber `x_i=0` is part of the original plane, not a missing divisor. The companion base patch `Spec C[w,y]` covers that fiber in `Z_i^full`, and the transition on `w!=0` is the displayed affine-linear bundle transition. Thus the two patches cover the retained-component open. No blow-up or resolution of a quotient point is used.

### What happens at the exceptional/isolated points

For `g=1`, the selected chart has no quotient singularity. For `g>=2`, the local chart-to-normalizer map at the singular point is the quotient map with stabilizer action

```text
(u,c) -> (epsilon*u, epsilon^(-e_i)*c),  epsilon^g=1.
```

Because `gcd(g,e_i)=1`, the only fixed point is `(u,c)=(0,0)`. This point lies in the chart `A2_(c,u)` and maps to the isolated singular point of `V_i`; it is not omitted. Along `u=0`, the map to `M_i` has tangential degree `g` and can ramify at `c=0`. The normal direction is nevertheless generically etale, which is all the codimension-one different calculation uses. This separates the singular point from the generic point of `M_i` and avoids an invalid assertion that the cover is etale everywhere.

The resolution exceptional curves of `1/g(1,-e_i)` are not components of `Y`, `V_i`, the Kummer infinity fiber, or the selected `A2` chart. No resolution map or lift of `lambda_i` to a minimal resolution is constructed. Therefore any later argument using intersection or valuation data on those resolution exceptional curves needs an additional, explicitly supplied resolution/lifting map; such data cannot be read off from this chart theorem. The Kummer fiber components `L_j` deleted when selecting one chart are different objects: they are all over the boundary `M_i`, and their deletion does not remove the retained plane.

## Exact field/source distinction

On `u!=0`, the Jacobian of the source-coordinate map is

```text
 det d(x_i,y_i)/d(u,c) = -q_i*u^(e_i-1).
```

It is nonzero there. For `q_i=1`, the companion transition glues to the original `X` by `w=x_i`, so `K_cover=K_source`; the *two-chart gluing* preserves the original retained plane, while the single `A2_(c,u)` patch omits `x_i=0`.

For `q_i>1`, the map on the retained plane is exactly `(w,y)->(w^q_i,y)`; it has degree `q_i` and ramifies along `w=0` (the retained line `x_i=0`). Consequently

```text
K_cover=K_source(w),  [K_cover:K_source]=q_i,
```
not `K_cover=K_source`. The chart variable `u=1/w` is generally not in `K_source`; only `u^q_i=1/x_i` is. The reviewed normality consumer is valid because it uses this power and the literal embedding `S -> C[c,u,u^(-1)]`; it does not descend the chart or identify the fields.

## First missing map for stronger coverage claims

The verified maps are `A2_(c,u)->Z_i^full->V_i->Y`, separately for each actual `M_i`, plus the retained-side Kummer map `(w,y)->(w^q_i,y)`. They do not produce:

1. an isomorphism from the `q_i>1` chart cover to the original source open;
2. one common chart/coordinate frame for distinct `M_i` and their possibly different `q_i,beta_i`;
3. overlap maps identifying the different per-prime Kummer fields inside a single common cover; or
4. a lift to any resolution and its exceptional curves.

Thus a source-wide selector or a consumer valid for all the per-prime covers remains necessary. The exact map that cannot be asserted is a source-preserving isomorphism from the `q_i>1` Kummer chart to `X`; the actual map is finite degree `q_i`, branched over `x_i=0`. The separate issue at `q_i=1` is not source preservation after gluing, but the absence of a theorem selecting that value (or the specific `e_i=2,beta_i(w)=w` cell) for some prime of every hypothetical source.

## Scope and evidence

The source chart proof and its independent scoped Luna review are pinned in the freeze metadata. The primary source is BGV, Theorem 11.2(3a),(3c), proof pp. 52–53, and Corollary 11.4, proof p. 54; local copy: `literature/borisov-gabber-vasiu-2026-endomorphisms.pdf`. The audited local proof is `research/autonomous-20260922/singular-chart/01-singular-source-retained-chart.md`; the review's exact repairs and map description are in `research/autonomous-20260922/singular-chart/review-luna/review.md`. The reviewed source-chart partition is `research/jobs/W16/chart-coverage/coverage-alternatives/result.md`.

This is a scoped narrowing, not a W16 closure: the all-prime admission survives, but universal chart selection, cross-prime gluing, and the literal-ring producer/terminal consumer remain open.
