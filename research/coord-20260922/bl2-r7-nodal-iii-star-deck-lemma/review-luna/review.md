# Independent Luna review: Theorem N3 (nodal III*), generic parameter strata

**Verdict: INDEPENDENT-PASS-WITH-SCOPE for the exact two-ramified-component claim on the stated U5 and U7 strata, conditional on accepting the packet's guarded braid-word sample computations.** The local exclusion mechanism and the parameter-constancy implication are valid. The evidence package is weaker than a fully certified global braid computation: its numerical path tracking uses floating point and a step-size guard, not interval-certified isotopy. The theorem's stated exact support scope permits any additional unramified components of the finite normalizer/nonproper boundary.

## Frozen inputs and independence

Reviewed `research/coord-20260922/bl2-r7-nodal-iii-star-deck-lemma/proof.md` at commit `f027aad84a5bc53a53dfd1b375ee56fa7d16e846` (parent `53cf1978c801f8b4d43b9276d4b0f0bab1cd9a12`). `git show <commit>:<packet>/proof.md | sha256sum` gives `99ae35a492496f124d29b73de9dcd816dea4db9aa344f7dac775a4ecc69f3597`. Frozen dependencies read: `docs/frontier-index.md`, `docs/repo-atlas.md`, `PLAN.md`, `docs/results-registry.md` Theorem A row, `research/coord-20260922/genus-drop-attack/proof.md` and its separate Theorem A review, `research/coord-20260922/bb6-r7-equal-kappa-strata/proof.md`, and `research/coord-20260922/bb7-iii-v-nodal-commutation/proof.md` plus its review. I did not inspect `review-opus/` until after forming the verdict and reconstruction below.

## Reconstruction

Write `W=C1 union C2` in the displayed nodal III* normal form. The actual Keller finite-normalizer monodromy is a transitive representation `rho: pi1(C^2 minus W)->S_mu` (S6). The source-local Theorem A input gives disjoint moved-sheet supports for the two based branch meridians at each transverse self-node. If a self-node's two branch meridians are equal in the global complement group, their images are equal; disjointness of their supports then forces that common permutation to be identity. Since meridians along an irreducible component are conjugate, the component meridian has trivial image and that curve is unramified.

The packet's algebraic argument computes the exact bad-value set of the x-projection from vertical tangencies and mutual intersections and lists the collision discriminant. On each connected stratum with no bad-value collision, the roots move as a locally trivial configuration; the braid-monodromy presentation is therefore constant. The listed `U7` and `U5` are connected; in `U5`, removing the finite exceptional parameter set leaves a connected curve. Thus one correct complement presentation at one point of each stratum suffices. On the deck stratum, the quotient presentation gives `[e,f]=1`; the lifted self-node meridians are `f` and `efe`, hence equal in the lifted group, and Lemma N applies at C1's self-node. Off the deck stratum, the packet instead asserts the generic `U7` complement is `Z^2`; its abelianity makes all conjugate self-node meridians equal, so Lemma N again applies. Trivial ramification on C1 contradicts the hypothesis that the complete ramified part is exactly `C1 union C2`. It does not matter if the finite normalizer has other unramified missing curves.

## Checks and scope

I independently checked the normal form and the implication above. Theorem A's reviewed source scope applies to actual plane Keller maps and transverse self-nodes; S6 supplies the finite-normalizer representation. The proof does not rely on Proposition S (affine symmetry classification), since that is explanatory and not needed for either the group computation or the component-killing argument. It uses no assertion that the two displayed curves are the whole missing boundary; it assumes they are exactly the ramified components, so extra unramified boundary components are allowed.

Exact rational sample replay (Sage 10.9, timeout 120): `timeout 120 sage research/coord-20260922/bl2-r7-nodal-iii-star-deck-lemma/review-opus/zvk_sage.sage 1/3 2/5` returned the presentation `<x0,x1 | [x0,x1]>`, abelian invariants `(0,0)`, and `is_abelian: True`. This independently corroborates the U7 sample, but is not an interval-certified replay of every braid word and does not replace the stated constancy proof. The author's two engines at `(2,0)` and guarded floating-point samples are recorded as packet evidence; finite samples alone do not prove constancy.

The discriminant factors are sufficient to describe collisions of the listed x-projection critical values; the proof should be read as conditional on the author's exact resultant/discriminant factorization and on the correctness of one sample presentation per stratum. No logical flaw was found in the isotopy/constancy step once these premises hold. The normal form covers the exact shared-end nodal III* carrier specified in the packet; no conclusion follows on `Delta`, other nodal partners, extra ramified components, or arbitrary R7.

## Controls

- Cuspidal III* `(L)`: its local group is braid group `B3`; the fixed-line relation does not identify its meridians, matching the packet's stated first failed bridge and the independent mu=6 control.
- Danielewski target, RK and `C*xC`: the plane Keller / source Theorem A and S6 hypotheses fail as specified.
- Three-dimensional control: no plane curve-complement presentation or plane self-node input exists; dimension-specific inputs are Theorem A and affine Zariski–van Kampen.
- Extra unramified nonproper components: compatible with the proof, since only the exact ramified support is contradicted.

## Final scope

Theorem N3's implication is valid for an actual plane Keller source whose ramified support consists exactly of the two displayed nodal III* components (allowing additional unramified missing curves), on `U5 union U7`, at every degree and excess. Confidence in the algebraic/topological argument is high; reproducibility of the sample braid words remains numerically guarded, so this review does not upgrade that computation beyond the packet's stated evidence class.
