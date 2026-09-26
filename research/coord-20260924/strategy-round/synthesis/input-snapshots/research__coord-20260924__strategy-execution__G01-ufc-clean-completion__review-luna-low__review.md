# Independent audit of G01 clean finite completion

24 September 2026. Fresh proof audit; non-authoritative.

## Verdict

**PASS.** No unsupported load-bearing bridge found in the stated geometric scope. The candidate resolves a birational map from a smooth completion to the product over the finite base, then reverses the resulting point blowups. The source-open contract is enough to keep every center and every contraction outside the retained resolved normalizer over the finite chart.

## Frozen inputs and provenance

- Candidate `result.md`: SHA-256 `8a578d3662dbe565e6b518dd9a050c758a1baa7850d40342d084d546302fc52d`.
- Freeze: `review-freeze.json`; base commit `de4c2a107186eeec260021c83740fa3a409a2290`; worktree patch digest `ff91045e770ef82955d3e7f0e3a8a6c982b39d3354f91e6a3819e43be9452630`.
- The candidate and each listed source hash match the freeze. In particular: source ruling `docs/full-normalization-ruling.md` `323082eafa97b020b9c9b925abfe1af85a613449091459873466e913d05f7a7c`; prior scoped review `research/coord-20260922/bp1-normalizer-ruling-pilot/review-luna-max/review.md` `091d8053fa3ed1c49a1871c4d68d6f784247246f64f1e9a435b91252d3b0393d`; F01 result `8f8fcb85f7105f0f34fb9f7b59a7cc7ac68722e52fb36aba50edeca476e33c49`; F01 review `2af5ae037e19cfd7490417f9d6176af9ce3cf3081588114ac11182c4ebbaa58d`.

## Reviewed scope and evidence

The ruling's exact contract is a normal full normalizer with open immersion `U`, a morphism `tau:Y→P¹` such that `tau⁻¹(A¹)=U`, and a chosen linear source coordinate `t`. Resolution can be chosen unchanged over smooth `U`; therefore the finite chart of `tilde Y` is exactly `U=A¹_z×A¹_t` and `(tau r)|U=pr_t`. The ruling does not assert an `A¹`-fibration on singular `Y`, nor any JC2 conclusion. The prior ruling review covers this actual source-projection construction, including exceptional fibres over singular points.

1. **Initial completion and generic map.** The graph-closure construction gives a projective completion of the resolved surface with an extended proper map to `P¹`; resolving only the boundary leaves `tilde Y` unchanged. The generic fibre is the smooth completion of `A¹_{C(t)}`, hence `P¹`. On that generic fibre the rational function `z` is its affine coordinate, so its extension to `P¹_z` is an isomorphism. This verifies the weaker generic-fibre hypothesis used by G01 and does not import the strict all-fibres convention.

2. **Resolution of `(z,t)` and centers.** On the smooth surface, the rational map to `P¹_z` is resolved by finitely many point blowups. It is already regular on `U`, so its indeterminacy centers lie outside `U`; over the finite chart the whole of `tilde Y` is `U`. The resulting map `q_A:W_A→P¹_z×A¹_t` is over the base and identity on `U`. It is proper: `W_A` is proper over `A¹_t`, and the graph into the separated target followed by projection is proper.

3. **No exceptional fibre over `U`.** A proper birational morphism to the smooth target has connected fibres. If a fibre over a point of `U` contained an exceptional curve, it would be disjoint from the identity copy of `U` (the blowups are outside `U`), separating it from the unique point supplied by that identity. Thus every exceptional curve maps to the boundary section at some `(∞,c)`. The curves are vertical because the map is over `A¹_t`; no exceptional curve meets or maps into `U`.

4. **Factorization and global contractions.** The proper birational map between smooth surfaces factors into point blowups, so in reverse order its exceptional curves are smooth rational `(-1)` curves. Each is vertical and lies over a finite base value. Castelnuovo contraction is smooth; it is an isomorphism near the infinity fibre. The base map descends since it is constant on each contracted curve. The reverse sequence produces the product over the finite chart. This also explains why components in the initially supplied completion need not themselves be contractible in an arbitrary order.

5. **Trees, intersections, multiplicities.** The blowup description gives exactly the claimed finite vertical trees attached at the omitted point of the unique component meeting `U`. At a smooth point on multiplicity `m`, the exceptional coefficient is `m`; at a node with coefficients `m,n`, it is `m+n`, by pullback of the fibre Cartier divisor. Each new exceptional has square `−1`; strict-transform squares fall by one per center. Hence reverse blowup order supplies the required contraction order and never contracts the component containing the retained affine line. The horizontal section may meet the tree, but it is not an exceptional curve of the vertical birational morphism and is not contracted.

6. **Preserved data and F01 control.** All modifications over finite values are disjoint from `tilde Y`, since its finite chart is `U`; their contractions are likewise disjoint from it. They are supported away from infinity, so the infinity fibre and its component incidences are unchanged. F01's identity-pair blowup has fibre `F₀'+E` with both components `−1`; reversing the boundary blowup contracts `E` and restores the clean product fibre. This validates the claimed remedy while confirming that an arbitrary chosen completion need not already be clean.

No three-dimensional inference is involved. In particular, G01 concludes only an existence statement for the specified two-dimensional source-ruling/completion data.

## Required fields

- **FIRST BAD BRIDGE:** none.
- **REPLACEMENT ARGUMENT:** none required.
- **CONDITIONAL SUFFIX THAT SURVIVES:** all stated construction and preservation conclusions, conditional on the explicit existence of a smooth projective completion `V`, proper extension `f`, and generic fibre `P¹` as in the candidate. The candidate also supplies a valid construction of such completion data from the stated `tilde Y` and `tau r`.
- **UNNECESSARY DEPENDENCIES:** no boundary-chain classification, numerical boundary budget, or JC2/degree argument is used. The result follows from surface resolution of a rational map, proper birational factorization for smooth surfaces, and point-blowup intersection rules.
- **NON-CLAIMS:** no `A¹`-fibration on singular `Y`; no degree-one or Jacobian-conjecture conclusion; no assertion that an arbitrary initial completion is clean or that its original fibre components are already in a contraction order; no change to the infinity fibre's data.
- **REOPENING CONDITION:** a concrete failure in (i) existence of the stated completion from the source contract, (ii) resolving `(z,t)` without modifying `U`, (iii) properness/factorization of `q_A`, or (iv) disjointness of the finite modification support from `tilde Y` or infinity. A different claim beyond this geometric scope requires a separate argument.
