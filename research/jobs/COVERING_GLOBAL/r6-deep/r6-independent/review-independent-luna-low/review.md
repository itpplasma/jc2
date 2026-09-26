# Independent review — R6 deep separated two-active bypass

## Verdict

**PASS WITH SCOPE.** The candidate correctly transfers Theorem SP to the intersection of the R6-depth family with one precise source predicate: for the same actual Keller carrier, the complete active support under its full transitive monodromy consists of exactly two irreducible components, and their projective closures have no common point on the target line at infinity. The projective closures may intersect in the affine plane; “disjoint at infinity” is the exact hypothesis. This is a direct exclusion on that branch and uses no Row8c central-fibre hypothesis.

The result does not close the full R6-depth family. It neither proves that every depth-marked source has that support predicate nor treats one active component, a common infinity point, or three or more active components.

## Frozen provenance

- `result.md` SHA-256 matches `freeze.json`: `774fbae1d403cc47312b4d146698b44f982117d1ebc7b8edbaec72a3994770b6`.
- `candidate.patch` SHA-256 matches: `ee956ce2290c7675ed2293955fa30ab425702987c5ddaabfa8067c0c2bcf2572`.
- All 23 declared inputs reproduce their hashes from their indicated worktree or archive sources. The archive is present at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`; the frozen base is `6f8ca69e26999ebcb016c442c5de96afbaf3fb96`, also current HEAD when checked.
- Repository has unrelated pre-existing modifications/untracked files; this review only adds its own review and provenance files.

## Mathematical reconstruction

1. Start with one actual Keller map and its complete target divisor and full transitive source monodromy. Inactive component meridians act trivially, so their normal closures can be filled without changing the represented action. The active divisor is exactly `C_1 union C_2`, and both meridians have nontrivial images.
2. At every original mutual point, Theorem A gives the local factorization through the two one-curve complement groups. A local sheet orbit over a missing point lies over exactly one missing curve; hence a meridian from the other active component fixes that orbit. Source points give fixed singleton orbits. Thus no sheet is moved by both local meridians. Inactive branches through such points contribute trivial monodromy and do not change this conclusion.
3. Since the two projective closures have no common point at infinity, a generic small affine translation of `C_2` preserves its infinity germ, keeps all intersections affine, and moves the pair into transverse position. Oka–Sakamoto then identifies the translated complement group with the product of the two individual complement groups. The local factorizations and boundary isotopies glue the original Keller representation to a representation of this product whose image contains the original transitive image; it is therefore transitive.
4. At an affine mutual point (there is one by Bezout), the two nontrivial local meridians lie in the two commuting product factors. Lemma U' forces a sheet moved by both, contradicting step 2. This rules out the actual carrier.

The independently reviewed SP proof and its review support these bridges, including the transport to a translated complement. Its scope expressly allows arbitrary affine contacts, singularities, normalizer singularities, and any number of missing curves.

## First unsupported bridge and scope

There is no unsupported bridge within the stated two-active separated-end implication. The first unsupported step toward a broader R6 conclusion would be asserting that every actual depth-`g>=2` carrier has exactly two active components with separated ends. The frozen material supplies no such source-derived implication. Inactive support components must not be silently dropped from the meaning of “complete support”: the criterion is exactly the set of components whose meridians have nontrivial images under the same full monodromy representation.

The candidate's wording “complete active support exactly two irreducible components” is sound under that definition. The phrase “their projective closures have no common point on the line at infinity” is preferable to “closures disjoint,” which could incorrectly suggest they do not meet affinely. No complete-support/active-support conflation is present in the result, and no Row8c premise is imported.

## Disposition

The sound narrowing is the direct exclusion of the R6-depth subfamily satisfying this same-carrier support predicate. All other depth branches remain open on this evidence. No graph, queue, PLAN, or proof status is changed.
