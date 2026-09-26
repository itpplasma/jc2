# Fresh Luna Low audit: Theorem A(A3), missing-boundary separation

Reviewer: Luna Low, independent audit. Starting HEAD: `b03e61c1e7c0c01cf1b2679f3f4cf0e09af05cdb`.

Frozen inputs:

- Candidate `research/coord-20260922/genus-drop-attack/proof.md`, SHA256 `6f59a9ac5f01bfb142130fbb7e36b3631a40b13a0b5e07672c8397b9a9cf7b79`.
- Earlier review `research/coord-20260922/genus-drop-attack/review-theoremA-sonnet/review.md`, SHA256 `f9f74db9a04fa10a0b497263d9d0d2831889ad983094cd1ed23a7b0e59153e35`; consulted only after forming the verdict below.

## Verdict

**PASS WITH SCOPE REPAIR.** Under the actual application hypotheses—normal irreducible affine surface `X`, with `C^2` a dense open subset—the proof establishes that `Z=X\\C^2` has pairwise disjoint analytically unibranch components. The normalizer application has the needed irreducibility and density: its ring is a domain in the field `L`, and the given original `A^2` is the dense open in the stated finite-normalizer construction. The theorem as worded is broader than proved: “normal affine surface containing `C^2` as an open subset” must additionally require that this open be dense (equivalently here, that `X` be irreducible).

The first unsupported bridge in the argument as stated is therefore the passage from the theorem's literal hypotheses to “`Z` has pure dimension one” / to a rational compactification birational to `A^2`. An extra disjoint surface component is not excluded by those literal hypotheses. Once density is imposed, I find no invalid bridge in the audited topological chain.

## Chain audit

1. **Compactification and `H^1(D)=0`.** With dense `A^2`, a projective compactification and resolution are birational to `P^2`, hence rational, so `H^1(Y;Q)=0`. For `D=Y\\A^2`, the pair sequence and `H_c^2(A^2;Q)=0` give `H^1(D;Q)=0`. This uses compactness of `Y,D` and the dense birational open.

2. **Exceptional fibre and link.** For `E_q` the exceptional curve over a singular point, the sequence of `(D,E_q)` gives `H^1(D) -> H^1(E_q) -> H_c^2(D\\E_q) -> H^2(D)`. The last arrow is injective: compactly supported top cohomology of the complement has one generator for each irreducible curve component not contained in `E_q`; its image is that component's fundamental cohomology class in `H^2(D)`. These classes are independent, since a compact curve configuration has freely generated top cohomology on its irreducible components; point intersections affect lower cohomology only. Thus `H^1(E_q)=0`. Negative definiteness of the exceptional intersection form makes `H_2(T)->H_2(T,L)` a rational isomorphism for a tubular neighborhood `T`; the pair sequence then yields `H_1(L;Q)=0`. The normal surface singularity is consequently a rational homology manifold point. I find the cited independence assertion terse, but correct; spelling out this top-dimensional-strata fact would make the proof self-contained.

3. **Compact supports on `X`.** Rational-homology-manifold duality identifies `H_c^1(X;Q)` with `H_3(X;Q)`. The affine complex surface has CW homotopy dimension at most two (Hamm/Artin vanishing), so this group is zero. The compact-support exact sequence for `C^2 subset X` and vanishing of `H_c^1(C^2),H_c^2(C^2)` give `H_c^1(Z;Q)=0`.

4. **Normalization sequence.** For the finite normalization `nu: Ztilde -> Z`, the constant-sheaf sequence has cokernel with stalk dimension `r_z-1`, where `r_z` counts analytic branches. Since `Ztilde` is a disjoint union of affine smooth curves, it has no compact components and `H_c^0(Ztilde)=0`. The resulting map from the branch-defect skyscraper sections into `H_c^1(Z)` is injective. Vanishing of `H_c^1(Z)` forces every `r_z=1`, including at any putative intersection between distinct components. The remaining exact sequence gives `H_c^1` zero on each normalized component; the formula for a smooth affine curve then forces genus zero and one puncture, hence normalization `A^1`. A finite bijective normalization is a homeomorphism, so the components are disjoint as claimed.

## Surviving implications and application scope

The complete implication needed downstream survives: for the finite normalizer, the open `A^2` is dense, the source normalizer is a domain, and the preceding argument proves branch separation. This audit does not certify later degree or genus-drop arguments. It also does not validate the theorem's unrestricted wording for disconnected/non-dense embeddings.

## Comparison and reopening condition

The prior Sonnet review reaches the same pass-with-scope verdict and identifies the same density/irreducibility omission. My independent check agrees on the exceptional-class injection and normalization sequence; its computational checks are not needed for the argument, since the component-class independence follows directly from top cohomology of a curve configuration.

Reopen this audit if the candidate adds density/irreducibility to Theorem A's hypotheses (and states or cites the component-class independence fact), or if a counterexample is supplied with `X` irreducible and `A^2` dense. Until then, use (A3) only under the finite-normalizer application hypotheses, where the scope defect is repaired by the construction.
