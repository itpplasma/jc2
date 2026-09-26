# G01 — completion with no finite vertical boundary

24 September 2026. **AUTHOR PROOF, geometry only; no status promotion.**

## Result

Under the reviewed source-projection contract, a clean finite-base completion
exists. Starting with any smooth projective completion `V` of the resolved
normalizer on which `f:V→P¹` extends `τ∘r` and has generic fibre `P¹`, one may
first blow up finitely many points outside the retained resolved normalizer,
all over finite base values, and then contract only boundary `(-1)`-curves
over finite values. The resulting smooth completion `V_min` satisfies

```text
V_min|_(A¹_t) = P¹_z × A¹_t,       f_min|_(A¹_t) = pr_t.
```

Thus every finite fibre is one smooth `P¹`; its intersection with the
retained source is exactly `A¹_z`. The open `U=A²`, the resolved normalizer
`tilde Y`, and all of their original missing-prime and infinity data remain
unchanged. The resulting fibration is relatively minimal over the finite
base chart; no contraction is made over infinity. It does **not** say that
an arbitrary completion already has the clean property, or that the
contractions can always be made starting from a fixed completion without
first resolving a boundary birational map.

## Conventions and exact hypotheses

Work over `C`. Let `U=A²_(z,t)` be the original source, with `t` the reviewed
linear source coordinate and `z` an independent linear coordinate. The
reviewed ruling supplies a normal full normalizer `Y`, an open immersion
`U→Y`, and `τ:Y→P¹` with `τ^(-1)(A¹)=U`. Let `r:tilde Y→Y` be a resolution,
chosen as an isomorphism over `U`. Then

```text
tilde Y|_(A¹_t) = U = A¹_z × A¹_t,       (τr)|U = pr_t.
```

Take a smooth projective completion `V` of `tilde Y` and a proper morphism
`f:V→P¹` extending `τr`, with generic fibre `P¹`. The generic-fibre
convention permits reducible special fibres. Such completion data exist:
embed the quasi-projective `tilde Y` in a projective surface, close the graph
of `τr` in its product with `P¹`, then resolve the boundary. The graph is
already smooth and isomorphic to `tilde Y` on that open, so resolution can be
chosen to leave it unchanged. Its generic fibre is the smooth projective
completion of `A¹_(C(t))`, hence `P¹`. The strict convention that every fibre
is already one `P¹` is not used as an input here.

“Boundary curve” below means a curve in `V\\U`. A retained curve of
`tilde Y\\U` is an original missing-prime or resolution curve and will not
be modified. The finite contractions are required to be supported in
`f^(-1)(A¹)\\U`, which equals `V\\tilde Y` there.

## Proof by resolving the source coordinate

The functions `z,t` are used only as elements of the function field; no
regularity on the possibly singular `Y` is assumed. The function field of
`V` is `C(z,t)`. The rational map

```text
Φ = (z,t): V ⇢ P¹_z × P¹_t
```

is over the `t`-base and is the identity on `U=A¹_z×A¹_t`. On the generic
fibre, `z` is the affine coordinate on the dense open `A¹_z`; hence `Φ` is
an isomorphism of generic `P¹` fibres and is birational. Restrict to
`V_A=f^(-1)(A¹_t)` and resolve the first coordinate of `Φ` by point blowups.
All indeterminacy points lie outside `U`, where `z` is already regular. Since
`tilde Y|_(A¹)=U`, these blowups are outside `tilde Y`. They give a smooth
completion `W` and a proper birational morphism

```text
q_A: W_A → P¹_z × A¹_t,
```

which is the identity on `U`. Properness follows because `W_A` is proper over
`A¹_t`, the target is separated over `A¹_t`, and `q_A` is a morphism over
that base.

Every curve contracted by `q_A` is vertical. None maps into the target open
`U`: a proper birational morphism to the smooth target has connected fibres;
an exceptional fibre over a point of `U` would be disconnected from the
point supplied by the identity copy of `U`. Therefore all exceptional curves
map to points `(∞,c)` on the boundary section `{z=∞}×A¹_t`. In particular,
they are disjoint from `U` and lie over finite base values.

Factor the proper birational morphism between smooth surfaces `q_A` into
point blowups in reverse. The surface hypotheses for this factorization hold:
both source and target are smooth, `q_A` is proper birational, and the
construction is algebraic over `C`. Each reverse step contracts a smooth
rational `(-1)`-curve in the exceptional locus. These contractions extend
to the global completion: their centres lie in finite fibres, so the global
Castelnuovo contraction is smooth and is an isomorphism near `f^(-1)(∞)`.
The map to the base descends because each contracted curve is vertical.
Repeating gives `V_min|_(A¹)=P¹×A¹` and the displayed projection. Every
blowup centre and every contracted curve is disjoint from `tilde Y`; hence
the whole resolved normalizer, not just `U`, is preserved. The infinity
fibre and its prime components are untouched.

## Finite vertical trees and allowable contractions

On the completion `W` after resolving `Φ`, the finite fibre over `c` has support
`D_c ∪ Γ_c`, where `D_c` is the strict transform of `P¹_z×{c}` and maps
isomorphically to that target fibre; `D_c∩U=A¹_z`, so it is the unique
component not contained in the boundary. The other components are exactly
the `q_A`-exceptional curves over `(∞,c)`. They form a connected tree of
smooth rational curves attached to `D_c` at its one missing point. This is
the precise tree class: start with one smooth fibre and perform finitely many
point blowups over its boundary point `(∞,c)`, including infinitely near
centres. Centres may lie on an existing component or at a node. No log-surface
classification is used. The finite-boundary configuration in the initially
supplied `V` is the image of this tree model under the boundary blowdown
`W→V`; components of `V` need not themselves be in a `(-1)` contraction
order.

The multiplicities and intersections are reproducible at each blowup. If a
centre is a smooth point of a component of fibre multiplicity `m`, the new
exceptional `P¹` has multiplicity `m`, self-intersection `−1`, and meets the
strict transform once; the strict transform's self-intersection drops by
one. If a centre is a node of components of multiplicities `m,n`, the new
exceptional has multiplicity `m+n`, self-intersection `−1`, and meets both
strict transforms once; each strict transform's self-intersection drops by
one. Thus every component outside `D_c` is contractible in the reverse
blowup order. `D_c` is never contracted: it contains the retained affine
line. A horizontal section can pass through the exceptional tree, but is
not contracted.

F01's identity-pair control is the first blowup in this description. For
`V₀=P¹_z×P¹_t`, blow up `S₀∩F₀` with `S₀={z=∞}×P¹_t` and
`F₀=P¹_z×{t=0}`. The strict transforms and exceptional curve satisfy
`(F₀')²=E²=−1`, `F₀'·E=1`, and `f^*(0)=F₀'+E`; hence
`(F₀'+E)·F₀'=(F₀'+E)·E=0`. The allowed contraction of the boundary `E`
restores the smooth fibre `F₀` and leaves `A²` fixed. This calculation
confirms both that arbitrary completions can fail the desired property and
that the finite boundary blowup is removed by the stated construction.

## Scope and limits

- The conclusion is existence after boundary resolution and contractions;
  it is not a claim that every component of every initial completion is
  immediately a `(-1)`-curve.
- The contraction support is finite-base only. The resolved `tilde Y`, every
  original missing prime, their valuations, and the infinity fibre's
  components and incidences are unchanged. The horizontal section's global
  self-intersection may change when it meets a contracted finite component;
  that completion-dependent number is not source-prime data.
- This gives no `A¹`-fibration on singular `Y`, no regularity of `Y`, no
  degree-one conclusion, and no JC2 result.
- If one assumes the strict convention “every fibre is already one `P¹`”
  for the starting `V`, then the no-finite-vertical-component assertion is
  already part of that premise. The proof above instead uses the weaker
  generic-fibre convention from F01 and constructs a clean completion.

## Provenance

Repository base after `git fetch origin`: `de4c2a107186eeec260021c83740fa3a409a2290`
(`HEAD=origin/main`). SHA-256 source pins:

| Input | SHA-256 |
|---|---|
| `docs/full-normalization-ruling.md` | `323082eafa97b020b9c9b925abfe1af85a613449091459873466e913d05f7a7c` |
| Ruling's scoped Luna review | `091d8053fa3ed1c49a1871c4d68d6f784247246f64f1e9a435b91252d3b0393d` |
| `docs/proof.md` (actual normalizer/open-source contract) | `fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534` |
| `docs/plane-boundary-and-fibers.md` | `4fc3e88112d05c9cdf11b7e5200691613541f8c5bbb6acf5697a91506565aa7d` |
| F01 `result.md` | `8f8fcb85f7105f0f34fb9f7b59a7cc7ac68722e52fb36aba50edeca476e33c49` |
| F01 independent review | `2af5ae037e19cfd7490417f9d6176af9ce3cf3081588114ac11182c4ebbaa58d` |
| `docs/repo-atlas.md` | `0e8711e54af09700c32fbaada2d77495e1bf784a9f8b49ca72cb0921e096fa27` |
| `docs/results-registry.md` | `dc4f4c3203b7ccab6111b141d2c6799906648565a5d4eea5a425170870801022` |

The atlas and registry search found no earlier relative-minimal-completion
argument; F01 explicitly names this as its next distinct action. The only
tree/intersection calculation above is the elementary point-blowup rule and
the exact F01 one-blowup replay; no CAS or finiteness search is involved.
