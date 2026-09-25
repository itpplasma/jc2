# R6 deep: a direct source bypass on the separated two-active branch

**Disposition: precise narrowing, not a closure of the remaining deep R6 family.** The reviewed separated-end theorem gives an actual-source exclusion that bypasses Row8c altogether. It removes exactly the deep R6 sources whose complete ramified target support consists of two components with distinct points at infinity. The frozen evidence does not place every remaining deep R6 source in that branch.

## Fixed carrier and exact implication

Fix one hypothetical actual Keller map (F=(P,Q):X=\mathbb A^2\to\mathbb A^2), with its original source plane, full integral closure (A) of (\mathbb C[P,Q]) in (\mathbb C(x,y)), full normalizer (Y=\operatorname{Spec}(A)), source open immersion (j:X\hookrightarrow Y), complete reduced nonproper support (D\subset\mathbb A^2_{\rm target}), and full missing set (M=Y\setminus j(X)). Keep on this one carrier every prime over every component of (D), its actual residue and ramification maps, the infinity points of all components, and any primitive marked end of depth (g\ge2\). Let (\rho:\pi_1(\mathbb A^2\setminus D)\to S_\mu) be its actual transitive monodromy. Call a component active when its meridian has nontrivial image under this same (\rho\).

The independently reviewed Theorem SP proves the following implication on this carrier:

> If the complete active support is exactly two irreducible components (D_1,D_2), and their projective closures have no common point on the line at infinity, then no such actual Keller map exists.

This is a direct no-go for the intersection of the depth-(g\ge2) family with that exact support predicate, regardless of depth, affine contacts, singularities, the finite normalizer's singularities, the number of missing primes, or their residue degrees. The proof keeps the full source monodromy: inactive components are filled using their trivial meridians, Theorem A supplies the local source factorization at mutual points, and translation plus Oka–Sakamoto transports the representation to a product. Transitivity then forces a sheet moved by both local meridians, contrary to that same local factorization. No Row8c central-fibre datum or marking is used.

The theorem places no numerical condition on the actual (e_j,f_j) data; it does not replace them with a model assignment. A depth-marked component can be one of (D_1,D_2), with its actual prime data unchanged. The theorem's conclusion is independent of the values of those data.

## What this adds, and the boundary of the result

This is stronger source evidence than the closest controls for this branch. The A8 cable-action witness is only an end-group action and is not shown to factor through an actual curve complement. The reviewed R4 two-output ledger is a separate conditional degree-eleven carrier and supplies no R6 depth transfer. Theorem SP instead starts with an actual Keller pair and its complete complement group, allows any finite normalizer and any number of missing curves, and contradicts the source monodromy on the same carrier. Its scope is exactly two active components with separated ends; it does not cover one active component, shared ends, or three or more active components.

The other source controls do not enlarge that predicate:

- The full-normalizer ruling gives, on the actual carrier, (\tau:Y\to\mathbb P^1) with (\tau^{-1}(\mathbb A^1)=j(X)) and (\tau^*[\infty]=\sum_j m_jE_j\), where (m_j>0) are source-coordinate pole orders. It does not prove smoothness, a single omitted (\mathbb A^1), or the target residue degrees and normal ramification indices. It therefore does not establish SP1/SP3 or the two-active separated-support predicate.
- The reviewed SP1/SP3 producer proves source admission for complete irreducible (A^1)-normalized support with (I=1). It does not cover the remaining (I\ge2) or reducible carriers. The reviewed (I=2) scalar counterprofile and its separate local germs refute the numerical inference (c=1); they are not a global cover or an actual Keller source.
- CAP-SI is a same-source adapter only after SP1, SP3, C/201–202, and C/126 have been established. It does not produce those hypotheses for the remaining (I\ge2)/reducible carriers. Even after admission, the pinned depth argument still lacks the first (g=2) per-piece inequality and the (B_g\ne0) consumer. Thus this adapter is not a direct exclusion of all deep sources.

Consequently, the evidence yields a genuine direct-bypass exclusion on one exact source branch, but no source-derived implication that every remaining deep R6 carrier lies there. Nor does it provide an actual counterexample to any of the hypotheses: the surviving branch descriptions are source predicates, not constructed Keller pairs.

## Consumer and next checkpoint

**Consumer:** `COVERING_R6_RESIDUAL`, through the independent-exclusion branch, restricted to actual carriers with exactly two active target components whose closures are disjoint at infinity. `COVERING_ROW8C_GATE` is not a premise of this implication. No parent status is changed.

**Next checkpoint:** freeze one same-source R6-deep carrier record containing the complete (D), all active and inactive meridians of (\rho), every prime of (M) and its residue/ramification maps, the component infinity points, and the marked depth. First test the exact Theorem SP predicate above. If it fails, record whether the fixed carrier has one active component, shared ends, or at least three active components; a new direct source theorem must address that actual incidence. Do not infer the predicate from an end action, a partial support ledger, or a different source.

## Frozen evidence

The depth proof and its recursive review are pinned at archive commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`. The direct-bypass theorem and its fresh independent review are pinned at the same commit. Source-projection, crosswalk, and scope-audit artifacts cited above were read from their recorded worktree or archive revisions, as listed in `freeze.json`. This result changes no graph, queue, PLAN, or proof status.
